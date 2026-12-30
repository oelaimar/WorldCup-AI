from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

def load_document(path: str = 'data/raw/FWC26_regulations_EN.pdf') -> list[Document]:

    docs = PyPDFLoader(path).load()
    return docs[7:72]