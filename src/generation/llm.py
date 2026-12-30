from langchain_groq import ChatGroq
from src.config.settings import Settings
from langchain_core.rate_limiters import InMemoryRateLimiter
from langchain_google_genai import ChatGoogleGenerativeAI

def get_llm(settings: Settings) -> ChatGroq:
    return ChatGroq(model=settings.llm_model, temperature=settings.llm_temperature, api_key=settings.groq_api_key)

def get_judge(settings: Settings) -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(
        model=settings.gemini_model,
        google_api_key=settings.gemini_api_key,
        rate_limiter=InMemoryRateLimiter(requests_per_second=0.2)
    )