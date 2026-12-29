from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    chroma_dir: str = "storage/chroma_db"
    collection_name: str = "fwc26_regulations"
    embedding_model: str = "BAAI/bge-small-en-v1.5"

    top_k: int = 5

    groq_api_key: SecretStr
    llm_model: str = "openai/gpt-oss-20b"
    llm_temperature: float = 0.0

    distance_threshold: float = 0.4
    
