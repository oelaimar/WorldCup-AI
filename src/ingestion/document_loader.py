from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

def load_document(path: str) -> list[Document]:

    docs = PyPDFLoader('data/raw/FWC26_regulations_EN.pdf').load()
    return docs[7:72]