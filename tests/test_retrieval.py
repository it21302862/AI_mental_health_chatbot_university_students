from config import *

from rag.embedding import get_embedding_model
from rag.vector_store import VectorStoreManager
from rag.retriever import RetrieverManager


def main():

    embeddings = get_embedding_model(
        EMBEDDING_MODEL
    )


    vector_store = VectorStoreManager(
        persist_directory=CHROMA_DIRECTORY,
        embedding_model=embeddings
    )


    vector_db = vector_store.load_vector_store()


    retriever_manager = RetrieverManager(
        vector_store=vector_db,
        k=5
    )


    retriever = retriever_manager.get_retriever()


    question = "What are the symptoms of anxiety?"


    documents = retriever.invoke(
        question
    )


    print("\nRetrieved Documents")
    print("--------------------------")


    for i, doc in enumerate(documents):

        print(f"\nDocument {i+1}")
        print("--------------------------")

        print(doc.page_content[:1000])



if __name__ == "__main__":
    main()