from config import *

from rag.loader import load_documents
from rag.splitter import split_documents
from rag.embedding import get_embedding_model


def main():

    docs = load_documents(PDF_DIRECTORY)

    chunks = split_documents(
        docs,
        CHUNK_SIZE,
        CHUNK_OVERLAP
    )

    embeddings = get_embedding_model(
        EMBEDDING_MODEL
    )

    print("--------------------------------")

    print(f"Pages Loaded : {len(docs)}")

    print(f"Chunks : {len(chunks)}")

    print("Everything works!")

    print("--------------------------------")


if __name__ == "__main__":
    main()