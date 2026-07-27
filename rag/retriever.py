"""
retriever.py

Creates the Retriever.
"""

from langchain_core.vectorstores import VectorStoreRetriever


def create_retriever(
    vector_db,
    top_k: int
) -> VectorStoreRetriever:

    retriever = vector_db.as_retriever(

        search_type="similarity",

        search_kwargs={
            "k": top_k
        }
    )

    print("Retriever Created.")

    return retriever