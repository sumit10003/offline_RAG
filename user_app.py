import os

# Set offline flags BEFORE importing any HF/sentence-transformers modules
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HUGGING_FACE_HUB_OFFLINE"] = "1"

import streamlit as st
from src.chatbot import RAGChatbot
from src import config

# Page config
st.set_page_config(
    page_title="WELCOME - Equipment Documentation Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 1rem;
    }
    .message {
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        color: #111111; /* default readable text color */
    }
    .user-message {
        background-color: #e3f2fd; /* light blue */
        border-left: 4px solid #1976d2;
        color: #0b2545; /* darker blue text for contrast */
    }
    .assistant-message {
        background-color: #f5f5f5; /* light gray */
        border-left: 4px solid #666;
        color: #111111;
    }
    .source {
        background-color: #008fcc; /* deep blue for sources */
        border-left: 4px solid #ff9800;
        color: #111111; /* black text on dark blue */
        padding: 0.75rem;
        margin: 0.5rem 0;
        border-radius: 4px;
    }
    .followup {
        background-color: #e8f5e9; /* light green */
        border-left: 4px solid #4caf50;
        color: #0b3d19; /* dark green text */
        padding: 0.5rem;
        margin: 0.25rem 0;
        border-radius: 4px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 Technical Document AI Assistant")
st.markdown("Ask me anything based on the loaded equipment manuals !")
st.markdown("---")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chatbot" not in st.session_state:
    st.session_state.chatbot = RAGChatbot(persist_dir="vector_store")

# Initialize chatbot
chatbot = st.session_state.chatbot

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        with st.container():
            st.markdown(f'<div class="message user-message"><strong>You:</strong> {message["content"]}</div>', 
                       unsafe_allow_html=True)
    else:
        with st.container():
            st.markdown(f'<div class="message assistant-message"><strong>Assistant:</strong></div>', 
                       unsafe_allow_html=True)
            st.markdown(message["content"])
            
            if "sources" in message and message["sources"]:
                with st.expander("📚 Sources"):
                    for i, source in enumerate(message["sources"], 1):
                        st.markdown(f'<div class="source"><strong>Source {i}:</strong> {source["text"]}</div>', 
                                   unsafe_allow_html=True)
            
            if "follow_up" in message and message["follow_up"]:
                st.markdown("**Suggested Follow-up Questions:**")
                for q in message["follow_up"]:
                    st.markdown(f'<div class="followup">❓ {q}</div>', unsafe_allow_html=True)

# Input section
st.markdown("---")
col1, col2 = st.columns([5, 1])

with col1:
    user_input = st.text_input(
        "Your question:",
        placeholder="Type your question here...",
        key="user_input",
        max_chars=config.QUERY_CHAR_LIMIT
    )
    # Display character counter with prominent styling
    char_count = len(user_input) if user_input else 0
    st.markdown(
        f'<div style="text-align: right; color: white; font-size: 14px; font-weight: 500; margin-top: -10px; margin-bottom: 10px;">'
        f'📝 {char_count}/{config.QUERY_CHAR_LIMIT} characters'
        f'</div>',
        unsafe_allow_html=True
    )

with col2:
    send_button = st.button("Send", key="send_button")

# Handle user input
if send_button and user_input:
    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    
    # Get response from chatbot
    with st.spinner("Thinking..."):
        response = chatbot.get_response(user_input, top_k=3)
    
    # Add assistant message to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": response["answer"],
        "sources": response.get("sources", []),
        "follow_up": response.get("follow_up_questions", [])
    })
    
    st.rerun()

# Sidebar info
with st.sidebar:
    st.markdown("### 💡 About")
    st.markdown("""
    This is a **Retrieval-Augmented Generation (RAG)** chatbot that answers 
    questions based on documents uploaded through the admin panel.
    
    **Features:**
    - 📚 Retrieves relevant documents
    - 🤖 AI-powered responses
    - 💬 Follow-up suggestions
    - 📖 Source citations
    
    **How to use:**
    1. Ask a question
    2. Get AI-powered answer with sources
    3. Follow suggested questions
    """)
    
    st.markdown("---")
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    if st.button("🔄 Reset"):
        st.session_state.clear()
        st.rerun()

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; padding: 1rem;'>
    <small>RAG Chatbot v1.0 | Powered by Ollama & FAISS</small>
</div>
""", unsafe_allow_html=True)
