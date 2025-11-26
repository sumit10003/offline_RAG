# 🔧 Code Examples & Customization Guide

## Example 1: Customizing Embedding Model

### File: `src/chatbot.py`

**Default (Fast & Accurate):**
```python
def __init__(self, persist_dir: str = "vector_store", 
             embedding_model: str = "all-mpnet-base-v2",
             llm_model: str = "llama3.1:8b"):
```

**Change to faster model:**
```python
def __init__(self, persist_dir: str = "vector_store", 
             embedding_model: str = "all-MiniLM-L6-v2",  # 5x faster, smaller
             llm_model: str = "llama3.1:8b"):
```

**Available options:**
- `all-mpnet-base-v2` (default, best quality)
- `all-MiniLM-L6-v2` (fastest, 22M params)
- `paraphrase-MiniLM-L6-v2` (good for paraphrase)
- `sentence-transformers/all-roberta-large-v1` (best quality, slower)

---

## Example 2: Changing LLM Model

### File: `src/chatbot.py`

**Current:**
```python
self.llm = ChatOllama(model=llm_model)  # llama3.1:8b
```

**Change model:**
```python
# Mistral (faster)
self.llm = ChatOllama(model="mistral")

# Neural Chat (optimized for chat)
self.llm = ChatOllama(model="neural-chat")

# Llama 2 (7B)
self.llm = ChatOllama(model="llama2")
```

**Pull from Ollama:**
```bash
ollama pull mistral
ollama pull neural-chat
ollama pull llama2
```

---

## Example 3: Adjusting Chunking

### File: `src/embedding.py`

**Current (Good for most cases):**
```python
def __init__(self, model_name: str = "all-mpnet-base-v2", 
             chunk_size: int = 500,           # 500 tokens
             chunk_overlap: int = 100):       # 100 token overlap
```

**For longer documents:**
```python
# Larger chunks for better context
def __init__(self, model_name: str = "all-mpnet-base-v2", 
             chunk_size: int = 1000,         # Bigger chunks
             chunk_overlap: int = 200):      # More overlap
```

**For short documents:**
```python
# Smaller chunks for precise search
def __init__(self, model_name: str = "all-mpnet-base-v2", 
             chunk_size: int = 250,          # Smaller chunks
             chunk_overlap: int = 50):       # Less overlap
```

---

## Example 4: Adjusting Search Results

### File: `src/chatbot.py`

**In `get_response()` method:**

**Current (3 results):**
```python
results = self.vectorstore.query(query, top_k=3)
```

**For more context:**
```python
results = self.vectorstore.query(query, top_k=5)  # Get 5 results
```

**For faster responses:**
```python
results = self.vectorstore.query(query, top_k=1)  # Just 1 result
```

---

## Example 5: Modifying Admin Upload Folder

### File: `src/admin.py`

**Current:**
```python
def __init__(self, data_dir: str = "admin_data", 
             vector_store_dir: str = "vector_store"):
```

**Custom locations:**
```python
admin = AdminManager(
    data_dir="d:/documents/uploads",
    vector_store_dir="d:/models/vectors"
)
```

---

## Example 6: Custom Response Prompt

### File: `src/chatbot.py`

**Current prompt in `get_response()`:**
```python
prompt = f"""Based on the following context, answer the question accurately and comprehensively.

Context:
{context}

Question: {query}

Provide a detailed answer based on the context."""
```

**Custom prompt (more technical):**
```python
prompt = f"""You are a technical expert. Based on the context below, provide a detailed technical answer.

Context:
{context}

Question: {query}

Provide a comprehensive technical answer with specific details."""
```

**Custom prompt (summarized):**
```python
prompt = f"""Based on the context, provide a brief 2-3 sentence answer.

Context:
{context}

Question: {query}

Brief answer:"""
```

---

## Example 7: Changing Follow-up Question Generation

### File: `src/chatbot.py`

**Current:**
```python
followup_prompt = f"""Based on the previous answer to "{query}", 
suggest 3 relevant follow-up questions that a user might ask. 
Format your response as a numbered list (1. 2. 3.) 
with just the questions, no explanations."""
```

**For different number of questions:**
```python
followup_prompt = f"""Based on the previous answer to "{query}", 
suggest 5 relevant follow-up questions."""
```

**For specific type of follow-ups:**
```python
followup_prompt = f"""Based on the previous answer to "{query}", 
suggest 3 follow-up questions that go deeper into technical details. 
Format as numbered list."""
```

---

## Example 8: Using Different Ollama Base URL

### File: `.env`

**Local Ollama (default):**
```
OLLAMA_BASE_URL=http://localhost:11434
```

