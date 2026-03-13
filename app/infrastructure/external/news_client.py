import os
import requests
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class NewsClient:
    def __init__(self):
        self.api_key = os.getenv("NEWS_API_KEY")
        self.base_url = "https://newsapi.org/v2/everything"
        print("[NOTIFICATION]: NewsAPI Client Initialized.")

    def fetch_supply_chain_alerts(self, query: str = "supply chain disruption OR port strike OR semiconductor shortage") -> List[Dict]:
        """Fetches latest news articles based on disruption keywords."""
        params = {
            "q": query,
            "sortBy": "publishedAt",
            "language": "en",
            "pageSize": 5,  # We only need the top 5 most recent
            "apiKey": self.api_key
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            articles = data.get("articles", [])
            print(f"[SUCCESS]: Found {len(articles)} potential disruption signals.")
            return articles
        except Exception as e:
            print(f"[ERROR]: Failed to fetch news: {e}")
            return []

# Global instance
news_client = NewsClient()