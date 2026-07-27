from langchain_groq import ChatGroq


def load_llm(
    api_key,
    model_name,
):

    llm = ChatGroq(
        groq_api_key=api_key,
        model=model_name,
        temperature=0.2,
    )

    print("Groq LLM initialized.")

    return llm