**Remote Ollama server:**
```
OLLAMA_BASE_URL=http://192.168.1.100:11434
```

**Custom port:**
```
OLLAMA_BASE_URL=http://localhost:8000
```

---

## Example 9: Adding Custom File Support

### File: `src/data_loader.py`

**Current supports:** PDF, TXT, CSV, XLSX, DOCX, JSON

**Add Markdown support:**
```python
# Add after JSON files section
# Markdown files
md_files = list(data_path.glob('**/*.md'))
print(f"[DEBUG] Found {len(md_files)} Markdown files")
for md_file in md_files:
    try:
        loader = TextLoader(str(md_file))  # Use TextLoader for .md
        loaded = loader.load()
        documents.extend(loaded)
    except Exception as e:
        print(f"[ERROR] Failed to load MD {md_file}: {e}")
```

---

## Example 10: Programmatic Admin Use

### Use in scripts (not just UI)

```python
from src.admin import AdminManager
from src.chatbot import RAGChatbot

# Admin: Build vector store programmatically
admin = AdminManager("admin_data", "vector_store")
result = admin.build_vector_store()
print(f"Status: {result['success']}, Documents: {result['doc_count']}")

# User: Get response programmatically
chatbot = RAGChatbot("vector_store")
response = chatbot.get_response("What is waste management?")

print("Answer:", response["answer"])
print("Sources:", response["sources"])
print("Follow-ups:", response["follow_up_questions"])
```

---

## Example 11: Docker Deployment

**Create `Dockerfile`:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501 8502

CMD ["sh", "-c", "streamlit run admin_app.py --server.port 8501 & streamlit run user_app.py --server.port 8502"]
```

**Build and run:**
```bash
docker build -t rag-ui .
docker run -p 8501:8501 -p 8502:8502 rag-ui
```

---

## Example 12: Adding Authentication

### File: `admin_app.py` (beginning)

```python
import streamlit as st

# Simple password protection
def check_admin_password():
    if "admin_authenticated" not in st.session_state:
        st.session_state.admin_authenticated = False
    
    if not st.session_state.admin_authenticated:
        st.title("🔐 Admin Authentication")
        password = st.text_input("Enter admin password:", type="password")
        if password == "your_secure_password":  # Change this!
            st.session_state.admin_authenticated = True
            st.rerun()
        elif password:
            st.error("Invalid password")
        return False
    return True

# Call at start of admin_app.py
if not check_admin_password():
    st.stop()

# Rest of admin code...
```

---

## Example 13: Custom Styling

### File: `admin_app.py` or `user_app.py`

```python
# Enhanced CSS styling
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        height: 50px;
        font-size: 16px;
        border-radius: 10px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
    }
    
    .stButton>button:hover {
        background: linear-gradient(90deg, #764ba2 0%, #667eea 100%);
    }
    
    .main {
        padding: 2rem;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .message {
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)
```

---

## Example 14: Logging & Monitoring

### File: `src/logger.py` (new file)

```python
import logging
from datetime import datetime

def setup_logger():
    log_filename = f"logs/rag_{datetime.now().strftime('%Y%m%d')}.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

logger = setup_logger()
```

**Use in code:**
```python
logger.info(f"Processing {len(docs)} documents")
logger.error("Failed to load document")
```

---

## Example 15: Performance Optimization

### For faster responses:

**Use smaller models:**
```python
# embedding.py
EmbeddingPipeline(
    model_name="all-MiniLM-L6-v2",  # Faster
    chunk_size=500,                  # Smaller chunks
    chunk_overlap=50                 # Less overlap
)

# chatbot.py
RAGChatbot(
    llm_model="neural-chat",         # Faster LLM
    top_k=1                          # Single result
)
```

**Use caching:**
```python
@st.cache_resource
def init_chatbot():
    return RAGChatbot()

chatbot = init_chatbot()  # Only loads once
```

---

## Summary of Customization Points

| Component | File | Parameter | Options |
|-----------|------|-----------|---------|
| Embedding | `embedding.py` | `model_name` | all-mpnet-base-v2, all-MiniLM-L6-v2, ... |
| LLM | `chatbot.py` | `llm_model` | llama3.1:8b, mistral, neural-chat, ... |
| Chunks | `embedding.py` | `chunk_size` | 250-1000 |
| Overlap | `embedding.py` | `chunk_overlap` | 50-200 |
| Results | `chatbot.py` | `top_k` | 1-10 |
| Prompts | `chatbot.py` | `prompt` | Custom text |
| Folders | `admin.py` | `data_dir` | Any path |
| Storage | `admin.py` | `vector_store_dir` | Any path |

---

**Happy customizing! 🎉**

