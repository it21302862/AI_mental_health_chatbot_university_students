from langchain_core.prompts import ChatPromptTemplate



def get_chat_prompt(mode):


    template = f"""

You are an AI mental health assistant for university students.


Response style:

{mode}


Use ONLY the provided context.

Context:

{{context}}


Student message:

{{question}}


Response:

"""


    return ChatPromptTemplate.from_template(
        template
    )