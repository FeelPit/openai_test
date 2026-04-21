from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from app.services.embedding_service import langchain_embeddings

class VectorStore:
    def __init__(self):
        self.texts=[]
        self.metadatas=[]
        self.db=None
    
    def add(self, text: str, metadata: dict):
        self.texts.append(text)
        self.metadatas.append(metadata)

        self.db = FAISS.from_texts(
            self.texts,
            embedding=langchain_embeddings,
            metadatas=self.metadatas,
        )
    
    def search(self, query: str, k: int = 3):
        if not self.db:
            return []
        
        return self.db.similarity_search_with_score(query, k=k)

vector_store = VectorStore()