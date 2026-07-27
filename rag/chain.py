# """
# chain.py

# Memory-aware RAG Chain
# """

# from operator import itemgetter

# from langchain_core.runnables import RunnablePassthrough
# from langchain_core.output_parsers import StrOutputParser


# class RAGChain:

#     def __init__(
#         self,
#         llm,
#         retriever,
#         prompt,
#         memory,
#     ):

#         self.llm = llm
#         self.retriever = retriever
#         self.prompt = prompt
#         self.memory = memory

#     def build(self):

#         chain = (
#             {
#                 "context": itemgetter("question") | self.retriever,
#                 "question": itemgetter("question"),
#                 "history": RunnablePassthrough.assign(
#                     history=lambda x: self.memory.get_history()
#                 )
#                 | itemgetter("history"),
#             }
#             | self.prompt
#             | self.llm
#             | StrOutputParser()
#         )

#         print("Memory-Aware RAG Chain Built Successfully.")

#         return chain



"""
chain.py

Memory-aware RAG Chain using
Hybrid Retrieval + Reranking + User Profile
"""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda


class RAGChain:

    def __init__(
        self,
        llm,
        retrieval_pipeline,
        prompt,
        memory,
        profile=""
    ):

        self.llm = llm
        self.retrieval_pipeline = retrieval_pipeline
        self.prompt = prompt
        self.memory = memory
        self.profile = profile

    def build(self):

        def prepare_inputs(inputs):

            question = inputs["question"]

            # ------------------------------------
            # Hybrid Retrieval + Cross-Encoder
            # ------------------------------------

            documents = self.retrieval_pipeline.retrieve(question)

            # ------------------------------------
            # Convert Documents -> Context String
            # ------------------------------------

            context = "\n\n".join(
                doc.page_content
                for doc in documents
            )

            # ------------------------------------
            # Return Prompt Variables
            # ------------------------------------

            return {

                "profile": self.profile,

                "history": self.memory.get_history(),

                "context": context,

                "question": question,

            }

        print("\n========== PROFILE SENT TO LLM ==========")
        print(self.profile)
        print("=========================================")

        chain = (

            RunnableLambda(prepare_inputs)

            | self.prompt

            | self.llm

            | StrOutputParser()

        )

        print(
            "Memory-Aware Hybrid RAG Chain Built Successfully."
        )

        return chain