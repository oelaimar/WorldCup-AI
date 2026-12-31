import gradio as gr

from src.config.settings import Settings
from src.ingestion.indexing import index_documents
from src.pipelines.rag_chain import build_chain

settings = Settings()
index_documents(settings)
chain = build_chain(settings)


def answer_question(message: str, history: list) -> str:
    question = message.strip()
    if not question:
        return "Please type a question."
    
    result = chain.invoke(question)
    text = result["answer"]
    if result["sources"]:
        text += "\n\nPassages consulted:\n"
        for source in result["sources"]:
            text += f"\n- {source}"    

    return text


demo = gr.ChatInterface(fn=answer_question, title="WorldCup AI")

if __name__ == "__main__":
    demo.launch()