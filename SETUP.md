# SETUP GUIDE - RAG Chatbot UI System

## Prerequisites
- Python 3.9 or higher
- Ollama (https://ollama.ai)
- At least 4GB RAM (8GB+ recommended)

## Step 1: Install Ollama
1. Download from https://ollama.ai
2. Install and launch Ollama
3. In terminal, run: `ollama pull llama3.1:8b`

## Step 2: Setup Python Environment
```bash
# Navigate to project directory
cd d:\rag_eme\RAG-UI

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 3: Configure Environment (Optional)
Copy `.env.example` to `.env` and modify settings if needed:
```bash
cp .env.example .env
```

## Step 4: Run Admin Panel
```bash
streamlit run admin_app.py
```
Browser will open at: `http://localhost:8501`

### Admin Panel Steps:
1. Go to "Upload Documents"
2. Click "Browse files" and select PDF/TXT/CSV/XLSX/DOCX/JSON files
3. Go to "Build Vector Store"
4. Click "Build Vector Store Now"
5. Wait for completion ✅

## Step 5: Run User Chatbot (In New Terminal)
First ensure venv is activated in new terminal:
```bash
# Activate venv again
cd d:\rag_eme\RAG-UI
venv\Scripts\activate

# Run user app
streamlit run user_app.py
```
Browser will open at: `http://localhost:8502`

## Step 6: Start Chatting!
1. Type your question in the chatbot
2. Get AI-powered answer with document sources
3. Click follow-up questions or ask new ones

## Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'src'"
**Solution**: Make sure you're running from the RAG-UI directory:
```bash
cd d:\rag_eme\RAG-UI
```

### Problem: Ollama not responding
**Solution**: 
1. Check if Ollama is running
2. Open terminal and run: `ollama serve`
3. Verify at: `http://localhost:11434`

### Problem: Port already in use
**Solution**: Run on different ports:
```bash
# Admin on port 8503
streamlit run admin_app.py --server.port 8503

# User on port 8504  
streamlit run user_app.py --server.port 8504
```

### Problem: Out of memory during vector store build
**Solution**:
1. Close other applications
2. Reduce CHUNK_SIZE in .env to 500
3. Use smaller embedding model: `all-MiniLM-L6-v2`

## Folder Structure During Runtime

```
RAG-UI/
├── admin_data/           # Auto-created (uploaded documents here)
├── vector_store/         # Auto-created (FAISS index stored here)
├── src/                  # Source code
├── admin_app.py         # Run this for admin
├── user_app.py          # Run this for users
└── README.md
```

## Common File Sizes
- Small PDF (~1MB): Quick to process
- Large PDF (~50MB): May take 2-5 minutes
- Multiple documents: Processing time scales linearly

## Next Steps After Setup

1. **Upload Sample Documents**: Put some PDF/TXT files in admin_data
2. **Build Vector Store**: Admin Panel → Build Vector Store
3. **Test Queries**: Try different questions in User Chatbot
4. **Monitor Performance**: Check follow-up suggestions
5. **Customize Settings**: Edit .env for different models

## Support

For issues or questions about the original RAG implementation, 
check the `/RAG-Tutorials` folder for the agentic RAG notebook.

