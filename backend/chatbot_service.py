"""
chat_service.py

Main chatbot service used by FastAPI.
Contains the entire chatbot pipeline.
"""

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

from rag.memory.conversation_memory import ConversationMemory
from rag.memory.user_memory import UserMemory
from rag.memory.memory_manager import MemoryManager
from rag.memory.profile_extractor import ProfileExtractor
from rag.memory.profile_updater import ProfileUpdater

from rag.safety import check_safety
from rag.safety_response import SAFETY_RESPONSES


class ChatbotService:

    def __init__(self):

        print("\n==============================")
        print("Initializing Mental Health Chatbot")
        print("==============================")

        # --------------------------------------------------
        # Embeddings
        # --------------------------------------------------

        embeddings = get_embedding_model(
            EMBEDDING_MODEL
        )

        # --------------------------------------------------
        # Vector DB
        # --------------------------------------------------

        vector_store_manager = VectorStoreManager(
            persist_directory=CHROMA_DIRECTORY,
            embedding_model=embeddings,
        )

        vector_db = vector_store_manager.load_vector_store()

        # --------------------------------------------------
        # Hybrid Retrieval Pipeline
        # --------------------------------------------------

        self.retrieval_pipeline = RetrievalPipeline(
            vector_db=vector_db
        )

        # --------------------------------------------------
        # LLM
        # --------------------------------------------------

        self.llm = load_llm(
            GROQ_API_KEY,
            LLM_MODEL,
        )

        # --------------------------------------------------
        # Persistent Memory
        # --------------------------------------------------

        self.user_memory = UserMemory(
            USER_MEMORY_DB
        )

        self.memory_manager = MemoryManager(
            self.user_memory
        )

        self.profile_extractor = ProfileExtractor()

        self.profile_updater = ProfileUpdater(
            self.user_memory
        )

        # --------------------------------------------------
        # Session Memory
        # --------------------------------------------------

        self.sessions = {}

        print("\nChatbot Ready!")

    # ==========================================================
    # Conversation Memory per User
    # ==========================================================

    def get_memory(self, user_id):

        if user_id not in self.sessions:

            self.sessions[user_id] = ConversationMemory(
                max_messages=10
            )

        return self.sessions[user_id]

    # ==========================================================
    # Main Chat Function
    # ==========================================================

    def chat(
        self,
        user_id,
        question,
    ):

        memory = self.get_memory(user_id)

        # --------------------------------------------------
        # Profile Extraction
        # --------------------------------------------------

        profile = self.profile_extractor.extract(
            question
        )

        self.profile_updater.update(
            user_id,
            profile,
        )

        # --------------------------------------------------
        # Safety Check
        # --------------------------------------------------

        safety = check_safety(question)

        if safety != "safe":

            return {

                "response": SAFETY_RESPONSES[safety],

                "sources": [],

                "intent": safety,

                "profile": self.memory_manager.get_summary(user_id)

            }

        # --------------------------------------------------
        # Save User Message
        # --------------------------------------------------

        memory.add_user_message(question)

        # --------------------------------------------------
        # Intent
        # --------------------------------------------------

        intent = classify_intent(question)

        # --------------------------------------------------
        # Prompt
        # --------------------------------------------------

        prompt = get_chat_prompt(
            RESPONSE_MODES[intent]
        )

        # --------------------------------------------------
        # User Profile Context
        # --------------------------------------------------

        user_profile = self.memory_manager.get_profile(
            user_id
        )

        previous_summary = self.memory_manager.get_summary(
            user_id
        )

        full_profile = """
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

        # --------------------------------------------------
        # Build Chain
        # --------------------------------------------------

        rag_chain = RAGChain(

            llm=self.llm,

            retrieval_pipeline=self.retrieval_pipeline,

            prompt=prompt,

            memory=memory,

            profile=full_profile

        )

        chain = rag_chain.build()

        # --------------------------------------------------
        # Retrieve Sources
        # --------------------------------------------------

        documents = self.retrieval_pipeline.retrieve(
            question
        )

        # --------------------------------------------------
        # Generate Response
        # --------------------------------------------------

        response = chain.invoke(
            {
                "question": question
            }
        )

        # --------------------------------------------------
        # Save Memory
        # --------------------------------------------------

        memory.add_ai_message(response)

        self.memory_manager.save_interaction(

            user_id=user_id,

            intent=intent,

            question=question,

            answer=response

        )

        # --------------------------------------------------
        # Format Sources
        # --------------------------------------------------

        sources = SourceFormatter.format(
            documents
        )

        return {

            "response": response,

            "sources": sources,

            "intent": intent,

            "profile": previous_summary

        }