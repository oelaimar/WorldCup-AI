from langchain_chroma import Chroma
from src.config.settings import Settings
from src.embeddings.embedding_model import get_embeddings

def get_vector_store(setting: Settings) -> Chroma:
    return Chroma(
        collection_name=setting.collection_name,
        embedding_function=get_embeddings(Settings()),
        persist_directory=setting.chroma_dir,
        collection_metadata={"hnsw:space" : "cosine"}
    )