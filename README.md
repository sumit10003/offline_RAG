# 🤖 RAG Chatbot UI System

A split-role Retrieval-Augmented Generation (RAG) system with separate Admin and User interfaces built with Streamlit, FAISS, and Ollama.

## 📋 Features

### Admin Panel (`admin_app.py`)
- **Upload Documents**: Support for PDF, TXT, CSV, XLSX, DOCX, JSON
- **Manage Vector Store**: Create, rebuild, or delete the FAISS vector store
- **System Status**: Monitor uploaded documents and vector store readiness
- **Document Management**: View all uploaded files with sizes

### User Chatbot (`user_app.py`)
- **Chat Interface**: Clean, ChatGPT-like conversational UI
- **RAG-Powered Responses**: AI-generated answers based on loaded documents
- **Source Citations**: See which documents informed the answer
- **Follow-up Suggestions**: Automatic follow-up question recommendations
- **Conversation History**: Maintain chat history throughout the session

## 🚀 Quick Start

### Installation

1. **Clone and Navigate**:
   ```bash
   cd d:\rag_eme\RAG-UI
   ```

2. **Create Virtual Environment** (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure Ollama is Running**:
   - Download from https://ollama.ai
   - Run: `ollama serve`
   - Pull model: `ollama pull llama3.1:8b`

### Running the Application

**Terminal 1 - Start Admin Panel**:
```bash
streamlit run admin_app.py
```
Opens at: `http://localhost:8501`

**Terminal 2 - Start User Chatbot** (in another terminal):
```bash
streamlit run user_app.py
```
Opens at: `http://localhost:8502`

## 📁 Project Structure

```
RAG-UI/
├── src/
│   ├── __init__.py
│   ├── admin.py                 # Admin management class
│   ├── chatbot.py              # RAG chatbot class
│   ├── data_loader.py          # Document loading utilities
│   ├── embedding.py            # Embedding pipeline
│   └── vectorstore.py          # FAISS vector store
├── admin_data/                 # Directory for admin to upload documents
├── vector_store/               # Directory for FAISS index and metadata
├── admin_app.py                # Admin Streamlit UI
├── user_app.py                 # User Chatbot Streamlit UI
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔄 Workflow

### Admin Workflow
1. Open Admin Panel (`http://localhost:8501`)
2. Go to "Upload Documents" tab
3. Upload PDF, TXT, CSV, XLSX, DOCX, or JSON files
4. Go to "Build Vector Store" tab
5. Click "Build Vector Store Now"
6. Wait for processing to complete

### User Workflow
1. Open User Chatbot (`http://localhost:8502`)
2. Type your question in the input field
3. Get AI-powered answer with sources
4. Click on suggested follow-up questions or ask new ones
5. View conversation history with citations

## 🔧 Configuration

### Modify Embedding Model
Edit in `src/chatbot.py` and `src/admin.py`:
```python
RAGChatbot(persist_dir="vector_store", embedding_model="all-mpnet-base-v2")
```

Available models from Sentence Transformers:
- `all-mpnet-base-v2` (default)
- `all-MiniLM-L6-v2` (faster, smaller)
- `paraphrase-MiniLM-L6-v2`

### Modify LLM Model
Edit in `src/chatbot.py`:
```python
RAGChatbot(llm_model="llama3.1:8b")
```

Available Ollama models:
- `llama3.1:8b` (default)
- `mistral`
- `neural-chat`

## 📊 Supported Document Formats

| Format | Extension | Status |
|--------|-----------|--------|
| PDF | `.pdf` | ✅ |
| Text | `.txt` | ✅ |
| CSV | `.csv` | ✅ |
| Excel | `.xlsx` | ✅ |
| Word | `.docx` | ✅ |
| JSON | `.json` | ✅ |

## 🐛 Troubleshooting

### Issue: "Vector store not initialized"
**Solution**: Run Admin Panel and build the vector store first.

### Issue: Ollama connection error
**Solution**: Make sure Ollama is running:
```bash
ollama serve
```

### Issue: Out of Memory
**Solution**: 
- Use a smaller embedding model: `all-MiniLM-L6-v2`
- Reduce `chunk_size` in embedding pipeline
- Use lighter LLM model

### Issue: Slow responses
**Solution**:
- Use GPU acceleration if available
- Reduce `top_k` parameter in search (default: 3)
- Use faster embedding model

## 📝 Notes

- Each user session maintains separate conversation history
- Vector store is shared across all users
- Admin and User apps run on separate Streamlit servers
- Documents are chunked with overlap for better context
- FAISS uses L2 distance for similarity search

## 🎯 Next Steps

To extend this system:
1. Add user authentication
2. Implement persistent session storage
3. Add document versioning/metadata tagging
4. Integrate with external LLMs (OpenAI, Anthropic)
5. Add analytics and usage tracking
6. Implement conversation export

## 📄 License

Use as needed for your RAG projects.

## 💡 Original RAG-Tutorials

This project is based on code from:
- `/RAG-Tutorials` folder with the working agentic RAG implementation
- All core vectorstore and embedding logic is preserved and working

