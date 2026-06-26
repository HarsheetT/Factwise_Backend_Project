import json
import os
import uuid


class FileStorage:
    """
    Handles all file-based storage operations.
    Every module (Users, Teams, Boards, Tasks) will use this class.
    """

    def __init__(self):
        self.db_path = "db"

    def get_file_path(self, table_name):
        """
        Returns the full path of a JSON file.
        Example:
            users -> db/users.json
        """
        return os.path.join(self.db_path, f"{table_name}.json")

    def read(self, table_name):
        """
        Reads all records from a JSON file.

        Returns:
            list
        """
        path = self.get_file_path(table_name)

        if not os.path.exists(path):
            return []

        try:
            with open(path, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def write(self, table_name, data):
        """
        Writes data to a JSON file.
        """
        path = self.get_file_path(table_name)

        with open(path, "w") as file:
            json.dump(data, file, indent=4)

    def generate_id(self):
        """
        Generates a unique UUID.
        """
        return str(uuid.uuid4())

    def find_by_id(self, table_name, item_id):
        """
        Finds a record by its ID.

        Returns:
            dict | None
        """
        data = self.read(table_name)

        for item in data:
            if item.get("id") == item_id:
                return item

        return None

    def find_by_field(self, table_name, field, value):
        """
        Finds the first record where field == value.

        Example:
            find_by_field("users", "name", "john")
        """
        data = self.read(table_name)

        for item in data:
            if item.get(field) == value:
                return item

        return None

    def update_by_id(self, table_name, item_id, updated_item):
        """
        Updates an existing record by ID.
        """

        data = self.read(table_name)

        for index, item in enumerate(data):
            if item.get("id") == item_id:
                data[index] = updated_item
                self.write(table_name, data)
                return True

        return False

    def delete_by_id(self, table_name, item_id):
        """
        Deletes a record by ID.
        """

        data = self.read(table_name)

        new_data = [item for item in data if item.get("id") != item_id]

        self.write(table_name, new_data)

        return len(data) != len(new_data)