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
    result = []
    for chunk in splitter.split_documents(docs):
        text = chunk.page_content
        starts_with_title = text.startswith("ARTICLE")

        # a title alone is one single line
        if starts_with_title and "\n" not in text:
            continue   # skip this chunk

        if not starts_with_title:
            number = chunk.metadata["article_number"]
            title = chunk.metadata["article_title"]
            chunk.page_content = f"ARTICLE {number}: {title}\n" + text

        result.append(chunk)
    return result