import os
from dotenv import load_dotenv

load_dotenv()

# Paths
ADMIN_DATA_DIR = os.getenv("ADMIN_DATA_DIR", "admin_data")
VECTOR_STORE_DIR = os.getenv("VECTOR_STORE_DIR", "vector_store")

# Model Configuration
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-mpnet-base-v2")
LLM_MODEL = os.getenv("LLM_MODEL", "llama3.1:8b")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Embedding Settings
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))

# Search Settings
TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", "3"))

# Supported file formats
SUPPORTED_FORMATS = ["pdf", "txt", "csv", "xlsx", "docx", "json"]

# UI Settings
UI_PAGE_WIDTH = "wide"
UI_INITIAL_SIDEBAR_STATE = "expanded"

# Query Settings
QUERY_CHAR_LIMIT = int(os.getenv("QUERY_CHAR_LIMIT", "500"))

print(f"""
[CONFIG] RAG Chatbot Configuration Loaded:
  - Data Directory: {ADMIN_DATA_DIR}
  - Vector Store: {VECTOR_STORE_DIR}
  - Embedding Model: {EMBEDDING_MODEL}
  - LLM Model: {LLM_MODEL}
  - Chunk Size: {CHUNK_SIZE}
  - Top-K Results: {TOP_K_RESULTS}
  - Query Char Limit: {QUERY_CHAR_LIMIT}
""")
