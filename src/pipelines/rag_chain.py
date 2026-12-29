from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable, RunnableLambda, RunnablePassthrough

from src.config.settings import Settings
from src.generation.llm import get_llm
from src.generation.prompts import REFUSAL_MESSAGE, prompt
from src.retrieval.retriever import get_retriever

def format_docs(docs: list[Document]) -> str:
    return "\n\n".join(doc.page_content for doc in docs)

def build_chain(settings: Settings) -> Runnable:
    retriever = get_retriever(settings)
    generate = prompt | get_llm(settings) | StrOutputParser()

    def respond(inputs: dict) -> dict:
        docs = inputs["docs"]

        # nothing relevant: refuse, and do NOT call the LLM
        if not docs:
            return {"answer": REFUSAL_MESSAGE, "sources": [], "contexts": []}

        answer = generate.invoke(
            {"context": format_docs(docs), "question": inputs["question"]}
        )

        if REFUSAL_MESSAGE in answer:
            return {"answer": REFUSAL_MESSAGE, "sources": [], "contexts": [doc.page_content for doc in docs]}
           
        return {
            "answer": answer,
            "sources": format_sources(docs),
            "contexts": [doc.page_content for doc in docs],
        }

    return {"docs": retriever, "question": RunnablePassthrough()} | RunnableLambda(respond)

def format_sources(docs: list[Document]) -> list[str]:
    sources = []
    for doc in docs:
        source = f"Article {doc.metadata['article_number']}, page {doc.metadata['page_label']}"
        if source not in sources:
            sources.append(source)
    return sources
