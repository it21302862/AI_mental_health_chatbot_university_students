from config import *
from rag.llm import load_llm

def main():

    print("API KEY:", GROQ_API_KEY)
    print("MODEL:", LLM_MODEL)

    llm = load_llm(
        GROQ_API_KEY,
        LLM_MODEL
    )

    response = llm.invoke("Hello! Who are you?")

    print(response.content)

if __name__ == "__main__":
    main()