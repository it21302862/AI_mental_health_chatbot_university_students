class MemoryManager:

    def __init__(self, user_memory):

        self.user_memory = user_memory


    def get_profile(self, user_id):

        user = self.user_memory.get_user(user_id)

        if not user or "profile" not in user:
            return {}

        return user["profile"]


    def update_profile(self, user_id, profile_data):

        self.user_memory.update_profile(
            user_id,
            profile_data
        )


    def get_summary(self, user_id):

        user = self.user_memory.get_user(user_id)

        if not user:
            return "No previous history."


        profile = user.get("profile", {})

        issues = user.get("issues", [])


        summary = []


        if profile:

            summary.append("User Profile:")

            for key, value in profile.items():

                summary.append(
                    f"{key}: {value}"
                )


        if issues:

            summary.append(
                f"Previous issues: {', '.join(issues)}"
            )


        if not summary:

            return "No previous history."


        return "\n".join(summary)



    def save_interaction(
        self,
        user_id,
        intent,
        question,
        answer
    ):

        self.user_memory.update_user(

            user_id,
            intent,
            question,
            answer

        )