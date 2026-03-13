import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Healer AI"
    JWT_SECRET: str = os.getenv("JWT_SECRET_KEY")
    DATABASE_PATH: str = os.getenv("DATABASE_URL", "sqlite:///./legacy_erp.db").replace("sqlite:///", "")
    GEMINI_API_KEY: str = os.getenv("GOOGLE_API_KEY")
    NEWS_API_KEY: str = os.getenv("NEWS_API_KEY")

settings = Settings()