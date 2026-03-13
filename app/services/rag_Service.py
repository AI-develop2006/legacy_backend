from app.infrastructure.rag.chroma_client import chroma_manager
from app.core.llm_client import llm_manager

class RAGService:
    """
    This service orchestrates the Retrieval-Augmented Generation.
    It fetches contract text and asks Gemini to extract specific numbers.
    """
    
    def get_penalty_from_contract(self, query: str = "What is the late delivery penalty credit per unit?"):
        print(f"[NOTIFICATION]: Searching contracts for: '{query}'")
        
        # 1. Search ChromaDB for the most relevant text
        search_results = chroma_manager.query_contracts(query, n_results=1)
        
        if not search_results['documents'] or not search_results['documents'][0]:
            print("[WARNING]: No relevant contract clauses found.")
            return 0.0
        
        context_text = search_results['documents'][0][0]
        print("[SUCCESS]: Relevant clause found in ChromaDB.")

        # 2. Send the text to Gemini to extract the number
        penalty_amount = llm_manager.extract_penalty(context_text)
        
        print(f"[AI DECISION]: Gemini extracted a penalty of ${penalty_amount}")
        return penalty_amount

# Global instance
rag_service = RAGService()