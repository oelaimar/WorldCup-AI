from src.config.settings import Settings
from src.ingestion.indexing import index_documents
from src.pipelines.rag_chain import build_chain

def main() -> None:
    settings = Settings()
    index_documents(settings)
    chain = build_chain(settings)

    print("WorldCup AI - Ask a question, or type 'exit' if you want to quit.")

    while True:
        question = input("\nQuestion: ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue

        result = chain.invoke(question)
        print(f"\nAnswer: {result['answer']}")
        if result["sources"]:
            print("Passages consulted:")
            for source in result["sources"]:
                print(f"  - {source}")
if __name__ == "__main__":
    main()
