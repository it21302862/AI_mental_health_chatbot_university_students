# from config import *

# from rag.embedding import get_embedding_model
# from rag.vector_store import VectorStoreManager
# from rag.retriever import RetrieverManager
# from rag.prompts import get_chat_prompt
# from rag.llm import load_llm
# from rag.chain import RAGChain

# from rag.classifier import classify_intent
# from rag.response_modes import RESPONSE_MODES
# from rag.source_formatter import SourceFormatter

# # Session Memory
# from rag.memory.conversation_memory import ConversationMemory

# # Persistent Memory
# from rag.memory.user_memory import UserMemory
# from rag.memory.memory_manager import MemoryManager

# # Safety
# from rag.safety import check_safety
# from rag.safety_response import SAFETY_RESPONSES

# from rag.memory.profile_extractor import ProfileExtractor
# from rag.memory.profile_updater import ProfileUpdater


# def main():

#     print("\n==============================")
#     print("Loading Embedding Model...")
#     print("==============================")

#     embeddings = get_embedding_model(
#         EMBEDDING_MODEL
#     )

#     print("\n==============================")
#     print("Loading Vector Database...")
#     print("==============================")

#     vector_store_manager = VectorStoreManager(
#         persist_directory=CHROMA_DIRECTORY,
#         embedding_model=embeddings,
#     )

#     vector_db = vector_store_manager.load_vector_store()

#     print("\n==============================")
#     print("Loading Retriever...")
#     print("==============================")

#     retriever_manager = RetrieverManager(
#         vector_store=vector_db,
#         k=3,
#     )

#     retriever = retriever_manager.get_retriever()

#     print("\n==============================")
#     print("Loading LLM...")
#     print("==============================")

#     llm = load_llm(
#         GROQ_API_KEY,
#         LLM_MODEL,
#     )

#     # =====================================================
#     # Persistent Memory
#     # =====================================================

#     user_memory = UserMemory(USER_MEMORY_DB)

#     memory_manager = MemoryManager(user_memory)

#     profile_extractor = ProfileExtractor()
#     profile_updater = ProfileUpdater(user_memory)

#     USER_ID = "student001"

#     print("\n==============================")
#     print("User Profile")
#     print("==============================")

#     print(memory_manager.get_summary(USER_ID))

#     # =====================================================
#     # Session Memory
#     # =====================================================

#     memory = ConversationMemory(
#         max_messages=10
#     )

#     print("\n==============================")
#     print("Mental Health Chatbot Ready")
#     print("Type 'exit' to quit.")
#     print("==============================")

#     while True:

#         question = input("\nYou: ")

#         profile = profile_extractor.extract(question)

#         profile_updater.update(
#             USER_ID,
#             profile
#         )

#         print("\nCurrent User Profile")
#         print("-----------------------")

#         print(
#             memory_manager.get_summary(USER_ID)
#         )

#         if question.lower() == "exit":

#             print("\nGoodbye!")
#             break

#         # =====================================================
#         # Safety Check
#         # =====================================================

#         safety_status = check_safety(question)

#         if safety_status != "safe":

#             print("\nAssistant:\n")
#             print(SAFETY_RESPONSES[safety_status])

#             continue

#         # =====================================================
#         # Save User Message
#         # =====================================================

#         memory.add_user_message(question)

#         print("\nCurrent Conversation Memory")
#         print("------------------------------")

#         print(memory.get_history())

#         # =====================================================
#         # Intent Detection
#         # =====================================================

#         intent = classify_intent(question)

#         print(f"\nDetected Intent : {intent}")

#         # =====================================================
#         # Prompt Selection
#         # =====================================================

#         prompt = get_chat_prompt(
#             RESPONSE_MODES[intent]
#         )

#         # =====================================================
#         # Build RAG Chain
#         # =====================================================

#         rag_chain = RAGChain(

#             llm=llm,

#             retriever=retriever,

#             prompt=prompt,

#             memory=memory

#         )

#         chain = rag_chain.build()

#         print("\nGenerating Response...\n")

#         # =====================================================
#         # Retrieve Supporting Documents
#         # =====================================================

#         documents = retriever.invoke(question)

#         # =====================================================
#         # Generate Response
#         # =====================================================

#         response = chain.invoke(

#             {
#                 "question": question
#             }

#         )

#         # =====================================================
#         # Save Session Memory
#         # =====================================================

#         memory.add_ai_message(response)

#         # =====================================================
#         # Save Persistent Memory
#         # =====================================================

#         memory_manager.save_interaction(

#             user_id=USER_ID,

#             intent=intent,

#             question=question,

#             answer=response

#         )

#         # =====================================================
#         # Sources
#         # =====================================================

#         sources = SourceFormatter.format(documents)

#         print("\nAssistant:\n")

#         print(response)

#         print("\n------------------------")
#         print("Sources")
#         print("------------------------")

#         print(sources)


# if __name__ == "__main__":
#     main()



from config import *

from rag.embedding import get_embedding_model
from rag.vector_store import VectorStoreManager
from rag.retrieval_pipeline import RetrievalPipeline
from rag.prompts import get_chat_prompt
from rag.llm import load_llm
from rag.chain import RAGChain

