import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent


class Settings(BaseSettings):
    pinecone_api_key: str
    pinecone_index_name: str
    google_api_key: str
    google_ai_model: str = "gemini-3-flash-preview"

    # Matching Parameters
    pinecone_top_k: int = 5  # Number of matches to fetch per question
    llm_top_n: int = 3  # Number of final matches for AI to analyze

    model_config = SettingsConfigDict(
        env_file=os.path.join(BASE_DIR, ".env"),
        env_file_encoding="utf-8",
        extra="ignore",  # Allow extra env vars without error
    )


settings = Settings()
