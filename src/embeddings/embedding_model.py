from langchain_huggingface import HuggingFaceEmbeddings
from src.config.settings import Settings

QUERY_PROMPT = "Represent this sentence for searching relevant passages: "

def get_embeddings(settings: Settings) -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(
        model_name=settings.embedding_model,
        encode_kwargs={"normalize_embeddings" : True},
        query_encode_kwargs={"prompt" : QUERY_PROMPT, "normalize_embeddings" : True}
    )