import re
from langchain_core.documents import Document

def clean_text(text: str) -> str:
    # remove the page number at the start
    text = re.sub(r"^\d+\n", "", text)
    # remove the running header: section name, Roman number, page number
    text = re.sub(r"\A(?:[^\n]*[a-z][^\n]*\n){1,2}[IVX]+ ?\. *\n\d+ *\n", "", text)
    # remove spaces just before a line break
    text = re.sub(r" +\n", "\n", text)
    # collapse repeated spaces
    text = re.sub(r" +", " ", text)
    # add a blank line after each article title
    text = re.sub(r"(?m)^(ARTICLE \d+:[^a-z\n]*(?:\n[^a-z\n]+)*)\n", r"\1\n\n", text)
    # join broken lines, but never across a blank line
    text = re.sub(r"(?<!\n)\n(?!\n|\d+\.\d+|ARTICLE|[a-z]\)|•)", " ", text)
    return text

def clean_documents(docs: list[Document]) -> list[Document]:
    cleaned = []
    for doc in docs:
        doc.page_content = clean_text(doc.page_content)
        if not re.match(r"[IVX]+ ?\.", doc.page_content):
            cleaned.append(doc)
    return cleaned

def split_by_article(docs: list[Document]) -> list[Document]:
    result = []
    number, title = None, None

    for doc in docs:
        parts = re.split(r"(?m)^(?=ARTICLE \d+:)", doc.page_content)
        for part in parts:
            if not part.strip():        # ignore empty pieces
                continue
            # 1. use re.match to see if part starts with an article heading
            match = re.match(r"ARTICLE (\d+): (.+)", part)
            if match:
            # 2. if it does, update number and title
                number = match.group(1)
                title = match.group(2).strip()

            # 3. append a new Document with this text and metadata
            result.append(
                Document(
                    page_content=part.strip(),
                    metadata={**doc.metadata, "article_number" : number, "article_title" : title}
                )
            )
    return result