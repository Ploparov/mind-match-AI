from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    pinecone_api_key: str
    pinecone_index_name: str
    google_api_key: str
    google_ai_model: str = "gemini-1.5-pro"
    
    # Matching Parameters
    pinecone_top_k: int = 5  # Number of matches to fetch per question
    llm_top_n: int = 3       # Number of final matches for AI to analyze


settings = Settings()
