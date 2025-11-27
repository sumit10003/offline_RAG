import os

# Set offline flags BEFORE importing any HF/sentence-transformers modules
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HUGGING_FACE_HUB_OFFLINE"] = "1"

import streamlit as st
from src.admin import AdminManager
from src.chatbot import RAGChatbot
from src import config

# Single entry app: choose Admin or User
st.set_page_config(
    page_title="ESP RAG App",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# basic styles
st.markdown(
    """
    <style>
    .stButton>button { width: 100%; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📚 WELCOME - Equipment Documentation Chatbot")

# Initialize admin manager
admin = AdminManager(data_dir="admin_data", vector_store_dir="vector_store")

# Single status area for progress updates (one place only)
status_placeholder = st.empty()

def update_status(message: str, level: str = "info"):
    """Show a single-line status update in the shared placeholder.

    level: one of 'info', 'success', 'error', 'warning', or 'plain'
    """
    if level == "info":
        status_placeholder.info(message)
    elif level == "success":
        status_placeholder.success(message)
    elif level == "error":
        status_placeholder.error(message)
    elif level == "warning":
        status_placeholder.warning(message)
    else:
        status_placeholder.write(message)


def safe_rerun():
    """Attempt to rerun the Streamlit script using whatever API is available.

    Tries `st.experimental_rerun()`, then `st.rerun()`, then falls back to
    toggling query params which forces a rerun in older/newer Streamlit versions.
    """
    try:
        # Preferred (older/newer versions)
        if hasattr(st, "experimental_rerun"):
            return st.experimental_rerun()
        if hasattr(st, "rerun"):
            return st.rerun()
    except Exception:
        pass

    try:
        import time
        st.experimental_set_query_params(_rerun=int(time.time()))
    except Exception:
        # As a last resort stop the script (no-op but prevents crash)
        try:
            st.stop()
        except Exception:
            pass

# session state for role and admin flow
if "role" not in st.session_state:
    st.session_state.role = None
if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False
if "admin_step" not in st.session_state:
    st.session_state.admin_step = 0

def show_user_ui():
    """Embedded user chat UI (same behavior as standalone)."""
    st.title("🤖 Technical Document AI Assistant")
    st.markdown("Ask me anything based on the loaded equipment manuals !")
    st.markdown("---")

    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "chatbot" not in st.session_state:
        st.session_state.chatbot = RAGChatbot(persist_dir="vector_store")

    chatbot = st.session_state.chatbot

    # Display chat history
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.container():
                st.markdown(f'<div class="message user-message"><strong>You:</strong> {message["content"]}</div>', unsafe_allow_html=True)
        else:
            with st.container():
                st.markdown(f'<div class="message assistant-message"><strong>Assistant:</strong></div>', unsafe_allow_html=True)
                st.markdown(message["content"])
                if "sources" in message and message["sources"]:
                    with st.expander("📚 Sources"):
                        for i, source in enumerate(message["sources"], 1):
                            st.markdown(f'<div class="source"><strong>Source {i}:</strong> {source["text"]}</div>', unsafe_allow_html=True)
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
        # Display character counter
        char_count = len(user_input) if user_input else 0
        st.markdown(
            f'<div style="text-align: right; color: white; font-size: 14px; font-weight: 500; margin-top: -10px; margin-bottom: 10px;">'
            f'📝 {char_count}/{config.QUERY_CHAR_LIMIT} characters'
            f'</div>',
            unsafe_allow_html=True
        )
    with col2:
        send_button = st.button("Send", key="send_button")

    if send_button and user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.spinner("Thinking..."):
            response = chatbot.get_response(user_input, top_k=3)
        st.session_state.messages.append({"role": "assistant", "content": response["answer"], "sources": response.get("sources", []), "follow_up": response.get("follow_up_questions", [])})
        safe_rerun()

    # Sidebar controls
    with st.sidebar:
        st.markdown("### 💡 About")
        st.markdown("""
        This is a **Retrieval-Augmented Generation (RAG)** chatbot that answers
        questions based on documents uploaded through the admin panel.
        """)
        st.markdown("---")
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            safe_rerun()
        if st.button("🔄 Reset"):
            st.session_state.clear()
            safe_rerun()

    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray; padding: 1rem;'>
        <small>RAG Chatbot v1.0 | Powered by Ollama & FAISS</small>
    </div>
    """, unsafe_allow_html=True)

# Role selection UI
if st.session_state.role is None:
    st.markdown("## Choose your role")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👨‍💼 Admin"):
            st.session_state.role = "admin"
            safe_rerun()
    with col2:
        if st.button("🤖 User"):
            st.session_state.role = "user"
            safe_rerun()

elif st.session_state.role == "user":
    show_user_ui()

elif st.session_state.role == "admin":
    st.header("🔐 Admin Login")
    if not st.session_state.admin_authenticated:
        uid = st.text_input("User ID", value="")
        pwd = st.text_input("Password", value="", type="password")
        if st.button("Login"):
            if uid == "sumit_admin" and pwd == "sumit@password":
                st.session_state.admin_authenticated = True
                st.success("Login successful")
                safe_rerun()
            else:
                st.error("Invalid credentials")
    else:
        st.subheader("Admin Commands")
        # Systematic command flow
        st.markdown("Follow the steps below to manage documents and the vector store.")

        # Step 1: Add documents
        st.markdown("### 1) Add Documents")
        if st.session_state.admin_step == 0:
            st.write("You want to add documents to the knowledge base.")
            if st.button("Add Documents"):
                st.session_state.admin_step = 1
                safe_rerun()

        if st.session_state.admin_step >= 1:
            st.subheader("Upload Files")
            st.markdown(f"**Supported Formats:** {', '.join(admin.get_supported_formats())}")
            uploaded_files = st.file_uploader("Choose files to upload", type=admin.get_supported_formats(), accept_multiple_files=True)
            if uploaded_files:
                for uploaded_file in uploaded_files:
                    # show progress in single status area
                    update_status(f"Saving {uploaded_file.name}...")
                    file_path = os.path.join(admin.data_dir, uploaded_file.name)
                    with open(file_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    update_status(f"{uploaded_file.name} uploaded successfully!", level="success")
            files = admin.get_uploaded_files()
            st.write(f"**Current files:** {len(files)}")
            for f in files:
                st.write(f"• {f['name']} ({f['size']//1024} KB)")

            if st.button("Done - Proceed to Build Vector Store"):
                st.session_state.admin_step = 2
                safe_rerun()

        # Step 2: Build vector store
        if st.session_state.admin_step >= 2:
            st.markdown("### 2) Create / Manage Vector Store")
            status = admin.check_vector_store_status()
            if status.get("exists"):
                st.success("✅ Vector store exists")
                if st.button("Rebuild Vector Store"):
                    update_status("Building vector store...")
                    with st.spinner("Building vector store..."):
                        result = admin.build_vector_store()
                    if result["success"]:
                        update_status(result["message"], level="success")
                    else:
                        update_status(result["message"], level="error")
                if st.button("Delete Vector Store"):
                    import shutil
                    update_status("Deleting vector store...")
                    if os.path.exists(admin.vector_store_dir):
                        shutil.rmtree(admin.vector_store_dir)
                    update_status("Deleted vector store", level="success")
                    st.session_state.admin_step = 1
                    safe_rerun()
            else:
                st.info("No vector store found yet.")
                if st.button("Build Vector Store Now"):
                    update_status("Processing documents and building vector store...")
                    with st.spinner("Processing documents and building vector store..."):
                        result = admin.build_vector_store()
                    if result["success"]:
                        update_status(result["message"], level="success")
                        st.balloons()
                    else:
                        update_status(result["message"], level="error")

        # Step 3: Status / logout
        st.markdown("---")
        if st.button("Show Status"):
            st.session_state.admin_step = 3
            safe_rerun()

        if st.session_state.admin_step == 3:
            st.subheader("System Status")
            files = admin.get_uploaded_files()
            st.metric("Total Files", len(files))
            ftypes = {}
            for f in files:
                ftypes[f['type']] = ftypes.get(f['type'], 0) + 1
            st.write("**File Types:**")
            for k, v in ftypes.items():
                st.write(f"• {k.upper()}: {v}")
            vs = admin.check_vector_store_status()
            st.write("**Vector Store:**", "Ready" if vs.get("exists") else "Not Ready")

        if st.button("Logout Admin"):
            st.session_state.admin_authenticated = False
            st.session_state.role = None
            st.session_state.admin_step = 0
            safe_rerun()

    st.markdown("---")
    st.markdown("<div style='text-align: center; color: gray; padding: 1rem;'><small>RAG Admin Panel v1.0</small></div>", unsafe_allow_html=True)
