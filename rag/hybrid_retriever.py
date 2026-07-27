"""
hybrid_retriever.py

Combines Chroma semantic retrieval with BM25 keyword retrieval.
"""

from rank_bm25 import BM25Okapi


class HybridRetriever:

    def __init__(self, vector_db, documents):

        self.vector_db = vector_db
        self.documents = documents

        self.corpus = [
            doc.page_content.split()
            for doc in documents
        ]

        self.bm25 = BM25Okapi(self.corpus)

        print("Hybrid Retriever Initialized.")

    def retrieve(
        self,
        query,
        k_semantic=3,
        k_keyword=3,
    ):

        # -------------------
        # Semantic Search
        # -------------------

        semantic_docs = self.vector_db.similarity_search(
            query,
            k=k_semantic,
        )

        # -------------------
        # BM25 Search
        # -------------------

        keyword_docs = self.bm25.get_top_n(
            query.split(),
            self.documents,
            n=k_keyword,
        )

        # -------------------
        # Merge Results
        # -------------------

        merged = []

        seen = set()

        for doc in semantic_docs + keyword_docs:

            if doc.page_content not in seen:

                seen.add(doc.page_content)

                merged.append(doc)

        return merged