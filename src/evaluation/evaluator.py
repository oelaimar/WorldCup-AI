from src.config.settings import Settings
from src.evaluation.dataset import load_dataset
from src.pipelines.rag_chain import build_chain

def collect_results(settings: Settings) -> list[dict]:
    chain = build_chain(settings)
    rows = []
    for item in load_dataset():
        result = chain.invoke(item["question"])
        rows.append({
            "user_input": item["question"],
            "response": result["answer"],
            "retrieved_contexts": result["contexts"],
            "reference": item["expected_answer"],
        })
    return rows

if __name__ == "__main__":
    for row in collect_results(Settings()):
        print(row["user_input"], "->", row["response"], "\n")