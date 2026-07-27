"""
reranker.py

Uses a Cross Encoder to rerank retrieved documents.
"""

from sentence_transformers import CrossEncoder


class Reranker:

    def __init__(
        self,
        model_name="cross-encoder/ms-marco-MiniLM-L-6-v2"
    ):

        print("Loading Cross Encoder...")

        self.model = CrossEncoder(model_name)

        print("Cross Encoder Loaded.")

    def rerank(
        self,
        query,
        documents,
        top_k=3,
    ):

        if not documents:
            return []

        pairs = []

        for doc in documents:

            pairs.append(
                (
                    query,
                    doc.page_content
                )
            )

        scores = self.model.predict(pairs)

        ranked = list(
            zip(
                documents,
                scores
            )
        )

        ranked.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return [
            doc
            for doc, score in ranked[:top_k]
        ]