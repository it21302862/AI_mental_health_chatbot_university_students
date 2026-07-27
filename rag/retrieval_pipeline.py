"""
retrieval_pipeline.py

Complete retrieval pipeline:
1. Hybrid Retrieval
2. Cross Encoder Reranking
"""

from rag.document_store import load_chunked_documents
from rag.hybrid_retriever import HybridRetriever
from rag.reranker import Reranker


class RetrievalPipeline:

    def __init__(
        self,
        vector_db,
    ):

        print("\nLoading Documents...")

        self.documents = load_chunked_documents()

        print(f"{len(self.documents)} chunks loaded.")

        print("\nInitializing Hybrid Retriever...")

        self.hybrid = HybridRetriever(
            vector_db=vector_db,
            documents=self.documents,
        )

        print("Hybrid Retriever Ready.")

        print("\nLoading Cross Encoder...")

        self.reranker = Reranker()

        print("Cross Encoder Ready.")

    def retrieve(

        self,

        question,

        k_semantic=5,

        k_keyword=5,

        top_k=3,

    ):

        # -------------------------
        # Hybrid Retrieval
        # -------------------------

        retrieved = self.hybrid.retrieve(

            question,

            k_semantic=k_semantic,

            k_keyword=k_keyword,

        )

        # -------------------------
        # Cross Encoder Reranking
        # -------------------------

        ranked = self.reranker.rerank(

            question,

            retrieved,

            top_k=top_k,

        )

        return ranked