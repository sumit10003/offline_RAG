import os
from dotenv import load_dotenv
from src.vectorstore import FaissVectorStore
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from src import config

load_dotenv()

class RAGChatbot:
    """RAG-based chatbot for user interactions"""
    
    def __init__(self, persist_dir: str = "vector_store", embedding_model: str = "all-mpnet-base-v2", llm_model: str = "llama3.1:8b"):
        self.vectorstore = FaissVectorStore(persist_dir, embedding_model)
        
        # Load vectorstore if it exists
        faiss_path = os.path.join(persist_dir, "faiss.index")
        meta_path = os.path.join(persist_dir, "metadata.pkl")
        
        if os.path.exists(faiss_path) and os.path.exists(meta_path):
            self.vectorstore.load()
            print(f"[INFO] Loaded existing vector store from {persist_dir}")
        else:
            print(f"[WARN] Vector store not found at {persist_dir}. Run admin panel to create one.")
            self.vectorstore = None
        
        self.llm = ChatOllama(model=llm_model)
        print(f"[INFO] ChatOllama LLM initialized: {llm_model}")
    
    def get_response(self, query: str, top_k: int = 3) -> dict:
        """
        Get a response to a user query using RAG.
        Returns dict with: answer, sources, follow_up_questions
        """
        # Validate query length
        if len(query) > config.QUERY_CHAR_LIMIT:
            return {
                "answer": f"Query exceeds maximum character limit of {config.QUERY_CHAR_LIMIT} characters. Current length: {len(query)} characters.",
                "sources": [],
                "follow_up_questions": []
            }
        
        if self.vectorstore is None:
            return {
                "answer": "Vector store not initialized. Please contact admin to load documents.",
                "sources": [],
                "follow_up_questions": []
            }
        
        # Retrieve relevant documents
        results = self.vectorstore.query(query, top_k=top_k)
        texts = [r["metadata"].get("text", "") for r in results if r["metadata"]]
        
        if not texts:
            return {
                "answer": "No relevant information found in the knowledge base.",
                "sources": [],
                "follow_up_questions": []
            }
        
        context = "\n\n".join(texts)
        
        # Generate answer using RAG
        prompt = f"""Based on the following context, answer the question accurately and comprehensively.

Context:
{context}

Question: {query}

Provide a detailed answer based on the context."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        answer = response.content if hasattr(response, 'content') else str(response)
        
        # Generate follow-up questions
        followup_prompt = f"""Based on the previous answer to "{query}", suggest 3 relevant follow-up questions that a user might ask. 
Format your response as a numbered list (1. 2. 3.) with just the questions, no explanations."""
        
        followup_response = self.llm.invoke([HumanMessage(content=followup_prompt)])
        followup_text = followup_response.content if hasattr(followup_response, 'content') else str(followup_response)
        
        # Parse follow-up questions
        follow_up_questions = []
        for line in followup_text.split('\n'):
            line = line.strip()
            if line and any(line.startswith(f"{i}.") for i in range(1, 10)):
                question = line.split('.', 1)[1].strip() if '.' in line else line
                if question:
                    follow_up_questions.append(question)
        
        return {
            "answer": answer,
            "sources": [{"text": t[:200] + "..." if len(t) > 200 else t} for t in texts],
            "follow_up_questions": follow_up_questions[:3]
        }
