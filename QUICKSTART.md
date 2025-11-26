## 🚀 QUICK START - 5 Minutes

### Step 1: Install (2 min)
```bash
cd d:\rag_eme\RAG-UI
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Start Admin Panel (30 sec)
```bash
streamlit run admin_app.py
```
→ Browser opens automatically at `http://localhost:8501`

### Step 3: Upload Documents (1 min)
1. Click **"Upload Documents"** tab
2. Click **"Browse files"**
3. Select PDF/TXT/CSV files
4. Wait for upload ✅

### Step 4: Build Vector Store (1.5 min)
1. Go to **"Build Vector Store"** tab
2. Click **"🚀 Build Vector Store Now"**
3. Wait for "✅ Vector store built successfully" message
4. Check **"Status"** tab to verify

### Step 5: Start Chatbot (New Terminal)
```bash
cd d:\rag_eme\RAG-UI
venv\Scripts\activate
streamlit run user_app.py
```
→ Opens at `http://localhost:8502`

### Step 6: Start Chatting!
1. Type a question
2. Get answer from your documents
3. Click follow-up questions
4. View sources

---

## 📋 Checklist

- [ ] Installed Python 3.9+
- [ ] Ollama running (`ollama serve`)
- [ ] Ollama model pulled (`ollama pull llama3.1:8b`)
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Documents in admin_data/
- [ ] Vector store built
- [ ] Admin panel working
- [ ] User chatbot working
- [ ] Successfully asked a question ✅

---

## ⚡ Common Commands

```bash
# Activate environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run admin
streamlit run admin_app.py

# Run chatbot
streamlit run user_app.py

# Change admin port
streamlit run admin_app.py --server.port 8503

# Check Ollama
ollama list
```

---

## 🎯 Directory Map

```
RAG-UI/
├── admin_app.py          👉 Run this for admin
├── user_app.py           👉 Run this for chatbot
├── admin_data/           📁 Drop documents here
├── vector_store/         📁 FAISS index auto-created
├── src/                  📁 Core code
├── SETUP.md             📖 Full setup guide
└── README.md            📖 Full documentation
```

---

## 🆘 Instant Fixes

**Problem**: "ModuleNotFoundError"
```bash
# Make sure you're in right directory
cd d:\rag_eme\RAG-UI
```

**Problem**: "Ollama not found"
```bash
# In new terminal, start Ollama
ollama serve
```

**Problem**: Port in use
```bash
# Use different port
streamlit run admin_app.py --server.port 8503
```

**Problem**: Memory error
- Close other apps
- Use smaller model: `all-MiniLM-L6-v2`

---

## 📞 Support

- Full setup: See `SETUP.md`
- Full docs: See `README.md`
- Original code: `/RAG-Tutorials` folder
- Project overview: See `PROJECT_SUMMARY.md`

