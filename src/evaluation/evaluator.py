import json
from pathlib import Path

from ragas import EvaluationDataset, RunConfig, evaluate
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.llms import LangchainLLMWrapper
from ragas.metrics import (
    AnswerCorrectness, Faithfulness, LLMContextPrecisionWithReference,
    LLMContextRecall, ResponseRelevancy,
)

from src.config.settings import Settings
from src.evaluation.dataset import load_dataset
from src.pipelines.rag_chain import build_chain
from src.generation.llm import get_llm, get_judge
from src.embeddings.embedding_model import get_embeddings

def collect_results(settings: Settings) -> list[dict]:
    chain = build_chain(settings)
    rows = []
    for item in load_dataset():
        if not item["answerable"]:
            continue
        result = chain.invoke(item["question"])
        rows.append({
            "user_input": item["question"],
            "response": result["answer"],
            "retrieved_contexts": result["contexts"],
            "reference": item["expected_answer"],
        })
    return rows

def run_evaluation(settings: Settings) -> None:
    cache = Path("results/collected.json")
    cache.parent.mkdir(exist_ok=True)
    if cache.exists():
        rows = json.loads(cache.read_text(encoding="utf-8"))
    else:
        rows = collect_results(settings)
        cache.write_text(json.dumps(rows), encoding="utf-8")
    dataset = EvaluationDataset.from_list(rows)

    result = evaluate(
        dataset=dataset,
        metrics=[
            LLMContextPrecisionWithReference(),
            LLMContextRecall(),
            Faithfulness(),
            ResponseRelevancy(strictness=1),
            AnswerCorrectness(),
        ],
        llm=LangchainLLMWrapper(get_judge(settings)),
        embeddings=LangchainEmbeddingsWrapper(get_embeddings(settings)),
        run_config=RunConfig(max_workers=1, timeout=300)
    )

    result.to_pandas().to_csv("results/rag_evaluation.csv", index=False)
    print(result)

if __name__ == "__main__":
    run_evaluation(Settings())