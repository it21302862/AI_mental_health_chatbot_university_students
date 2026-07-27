"""
vector_store.py

Handles creation, loading, deletion, and management of the vector database.

Author: Sanaya
Project: AI Mental Health Chatbot
"""

from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_chroma import Chroma


class VectorStoreManager:
    """
    Handles all vector database operations.
    """

    def __init__(
        self,
        persist_directory: str,
        embedding_model,
    ):

        self.persist_directory = Path(persist_directory)
        self.embedding_model = embedding_model

    # --------------------------------------------------
    # Create Chroma Database
    # --------------------------------------------------

    def create_vector_store(
        self,
        documents: List[Document],
    ) -> Chroma:

        print("\nCreating Chroma Vector Database...")

        vector_db = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_model,
            persist_directory=str(self.persist_directory),
        )

        print("ChromaDB created successfully.")

        return vector_db

    # --------------------------------------------------
    # Load Existing Database
    # --------------------------------------------------

    def load_vector_store(self) -> Chroma:

        if not self.persist_directory.exists():

            raise FileNotFoundError(
                f"Vector database not found at:\n{self.persist_directory}"
            )

        print("\nLoading existing ChromaDB...")

        vector_db = Chroma(
            persist_directory=str(self.persist_directory),
            embedding_function=self.embedding_model,
        )

        print("ChromaDB loaded successfully.")

        return vector_db

    # --------------------------------------------------
    # Check Database Exists
    # --------------------------------------------------

    def exists(self) -> bool:

        return self.persist_directory.exists()

    # --------------------------------------------------
    # Delete Database
    # --------------------------------------------------

    def delete_vector_store(self):

        import shutil

        if self.persist_directory.exists():

            shutil.rmtree(self.persist_directory)

            print("Existing ChromaDB deleted.")

        else:

            print("No ChromaDB found to delete.")

    # --------------------------------------------------
    # Rebuild Database
    # --------------------------------------------------

    def rebuild_vector_store(
        self,
        documents: List[Document],
    ) -> Chroma:

        self.delete_vector_store()

        return self.create_vector_store(documents)

    # --------------------------------------------------
    # Information
    # --------------------------------------------------

    def info(self):

        print("\n========== Vector Database ==========")

        print(f"Database Type      : ChromaDB")
        print(f"Persist Directory  : {self.persist_directory}")

        print("=====================================\n")