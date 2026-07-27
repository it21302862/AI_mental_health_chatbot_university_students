"""
chain.py

Memory-aware RAG Chain
"""

from operator import itemgetter

from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


class RAGChain:

    def __init__(
        self,
        llm,
        retriever,
        prompt,
        memory,
    ):

        self.llm = llm
        self.retriever = retriever
        self.prompt = prompt
        self.memory = memory

    def build(self):

        chain = (
            {
                "context": itemgetter("question") | self.retriever,
                "question": itemgetter("question"),
                "history": RunnablePassthrough.assign(
                    history=lambda x: self.memory.get_history()
                )
                | itemgetter("history"),
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

        print("Memory-Aware RAG Chain Built Successfully.")

        return chain