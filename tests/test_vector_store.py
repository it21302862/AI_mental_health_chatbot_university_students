from config import *

from rag.loader import load_documents
from rag.splitter import split_documents
from rag.embedding import get_embedding_model
from rag.vector_store import VectorStoreManager


def main():

    docs = load_documents(PDF_DIRECTORY)

    chunks = split_documents(
        docs,
        CHUNK_SIZE,
        CHUNK_OVERLAP
    )

    embedding_model = get_embedding_model(
        EMBEDDING_MODEL
    )

    manager = VectorStoreManager(

        CHROMA_DIRECTORY,

        embedding_model

    )

    vector_db = manager.create_vector_store(
        chunks
    )

    print("--------------------------------")

    print(vector_db._collection.count())

    print("--------------------------------")


if __name__ == "__main__":
    main()