"""
retriever.py

Handles retrieval from the vector database.
"""


class RetrieverManager:

    def __init__(
        self,
        vector_store,
        k: int = 5,
    ):

        self.vector_store = vector_store
        self.k = k

    def get_retriever(self):

        print("Initializing Retriever...")

        retriever = self.vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": self.k,
                "fetch_k":20
            }
        )

        print("Retriever Ready.")

        return retriever