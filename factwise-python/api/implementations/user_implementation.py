from user_base import UserBase

from api.storage.file_storage import FileStorage

from api.utils.helpers import *

from api.utils.validators import *


class UserImplementation(UserBase):

    def __init__(self):
        self.storage = FileStorage()

    def create_user(self, request: str):
        """
        Creates a new user.
        """

        # Convert JSON string into dictionary
        data = parse_request(request)

        name = data["name"]
        display_name = data["display_name"]

        # Validate input
        validate_name(name)
        validate_display_name(display_name)

        # Read existing users
        users = self.storage.read("users")

        # Check duplicate username
        existing_user = self.storage.find_by_field(
            "users",
            "name",
            name
        )

        if existing_user:
            raise ValueError("User name already exists.")

        # Create new user
        new_user = {
            "id": self.storage.generate_id(),
            "name": name,
            "display_name": display_name,
            "creation_time": current_time()
        }

        # Save user
        users.append(new_user)
        self.storage.write("users", users)

        # Return only the ID
        return create_response({
            "id": new_user["id"]
        })

    def list_users(self):
        """
        Returns all users.
        """

        users = self.storage.read("users")

        response = []

        for user in users:
            response.append({
                "name": user.get("name"),
                "display_name": user.get("display_name"),
                "creation_time": user.get("creation_time")
            })

        return create_response(response)

    def describe_user(self, request):
        """
        Returns details of a single user.
        """

        data = parse_request(request)

        user_id = data["id"]

        user = self.storage.find_by_id("users", user_id)

        if user is None:
            raise ValueError("User not found.")

        return create_response({
            "name": user["name"],
            "display_name": user["display_name"],
            "creation_time": user["creation_time"]
        })

    def update_user(self, request):
        """
        Updates a user's display name.
        User name cannot be updated.
        """

        data = parse_request(request)

        user_id = data["id"]
        updated_user = data["user"]

        # Find user
        user = self.storage.find_by_id("users", user_id)

        if user is None:
            raise ValueError("User not found.")

        # Validate display name
        validate_display_name(updated_user["display_name"])

        # Username cannot be updated
        user["display_name"] = updated_user["display_name"]

        success = self.storage.update_by_id(
            "users",
            user_id,
            user
        )

        if not success:
            raise ValueError("Failed to update user.")

        return create_response({
            "message": "User updated successfully."
        })

    def get_user_teams(self, request):
        """
        Returns all teams a user belongs to.
        """

        data = parse_request(request)

        user_id = data["id"]

        # Check user exists
        user = self.storage.find_by_id(
            "users",
            user_id
        )

        if user is None:
            raise ValueError("User not found.")

        teams = self.storage.read("teams")

        response = []

        for team in teams:

            if user_id in team["users"]:

                response.append({

                    "name": team["name"],

                    "description": team["description"],

                    "creation_time": team["creation_time"]

                })

        return create_response(response)