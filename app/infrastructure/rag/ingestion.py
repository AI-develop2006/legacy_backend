import os
from pypdf import PdfReader
from backend_ai.app.infrastructure.rag.chroma_client import chroma_manager

class ContractIngestor:
    def __init__(self):
        self.db = chroma_manager

    def process_pdf(self, file_path: str):
        """Extracts text from PDF and saves it to ChromaDB."""
        if not os.path.exists(file_path):
            print(f"[ERROR]: File {file_path} not found.")
            return

        print(f"[NOTIFICATION]: Reading PDF: {file_path}...")
        reader = PdfReader(file_path)
        
        # We process page by page
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            
            # Create a unique ID for this chunk
            doc_id = f"{os.path.basename(file_path)}_page_{i}"
            
            # Metadata helps the AI know which contract it is reading
            metadata = {
                "source": os.path.basename(file_path),
                "page_number": i + 1,
                "type": "vendor_contract"
            }
            
            # Save to our ChromaDB Client
            self.db.add_contract_text(text=text, metadata=metadata, doc_id=doc_id)
        
        print(f"[SUCCESS]: Ingested {len(reader.pages)} pages from {file_path}")

# Global instance
ingestor = ContractIngestor()