from project_board_base import ProjectBoardBase

from api.storage.file_storage import FileStorage

from api.utils.helpers import (
    parse_request,
    create_response,
    current_time
)

from api.utils.validators import (
    validate_name,
    validate_description
)

from api.utils.constants import (
    BOARD_STATUS_OPEN,
    BOARD_STATUS_CLOSED,
    TASK_STATUS_OPEN,
    TASK_STATUS_IN_PROGRESS,
    TASK_STATUS_COMPLETE
)


class BoardImplementation(ProjectBoardBase):

    def __init__(self):
        self.storage = FileStorage()

    def create_board(self, request):
        """
        Creates a new project board.
        """

        data = parse_request(request)

        name = data["name"]
        description = data["description"]
        team_id = data["team_id"]

        validate_name(name)
        validate_description(description)

        # Check if team exists
        team = self.storage.find_by_id("teams", team_id)

        if team is None:
            raise ValueError("Team not found.")

        boards = self.storage.read("boards")

        # Board name must be unique within the team
        for board in boards:
            if (
                board["team_id"] == team_id and
                board["name"] == name
            ):
                raise ValueError(
                    "Board name already exists for this team."
                )

        new_board = {
            "id": self.storage.generate_id(),
            "name": name,
            "description": description,
            "team_id": team_id,
            "creation_time": current_time(),
            "status": BOARD_STATUS_OPEN,
            "end_time": None
        }

        boards.append(new_board)

        self.storage.write("boards", boards)

        return create_response({
            "id": new_board["id"]
        })

    def close_board(self, request):

        data = parse_request(request)

        board_id = data["id"]

        board = self.storage.find_by_id(
            "boards",
            board_id
        )

        if board is None:
            raise ValueError("Board not found.")

        tasks = self.storage.read("tasks")

        for task in tasks:

            if (
                task["board_id"] == board_id and
                task["status"] != TASK_STATUS_COMPLETE
            ):
                raise ValueError(
                    "Cannot close board with incomplete tasks."
                )

        board["status"] = BOARD_STATUS_CLOSED

        board["end_time"] = current_time()

        self.storage.update_by_id(
            "boards",
            board_id,
            board
        )

        return create_response({
            "message":"Board closed successfully."
        })

    def add_task(self, request):
        """
        Adds a task to an OPEN board.
        """

        data = parse_request(request)

        board_id = data["board_id"]
        title = data["title"]
        description = data["description"]
        user_id = data["user_id"]

        validate_name(title)
        validate_description(description)

        board = self.storage.find_by_id(
            "boards",
            board_id
        )

        if board is None:
            raise ValueError("Board not found.")

        if board["status"] != BOARD_STATUS_OPEN:
            raise ValueError("Cannot add task to a closed board.")

        user = self.storage.find_by_id(
            "users",
            user_id
        )

        if user is None:
            raise ValueError("User not found.")

        tasks = self.storage.read("tasks")

        for task in tasks:

            if (
                task["board_id"] == board_id and
                task["title"] == title
            ):
                raise ValueError(
                    "Task title already exists on this board."
                )

        new_task = {

            "id": self.storage.generate_id(),

            "board_id": board_id,

            "title": title,

            "description": description,

            "user_id": user_id,

            "creation_time": current_time(),

            "status": TASK_STATUS_OPEN
        }

        tasks.append(new_task)

        self.storage.write("tasks", tasks)

        return create_response({
            "id": new_task["id"]
        })

    def update_task_status(self, request):

        data = parse_request(request)

        task_id = data["id"]

        status = data["status"]

        if status not in [
            TASK_STATUS_OPEN,
            TASK_STATUS_IN_PROGRESS,
            TASK_STATUS_COMPLETE
        ]:
            raise ValueError("Invalid task status.")

        task = self.storage.find_by_id(
            "tasks",
            task_id
        )

        if task is None:
            raise ValueError("Task not found.")

        task["status"] = status

        self.storage.update_by_id(
            "tasks",
            task_id,
            task
        )

        return create_response({
            "message":"Task updated successfully."
        })

    def list_boards(self, request):
        """
        Lists all OPEN boards for a team.
        """

        data = parse_request(request)

        team_id = data["id"]

        boards = self.storage.read("boards")

        response = []

        for board in boards:

            if (
                board["team_id"] == team_id and
                board["status"] == BOARD_STATUS_OPEN
            ):

                response.append({
                    "id": board["id"],
                    "name": board["name"]
                })

        return create_response(response)

    def export_board(self, request):

        import os

        data = parse_request(request)

        board_id = data["id"]

        board = self.storage.find_by_id(
            "boards",
            board_id
        )

        if board is None:
            raise ValueError("Board not found.")

        tasks = self.storage.read("tasks")

        os.makedirs("out", exist_ok=True)

        filename = f"{board['name'].replace(' ','_')}.txt"

        filepath = os.path.join(
            "out",
            filename
        )

        with open(filepath, "w") as file:

            file.write("=" * 50 + "\n")

            file.write(f"BOARD : {board['name']}\n")

            file.write("=" * 50 + "\n\n")

            file.write(f"Description : {board['description']}\n")

            file.write(f"Status : {board['status']}\n\n")

            file.write("TASKS\n")

            file.write("-" * 50 + "\n")

            for task in tasks:

                if task["board_id"] == board_id:

                    file.write(
                        f"""
    Title : {task['title']}
    Assigned To : {task['user_id']}
    Status : {task['status']}
    Description : {task['description']}
    ------------------------------------------
    """
                    )

        return create_response({
            "out_file": filename
        })