"""
loader.py

Loads PDF documents from the data directory.
"""

from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader


def load_documents(pdf_directory: str) -> List[Document]:
    """
    Load all PDF files from the given directory.

    Args:
        pdf_directory: Folder containing PDF files.

    Returns:
        List of LangChain Document objects.
    """

    pdf_path = Path(pdf_directory)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF directory does not exist: {pdf_directory}"
        )

    loader = DirectoryLoader(
        path=str(pdf_path),
        glob="*.pdf",
        loader_cls=PyPDFLoader,
        show_progress=True,
        use_multithreading=True,
    )

    documents = loader.load()

    print(f"\nLoaded {len(documents)} pages.\n")

    return documents