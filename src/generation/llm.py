from langchain_groq import ChatGroq
from src.config.settings import Settings

def get_llm(settings: Settings) -> ChatGroq:
    return ChatGroq(model=settings.llm_model, temperature=settings.llm_temperature, api_key=settings.groq_api_key)