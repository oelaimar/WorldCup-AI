from langchain_core.vectorstores import VectorStoreRetriever
from src.config.settings import Settings
from src.retrieval.vector_store import get_vector_store

def get_retriever(settings: Settings) -> VectorStoreRetriever:
    store = get_vector_store(settings)
    return store.as_retriever(
        search_type="similarity_score_threshold",
        search_kwargs={
            "k": settings.top_k,
            "score_threshold": 1 - settings.distance_threshold,
        },
    )