import json
from pathlib import Path


class UserMemory:

    def __init__(self, file_path):

        self.file_path = Path(file_path)

        if not self.file_path.exists():
            self.file_path.write_text("{}")

    def load_users(self):

        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_users(self, data):

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def get_user(self, user_id):

        users = self.load_users()

        if user_id not in users:

            users[user_id] = {

                "issues": [],
                "conversation": []

            }

            self.save_users(users)

        return users[user_id]

    def update_user(self, user_id, issue, question, answer):

        users = self.load_users()

        if user_id not in users:

            users[user_id] = {

                "issues": [],
                "conversation": []

            }

        if issue not in users[user_id]["issues"]:

            users[user_id]["issues"].append(issue)

        users[user_id]["conversation"].append({

            "user": question,
            "assistant": answer

        })

        self.save_users(users)