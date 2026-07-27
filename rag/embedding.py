"""
embeddings.py

Loads the embedding model.
"""

from langchain_huggingface import HuggingFaceEmbeddings


def get_embedding_model(model_name: str) -> HuggingFaceEmbeddings:
    """
    Load the HuggingFace embedding model.

    Args:
        model_name: HuggingFace model name.

    Returns:
        Embedding model.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True
        },
    )

    print("Embedding model loaded.\n")

    return embeddings