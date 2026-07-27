"""
document_store.py

Loads all chunked documents.
"""

from rag.loader import load_documents
from rag.splitter import split_documents

from config import *


def load_chunked_documents():

    docs = load_documents(
        PDF_DIRECTORY
    )

    chunks = split_documents(
        docs,
        CHUNK_SIZE,
        CHUNK_OVERLAP,
    )

    return chunks