import json
import os

from config_loader import ConfigLoader


class UserStorage:
    def __init__(self):
        self.config = ConfigLoader("../config/config.yml").load()

        if self.config["data"]["data_folder"] not in os.listdir(".."):
            os.makedirs(self.config["data"]["data_folder"], exist_ok=True)

        self.users_data = self.config["data"]["users_data"]

        if not os.path.exists(self.users_data):
            with open(self.users_data, "w", encoding="utf-8") as f:
                json.dump({"users": {}}, f, indent=4)

    def _read(self):
        with open(self.users_data, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data):
        with open(self.users_data, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def signup(self, username, gmail, password):
        data = self._read()

        if username in data["users"]:
            return False, "Username already exists"
        elif " " in username or " " in gmail or " " in password:
            return False, "Data cannot contain spaces"

        users = data["users"]
        for user in users:
            if not gmail in users[user]["gmail"]:
                continue
            else:
                return False, "Gmail already exists"

        data["users"][username] = {
            "gmail": gmail,
            "password": password
        }

        self._write(data)
        return True, "Account created successfully"

    def login(self, username, password):
        data = self._read()

        if username not in data["users"]:
            return False, "User not found"

        if data["users"][username]["password"] != password:
            return False, "Wrong password"

        return True, "Login successful"

    def update_account(
        self,
        old_username,
        new_username,
        new_gmail,
        new_password
    ):
        data = self._read()

        if old_username not in data["users"]:
            return False, "User not found"

        if (
            new_username != old_username
            and new_username in data["users"]
        ):
            return False, "Username already exists"

        data["users"][new_username] = {
            "gmail": new_gmail,
            "password": new_password
        }

        if old_username != new_username:
            del data["users"][old_username]

        self._write(data)

        return True, "Account updated"

    def delete_account(self, username):
        data = self._read()

        if username in data["users"]:
            del data["users"][username]
            self._write(data)

            return True

        return False
