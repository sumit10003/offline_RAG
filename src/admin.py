import os
from pathlib import Path
from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore

class AdminManager:
    """Admin interface for managing documents and vector store"""
    
    def __init__(self, data_dir: str = "admin_data", vector_store_dir: str = "vector_store"):
        self.data_dir = data_dir
        self.vector_store_dir = vector_store_dir
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.vector_store_dir, exist_ok=True)
    
    def get_supported_formats(self) -> list:
        """Return list of supported file formats"""
        return ["PDF", "TXT", "CSV", "XLSX", "DOCX", "JSON"]
    
    def get_uploaded_files(self) -> list:
        """Get list of files currently in admin_data folder"""
        data_path = Path(self.data_dir)
        if not data_path.exists():
            return []
        
        files = []
        for ext in ['*.pdf', '*.txt', '*.csv', '*.xlsx', '*.docx', '*.json']:
            files.extend([{"name": f.name, "type": ext.replace('*', ''), "size": f.stat().st_size} 
                         for f in data_path.glob(ext)])
        
        return files
    
    def build_vector_store(self) -> dict:
        """
        Load documents from admin_data and build vector store.
        Returns status dict with success/error info
        """
        try:
            # Load documents
            docs = load_all_documents(self.data_dir)
            
            if not docs:
                return {
                    "success": False,
                    "message": "No documents found in admin_data folder",
                    "doc_count": 0
                }
            
            # Build vector store
            store = FaissVectorStore(self.vector_store_dir)
            store.build_from_documents(docs)
            
            return {
                "success": True,
                "message": f"Vector store built successfully with {len(docs)} documents",
                "doc_count": len(docs)
            }
        
        except Exception as e:
            return {
                "success": False,
                "message": f"Error building vector store: {str(e)}",
                "doc_count": 0
            }
    
    def check_vector_store_status(self) -> dict:
        """Check if vector store exists and is valid"""
        faiss_path = os.path.join(self.vector_store_dir, "faiss.index")
        meta_path = os.path.join(self.vector_store_dir, "metadata.pkl")
        
        if os.path.exists(faiss_path) and os.path.exists(meta_path):
            return {
                "exists": True,
                "faiss_path": faiss_path,
                "meta_path": meta_path
            }
        else:
            return {
                "exists": False,
                "message": "Vector store not yet created"
            }
