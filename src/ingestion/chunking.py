from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from transformers import AutoTokenizer

def chunk_documents(docs: list[Document]) -> list[Document]:
    tokenizer = AutoTokenizer.from_pretrained("BAAI/bge-small-en-v1.5")
    splitter = RecursiveCharacterTextSplitter.from_huggingface_tokenizer(
        tokenizer,
        chunk_size=400,
        chunk_overlap=50,
    )
    return splitter.split_documents(docs)