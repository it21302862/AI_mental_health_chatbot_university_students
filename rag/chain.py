"""
chain.py

Builds the RAG pipeline using LCEL.
"""

from operator import itemgetter

from langchain_core.output_parsers import StrOutputParser


class RAGChain:

    def __init__(
        self,
        llm,
        retriever,
        prompt,
    ):

        self.llm = llm
        self.retriever = retriever
        self.prompt = prompt

    def build(self):

        chain = (
            {
                "context": itemgetter("question") | self.retriever,
                "question": itemgetter("question"),
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

        print("RAG Chain Built Successfully.")

        return chain