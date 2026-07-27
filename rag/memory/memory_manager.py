class MemoryManager:

    def __init__(self, user_memory):

        self.user_memory = user_memory

    def get_summary(self, user_id):

        user = self.user_memory.get_user(user_id)

        issues = ", ".join(user["issues"])

        if not issues:

            return "No previous history."

        return f"Previous issues: {issues}"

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