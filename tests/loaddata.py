from backend_ai.app.infrastructure.rag.ingestion import ingestor

# Tell the AI to learn this contract
ingestor.process_pdf("vendor_supply_agreement.pdf")

# Now let's test if it can remember
from backend_ai.app.infrastructure.rag.chroma_client import chroma_manager
search_result = chroma_manager.query_contracts("What is the penalty for delays?")
print("\n[AI MEMORY CHECK]:")
print(search_result['documents'][0][0])