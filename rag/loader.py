# """
# loader.py

# Loads PDF documents from the data directory.
# """

# from pathlib import Path
# from typing import List

# from langchain_core.documents import Document
# from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader


# def load_documents(pdf_directory: str) -> List[Document]:
#     """
#     Load all PDF files from the given directory.

#     Args:
#         pdf_directory: Folder containing PDF files.

#     Returns:
#         List of LangChain Document objects.
#     """

#     pdf_path = Path(pdf_directory)

#     if not pdf_path.exists():
#         raise FileNotFoundError(
#             f"PDF directory does not exist: {pdf_directory}"
#         )

#     loader = DirectoryLoader(
#         path=str(pdf_path),
#         glob="*.pdf",
#         loader_cls=PyPDFLoader,
#         show_progress=True,
#         use_multithreading=True,
#     )

#     documents = loader.load()

#     print(f"\nLoaded {len(documents)} pages.\n")

#     return documents


"""
loader.py

Loads all PDF documents recursively from data folder.
"""

from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document



def load_documents(data_directory):

    documents = []

    data_path = Path(data_directory)


    pdf_files = list(
        data_path.rglob("*.pdf")
    )


    print(f"\nFound {len(pdf_files)} PDF files.")


    for pdf_file in pdf_files:

        print(f"Loading: {pdf_file}")


        loader = PyPDFLoader(
            str(pdf_file)
        )


        pages = loader.load()


        category = pdf_file.parent.name


        for page in pages:

            page.metadata["category"] = category
            page.metadata["source"] = pdf_file.name


        documents.extend(pages)


    print(
        f"\nTotal pages loaded: {len(documents)}"
    )


    return documents