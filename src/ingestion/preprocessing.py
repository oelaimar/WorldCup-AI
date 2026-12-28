import re
from langchain_core.documents import Document

def clean_text(text: str) -> str:
    # remove the page number at the start
    text = re.sub(r"^\d+\n", "", text)
    # remove spaces just before a line break
    text = re.sub(r" +\n", "\n", text)
    # collapse repeated spaces
    text = re.sub(r" +", " ", text)

    text = re.sub(r"\n(?!\d+\.\d+|ARTICLE|[a-z]\)|•)", " ", text)

    return text

def clean_documents(docs: list[Document]) -> list[Document]:
    cleaned = []
    for doc in docs:
        doc.page_content = clean_text(doc.page_content)
        if not re.match(r"[IVX]+ ?\.", doc.page_content):
            cleaned.append(doc)
    return cleaned