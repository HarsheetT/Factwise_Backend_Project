from team_base import TeamBase

from api.storage.file_storage import FileStorage

from api.utils.helpers import *

from api.utils.validators import *


class TeamImplementation(TeamBase):

    def __init__(self):
        self.storage = FileStorage()

    def create_team(self, request):
        """
        Creates a new team.
        """

        data = parse_request(request)

        name = data["name"]
        description = data["description"]
        admin = data["admin"]

        # Validate input
        validate_name(name)
        validate_description(description)

        # Check duplicate team
        existing_team = self.storage.find_by_field(
            "teams",
            "name",
            name
        )

        if existing_team:
            raise ValueError("Team name already exists.")

        # Check admin user exists
        admin_user = self.storage.find_by_id(
            "users",
            admin
        )

        if admin_user is None:
            raise ValueError("Admin user not found.")

        teams = self.storage.read("teams")

        new_team = {
            "id": self.storage.generate_id(),
            "name": name,
            "description": description,
            "creation_time": current_time(),
            "admin": admin,
            "users": [admin]
        }

        teams.append(new_team)

        self.storage.write("teams", teams)

        return create_response({
            "id": new_team["id"]
        })

    def list_teams(self):
        """
        Returns all teams.
        """

        teams = self.storage.read("teams")

        response = []

        for team in teams:
            response.append({
                "name": team.get("name"),
                "description": team.get("description"),
                "creation_time": team.get("creation_time"),
                "admin": team.get("admin")
            })

        return create_response(response)

    def describe_team(self, request):
        """
        Returns details of a team.
        """

        data = parse_request(request)

        team_id = data["id"]

        team = self.storage.find_by_id("teams", team_id)

        if team is None:
            raise ValueError("Team not found.")

        return create_response({
            "name": team["name"],
            "description": team["description"],
            "creation_time": team["creation_time"],
            "admin": team["admin"]
        })

    def update_team(self, request):
        """
        Updates an existing team.
        """

        data = parse_request(request)

        team_id = data["id"]
        updated_team = data["team"]

        team = self.storage.find_by_id("teams", team_id)

        if team is None:
            raise ValueError("Team not found.")

        validate_name(updated_team["name"])
        validate_description(updated_team["description"])

        # Check if admin exists
        admin = self.storage.find_by_id(
            "users",
            updated_team["admin"]
        )

        if admin is None:
            raise ValueError("Admin user not found.")

        # Team name must remain unique
        if updated_team["name"] != team["name"]:

            existing_team = self.storage.find_by_field(
                "teams",
                "name",
                updated_team["name"]
            )

            if existing_team:
                raise ValueError("Team name already exists.")

        # Update values
        team["name"] = updated_team["name"]
        team["description"] = updated_team["description"]
        team["admin"] = updated_team["admin"]

        # Ensure admin is always a member
        if updated_team["admin"] not in team["users"]:
            team["users"].append(updated_team["admin"])

        self.storage.update_by_id(
            "teams",
            team_id,
            team
        )

        return create_response({
            "message": "Team updated successfully."
        })

    def add_users_to_team(self, request):
        """
        Adds users to an existing team.
        """

        data = parse_request(request)

        team_id = data["id"]
        user_ids = data["users"]

        if len(user_ids) > 50:
            raise ValueError("Cannot add more than 50 users in one request.")

        team = self.storage.find_by_id("teams", team_id)

        if team is None:
            raise ValueError("Team not found.")

        current_users = team["users"]

        # Check total users limit
        if len(current_users) + len(user_ids) > 50:
            raise ValueError("A team cannot have more than 50 users.")

        for user_id in user_ids:

            user = self.storage.find_by_id(
                "users",
                user_id
            )

            if user is None:
                raise ValueError(f"User {user_id} not found.")

            if user_id not in current_users:
                current_users.append(user_id)

        team["users"] = current_users

        self.storage.update_by_id(
            "teams",
            team_id,
            team
        )

        return create_response({
            "message": "Users added successfully."
        })

    def remove_users_from_team(self, request):
        """
        Removes users from a team.
        """

        data = parse_request(request)

        team_id = data["id"]
        user_ids = data["users"]

        if len(user_ids) > 50:
            raise ValueError("Cannot remove more than 50 users in one request.")

        team = self.storage.find_by_id("teams", team_id)

        if team is None:
            raise ValueError("Team not found.")

        current_users = team["users"]

        for user_id in user_ids:

            # Admin cannot be removed
            if user_id == team["admin"]:
                raise ValueError("Cannot remove the team admin.")

            if user_id in current_users:
                current_users.remove(user_id)

        team["users"] = current_users

        self.storage.update_by_id(
            "teams",
            team_id,
            team
        )

        return create_response({
            "message": "Users removed successfully."
        })

    def list_team_users(self, request):
        """
        Lists all users belonging to a team.
        """

        data = parse_request(request)

        team_id = data["id"]

        team = self.storage.find_by_id("teams", team_id)

        if team is None:
            raise ValueError("Team not found.")

        response = []

        for user_id in team["users"]:

            user = self.storage.find_by_id(
                "users",
                user_id
            )

            if user:
                response.append({
                    "id": user["id"],
                    "name": user["name"],
                    "display_name": user["display_name"]
                })

        return create_response(response)