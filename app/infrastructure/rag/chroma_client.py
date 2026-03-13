import chromadb
from chromadb.utils import embedding_functions
import os

class ChromaManager:
    def __init__(self):
        # This creates a folder named 'chroma_data' to store your PDF info permanently
        self.client = chromadb.PersistentClient(path="./chroma_data")
        
        # We use a standard embedding function (it turns text into numbers/vectors)
        self.embedding_fn = embedding_functions.DefaultEmbeddingFunction()
        
        # Create or get the 'contracts' collection
        self.collection = self.client.get_or_create_collection(
            name="vendor_contracts",
            embedding_function=self.embedding_fn
        )
        print("[NOTIFICATION]: ChromaDB Client Initialized and Connected.")

    def add_contract_text(self, text: str, metadata: dict, doc_id: str):
        """Adds a chunk of contract text to the database."""
        self.collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[doc_id]
        )
        print(f"[SUCCESS]: Contract ID {doc_id} added to Memory.")

    def query_contracts(self, query_text: str, n_results: int = 2):
        """Searches the contracts for answers."""
        return self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )

# Global instance
chroma_manager = ChromaManager()