from rag.classifier import classify_intent
from rag.response_modes import RESPONSE_MODES
from rag.source_formatter import SourceFormatter

# Session Memory
from rag.memory.conversation_memory import ConversationMemory

# Persistent Memory
from rag.memory.user_memory import UserMemory
from rag.memory.memory_manager import MemoryManager
from rag.memory.profile_extractor import ProfileExtractor
from rag.memory.profile_updater import ProfileUpdater

# Safety
from rag.safety import check_safety
from rag.safety_response import SAFETY_RESPONSES


def main():

    print("\n==============================")
    print("Loading Embedding Model...")
    print("==============================")

    embeddings = get_embedding_model(
        EMBEDDING_MODEL
    )

    print("\n==============================")
    print("Loading Vector Database...")
    print("==============================")

    vector_store_manager = VectorStoreManager(
        persist_directory=CHROMA_DIRECTORY,
        embedding_model=embeddings,
    )

    vector_db = vector_store_manager.load_vector_store()

    print("\n==============================")
    print("Loading Retrieval Pipeline...")
    print("==============================")

    retrieval_pipeline = RetrievalPipeline(
        vector_db=vector_db
    )

    print("\n==============================")
    print("Loading LLM...")
    print("==============================")

    llm = load_llm(
        GROQ_API_KEY,
        LLM_MODEL,
    )

    # =====================================================
    # Persistent Memory
    # =====================================================

    user_memory = UserMemory(USER_MEMORY_DB)

    memory_manager = MemoryManager(user_memory)

    profile_extractor = ProfileExtractor()

    profile_updater = ProfileUpdater(user_memory)

    USER_ID = "student001"

    print("\n==============================")
    print("User Profile")
    print("==============================")

    print(
        memory_manager.get_summary(USER_ID)
    )

    # =====================================================
    # Session Memory
    # =====================================================

    memory = ConversationMemory(
        max_messages=10
    )

    print("\n==============================")
    print("Mental Health Chatbot Ready")
    print("Type 'exit' to quit.")
    print("==============================")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":

            print("\nCurrent User Profile")
            print("-----------------------")

            print(
                memory_manager.get_summary(USER_ID)
            )

            print("\nGoodbye!")

            break

        # =====================================================
        # Update User Profile
        # =====================================================

        profile = profile_extractor.extract(
            question
        )

        print("\nExtracted Profile:")
        print(profile)

        profile_updater.update(
            USER_ID,
            profile
        )

        print("\nCurrent User Profile")
        print("-----------------------")

        print(
            memory_manager.get_summary(USER_ID)
        )

        # =====================================================
        # Safety Check
        # =====================================================

        safety_status = check_safety(question)

        if safety_status != "safe":

            print("\nAssistant:\n")

            print(
                SAFETY_RESPONSES[safety_status]
            )

            continue

        # =====================================================
        # Save User Message
        # =====================================================

        memory.add_user_message(
            question
        )

        print("\nCurrent Conversation Memory")
        print("------------------------------")

        print(
            memory.get_history()
        )

        # =====================================================
        # Intent Detection
        # =====================================================

        intent = classify_intent(
            question
        )

        print(
            f"\nDetected Intent : {intent}"
        )

        # =====================================================
        # Prompt Selection
        # =====================================================

        prompt = get_chat_prompt(
            RESPONSE_MODES[intent]
        )

        # =====================================================
        # Build RAG Chain
        # =====================================================

        # =====================================================
        # Build User Profile Context
        # =====================================================

        user_profile = memory_manager.get_profile(
            USER_ID
        )

        previous_summary = memory_manager.get_summary(
            USER_ID
        )


        full_profile = f"""
        ==============================
        User Profile
        ==============================

        """

        if user_profile:

            for key, value in user_profile.items():

                full_profile += f"{key}: {value}\n"

        else:

            full_profile += "No profile information available.\n"


        full_profile += f"""

        ==============================
        Previous History
        ==============================

        {previous_summary}

        """


        print("\n========== COMPLETE PROFILE SENT TO LLM ==========")
        print(full_profile)
        print("===================================================")



        # =====================================================
        # Build RAG Chain
        # =====================================================

        rag_chain = RAGChain(

            llm=llm,

            retrieval_pipeline=retrieval_pipeline,

            prompt=prompt,

            memory=memory,

            profile=full_profile

        )

        chain = rag_chain.build()

        print("\nGenerating Response...\n")

        # =====================================================
        # Retrieve Documents
        # =====================================================

        documents = retrieval_pipeline.retrieve(
            question
        )

        # =====================================================
        # Generate Answer
        # =====================================================

        response = chain.invoke(
            {
                "question": question
            }
        )

        # =====================================================
        # Save Session Memory
        # =====================================================

        memory.add_ai_message(
            response
        )

        # =====================================================
        # Save Persistent Memory
        # =====================================================

        memory_manager.save_interaction(

            user_id=USER_ID,

            intent=intent,

            question=question,

            answer=response

        )

        # =====================================================
        # Sources
        # =====================================================

        sources = SourceFormatter.format(
            documents
        )

        print("\nAssistant:\n")

        print(response)

        print("\n------------------------")
        print("Sources")
        print("------------------------")

        for source in sources:
            print(source)


if __name__ == "__main__":
    main()