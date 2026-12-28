from langchain_groq import ChatGroq
from src.config.settings import Settings

def get_llm(setting: Settings) -> ChatGroq:
    return ChatGroq(model=setting.llm_model, temperature=setting.llm_temperature, api_key=setting.groq_api_key)