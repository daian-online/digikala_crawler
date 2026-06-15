import json
import os

DATA_PATH = "../data/data.json"


class UserStorage:
    def __init__(self):
        os.makedirs("data", exist_ok=True)
        if not os.path.exists(DATA_PATH):
            with open(DATA_PATH, "w", encoding="utf-8") as f:
                json.dump({"users": {}}, f)

    def _read(self):
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data):
        with open(DATA_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    # ---------- AUTH ----------
    def signup(self, username, password):
        data = self._read()

        if username in data["users"]:
            return False, "User already exists"

        data["users"][username] = {
            "password": password
        }

        self._write(data)
        return True, "Account created"

    def login(self, username, password):
        data = self._read()

        user = data["users"].get(username)
        if not user:
            return False, "User not found"

        if user["password"] != password:
            return False, "Invalid password"

        return True, "Login successful"

    def delete_account(self, username):
        data = self._read()

        if username in data["users"]:
            del data["users"][username]
            self._write(data)
            return True

        return False