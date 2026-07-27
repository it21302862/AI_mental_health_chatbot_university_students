import json
from pathlib import Path


class UserMemory:

    def __init__(self, file_path):

        self.file_path = Path(file_path)

        if not self.file_path.exists():

            self.file_path.write_text("{}")


    def load_users(self):

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)



    def save_users(self, data):

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )



    def create_default_user(self):

        return {

            "profile": {},

            "issues": [],

            "conversation": []

        }



    def save_user(
        self,
        user_id,
        user_data
    ):

        users = self.load_users()

        users[user_id] = user_data

        self.save_users(users)



    def get_user(
        self,
        user_id
    ):

        users = self.load_users()


        if user_id not in users:

            users[user_id] = self.create_default_user()

            self.save_users(users)


        return users[user_id]



    # =====================================
    # Profile Management
    # =====================================

    def update_profile(
        self,
        user_id,
        profile_data
    ):

        users = self.load_users()


        if user_id not in users:

            users[user_id] = self.create_default_user()


        if "profile" not in users[user_id]:

            users[user_id]["profile"] = {}


        users[user_id]["profile"].update(
            profile_data
        )


        self.save_users(users)



    # =====================================
    # Conversation + Issue Memory
    # =====================================

    def update_user(
        self,
        user_id,
        issue,
        question,
        answer
    ):

        users = self.load_users()


        if user_id not in users:

            users[user_id] = self.create_default_user()



        if issue not in users[user_id]["issues"]:

            users[user_id]["issues"].append(
                issue
            )



        users[user_id]["conversation"].append({

            "user": question,

            "assistant": answer

        })


        self.save_users(users)