from src.config.settings import Settings
from src.ingestion.chunking import chunk_documents
from src.ingestion.document_loader import load_document
from src.ingestion.preprocessing import clean_documents, split_by_article
from src.retrieval.vector_store import get_vector_store

def index_documents(settings: Settings) -> None:
    store = get_vector_store(settings)

    # already indexed? then stop
    count = len(store.get()["ids"])
    if count > 0:
        print(f"Already indexed: {count} chunks")
        return

    docs = load_document("data/raw/FWC26_regulations_EN.pdf")
    chunks = chunk_documents(split_by_article(clean_documents(docs)))
    store.add_documents(chunks)
    print(f"Indexed {len(chunks)} chunks")


if __name__ == "__main__":
    index_documents(Settings())