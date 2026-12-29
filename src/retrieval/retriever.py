from langchain_core.vectorstores import VectorStoreRetriever
from src.config.settings import Settings
from src.retrieval.vector_store import get_vector_store

def get_retriever(setting: Settings) -> VectorStoreRetriever:
    store = get_vector_store(setting)
    return store.as_retriever(search_kwargs={"k": setting.top_k })