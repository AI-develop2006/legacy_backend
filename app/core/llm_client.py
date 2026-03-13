import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

class LLMManager:
    def __init__(self):
        # This uses the API Key from your .env file
        self.model = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=os.getenv("GEMINI_API_KEY")
        )
        print("[NOTIFICATION]: Gemini LLM Client Initialized.")

    def extract_penalty(self, contract_text: str) -> float:
        """Asks Gemini to find the exact penalty number from the text."""
        prompt = f"""
        You are a Supply Chain Legal Expert. Read the following contract snippet:
        ---
        {contract_text}
        ---
        Question: What is the specific penalty credit amount per unit mentioned for shipping disruptions? 
        Return ONLY the numerical value (e.g., 10.0 or 30.0). Do not write any text.
        """
        response = self.model.invoke(prompt)
        try:
            return float(response.content.strip().replace('$', ''))
        except:
            print("[ERROR]: Gemini could not find a clear number. Defaulting to 0.0")
            return 0.0

llm_manager = LLMManager()