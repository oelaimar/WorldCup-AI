from ragas.metrics import (
    AnswerCorrectness, Faithfulness, LLMContextPrecisionWithReference,
    LLMContextRecall, ResponseRelevancy,
)

def get_metrics() -> list:
    return [
        LLMContextPrecisionWithReference(),
        LLMContextRecall(),
        Faithfulness(),
        ResponseRelevancy(strictness=1),
        AnswerCorrectness(),
    ]