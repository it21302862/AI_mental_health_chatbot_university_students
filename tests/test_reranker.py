from config import *

from rag.embedding import get_embedding_model
from rag.vector_store import VectorStoreManager

from rag.document_store import load_chunked_documents
from rag.hybrid_retriever import HybridRetriever
from rag.reranker import Reranker


def main():

    print("\nLoading Embedding Model...")

    embeddings = get_embedding_model(
        EMBEDDING_MODEL
    )

    vector_store = VectorStoreManager(
        persist_directory=CHROMA_DIRECTORY,
        embedding_model=embeddings,
    )

    vector_db = vector_store.load_vector_store()

    documents = load_chunked_documents()

    hybrid = HybridRetriever(
        vector_db,
        documents,
    )

    reranker = Reranker()

    question = "I am stressed because of university exams"

    print("\nQuestion:")
    print(question)

    print("\nHybrid Retrieval...")

    retrieved = hybrid.retrieve(
        question,
        k_semantic=5,
        k_keyword=5,
    )

    print(f"\nRetrieved {len(retrieved)} documents")

    print("\nReranking...\n")

    ranked = reranker.rerank(
        question,
        retrieved,
        top_k=3,
    )

    print("Top Documents")
    print("=" * 50)

    for i, doc in enumerate(ranked, start=1):

        print(f"\nDocument {i}")

        print("-" * 50)

        print(
            doc.metadata.get(
                "source",
                "Unknown"
            )
        )

        print(
            f"Page: {doc.metadata.get('page')}"
        )

        print()

        print(
            doc.page_content[:500]
        )


if __name__ == "__main__":
    main()