from config import *

from rag.embedding import get_embedding_model
from rag.vector_store import VectorStoreManager
from rag.retriever import RetrieverManager
from rag.prompts import get_chat_prompt
from rag.llm import load_llm
from rag.chain import RAGChain

from rag.classifier import classify_intent
from rag.response_modes import RESPONSE_MODES
from rag.source_formatter import SourceFormatter


def main():

    print("\n==============================")
    print("Loading Embedding Model...")
    print("==============================")

    embeddings = get_embedding_model(
        EMBEDDING_MODEL
    )

    print("\n==============================")
    print("Loading Vector Database...")
    print("==============================")

    vector_store_manager = VectorStoreManager(
        persist_directory=CHROMA_DIRECTORY,
        embedding_model=embeddings,
    )

    vector_db = vector_store_manager.load_vector_store()

    print("\n==============================")
    print("Loading Retriever...")
    print("==============================")

    retriever_manager = RetrieverManager(
        vector_store=vector_db,
        k=3,
    )

    retriever = retriever_manager.get_retriever()

    print("\n==============================")
    print("Loading LLM...")
    print("==============================")

    llm = load_llm(
        GROQ_API_KEY,
        LLM_MODEL,
    )

    print("\n==============================")
    print("Mental Health Chatbot Ready")
    print("Type 'exit' to quit.")
    print("==============================")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            print("\nGoodbye!")
            break

        # -----------------------------
        # Detect Intent
        # -----------------------------

        intent = classify_intent(question)

        print(f"\nDetected Intent : {intent}")

        # -----------------------------
        # Select Prompt
        # -----------------------------

        prompt = get_chat_prompt(
            RESPONSE_MODES[intent]
        )

        # -----------------------------
        # Build RAG Chain
        # -----------------------------

        rag_chain = RAGChain(
            llm=llm,
            retriever=retriever,
            prompt=prompt,
        )

        chain = rag_chain.build()

        print("\nGenerating Response...\n")

        # response = chain.invoke(
        #     {
        #         "question": question
        #     }
        # )

        documents = retriever.invoke(question)

        response = chain.invoke(
            {
                "question": question
            }
        )

        sources = SourceFormatter.format(documents)

        print("\nAssistant:\n")

        print(response)

        print("\n------------------------")
        print("Sources")
        print("------------------------")

        print(sources)

        # print("Assistant:\n")
        # print(response)


if __name__ == "__main__":
    main()