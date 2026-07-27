from config import *

from rag.embedding import get_embedding_model
from rag.vector_store import VectorStoreManager

from rag.document_store import load_chunked_documents
from rag.hybrid_retriever import HybridRetriever


def main():

    print("\n==============================")
    print("Loading Embedding Model...")
    print("==============================")

    embeddings = get_embedding_model(
        EMBEDDING_MODEL
    )

    print("\n==============================")
    print("Loading ChromaDB...")
    print("==============================")

    vector_store_manager = VectorStoreManager(
        persist_directory=CHROMA_DIRECTORY,
        embedding_model=embeddings,
    )

    vector_db = vector_store_manager.load_vector_store()

    print("\n==============================")
    print("Loading Documents...")
    print("==============================")

    documents = load_chunked_documents()

    print(f"Loaded {len(documents)} chunks.")

    print("\n==============================")
    print("Initializing Hybrid Retriever...")
    print("==============================")

    hybrid = HybridRetriever(
        vector_db=vector_db,
        documents=documents,
    )

    question = "I am stressed because of university exams"

    print("\nQuestion:")
    print(question)

    print("\n==============================")
    print("Retrieved Documents")
    print("==============================")

    results = hybrid.retrieve(question)

    for i, doc in enumerate(results, start=1):

        print(f"\nDocument {i}")
        print("-" * 50)

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Unknown")

        print(f"Source : {source}")
        print(f"Page   : {page}")

        print()
        print(doc.page_content[:500])


if __name__ == "__main__":
    main()