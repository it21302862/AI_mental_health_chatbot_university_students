"""
vector_store.py

Creates and loads the Chroma vector database.
"""

from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_chroma import Chroma


class VectorStoreManager:

    def __init__(
        self,
        persist_directory: str,
        embedding_model
    ):

        self.persist_directory = persist_directory
        self.embedding_model = embedding_model

    def create_vector_store(
        self,
        documents: List[Document]
    ):

        print("Creating ChromaDB...")

        vector_db = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_model,
            persist_directory=self.persist_directory,
        )

        print("ChromaDB Created Successfully.")

        return vector_db

    def load_vector_store(self):

        if not Path(self.persist_directory).exists():

            raise FileNotFoundError(
                "Vector Database not found."
            )

        print("Loading existing ChromaDB...")

        return Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embedding_model
        )