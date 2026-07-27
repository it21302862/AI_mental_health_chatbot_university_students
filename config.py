import os

from dotenv import load_dotenv

load_dotenv()

################################################

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

################################################

LLM_MODEL = "llama-3.3-70b-versatile"

################################################

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

################################################

PDF_DIRECTORY = "./data"

CHROMA_DIRECTORY = "chroma_db"

USER_MEMORY_DB = "./memory_db/users.json"

################################################

CHUNK_SIZE = 800

CHUNK_OVERLAP = 150

################################################

TOP_K = 3