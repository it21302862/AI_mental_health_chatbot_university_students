"""
Updates the persistent user profile.
"""


class ProfileUpdater:

    def __init__(self, user_memory):

        self.user_memory = user_memory


    def update(
        self,
        user_id,
        profile
    ):

        if not profile:
            return


        user = self.user_memory.get_user(
            user_id
        )


        if user is None:

            user = {
                "profile": {},
                "issues": [],
                "conversation": []
            }


        # Ensure profile section exists
        if "profile" not in user:

            user["profile"] = {}



        # Update only inside profile
        for key, value in profile.items():

            user["profile"][key] = value



        self.user_memory.save_user(
            user_id,
            user
        )