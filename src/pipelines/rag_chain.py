from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable, RunnablePassthrough

from src.config.settings import Settings
from src.generation.llm import get_llm
from src.generation.prompts import prompt
from src.retrieval.retriever import get_retriever

def format_doc(docs: list[Document]) -> str:
    return "\n\n".join(doc.page_content for doc in docs)

def build_chain(settings: Settings) -> Runnable:
    retriever = get_retriever(settings)
    llm = get_llm(settings)

    return (
        {"context" : retriever | format_doc, "question" : RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    ) 