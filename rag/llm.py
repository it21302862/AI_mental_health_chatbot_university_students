"""
llm.py

Initializes the Groq LLM.
"""

from langchain_groq import ChatGroq


def initialize_llm(

    api_key: str,

    model_name: str,

):

    llm = ChatGroq(

        groq_api_key=api_key,

        model=model_name,

        temperature=0.2,

        max_tokens=1024,
    )

    print("LLM Loaded.")

    return llm