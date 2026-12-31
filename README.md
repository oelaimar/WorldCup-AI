# WorldCup AI

A RAG assistant that answers questions in English about the FIFA World Cup 26 regulations. It cites the article and page, and refuses to answer when the regulations don't contain the information.

## Installation

Requirements: Python 3.12+, [uv](https://docs.astral.sh/uv/), a Groq API key and a Gemini API key.

```powershell
git clone <your-repository-url>
cd WorldCup-AI
uv sync
```

Place the regulations PDF at `data/raw/FWC26_regulations_EN.pdf` (not included in the repository).

## Configuration

Copy `.env.example` to `.env` and fill in the values:

| Variable | Purpose |
|---|---|
| `GEMINI_API_KEY` | Key for both answering and evaluation |
| `LLM_MODEL` | Answering model, `gemini-3.5-flash-lite` |
| `LLM_TEMPERATURE` | Ignored by this model, which uses fixed sampling settings |
| `GEMINI_MODEL` | Judge model, `gemini-3.5-flash-lite` |

Retrieval settings (`top_k = 4`, `distance_threshold = 0.40`) are in `src/config/settings.py`.

## Usage

```powershell
uv run python -m src.ingestion.indexing    # build the vector database (once)
uv run python main.py                      # ask questions, type "exit" to quit
uv run python -m src.evaluation.evaluator  # run the RAGAS evaluation
```

The evaluator reuses the answers saved in `results/collected.json`. Delete that file after changing the prompt, the model or the retrieval settings.

## Architecture

```mermaid
flowchart TD
    subgraph Indexing["Indexing (run once)"]
        PDF[PDF] --> LOAD[Load] --> CLEAN[Clean] --> CHUNK[Chunk] --> EMBED1[Embed]
    end

    DB[(ChromaDB)]
    EMBED1 --> DB

    subgraph Answering["Answering (every question)"]
        Q[Question] --> EMBED2[Embed] --> SEARCH[Search]
    end

    DB --> SEARCH
    SEARCH --> CHECK{Relevant enough?}
    CHECK -->|no| REFUSE[Refusal message]
    CHECK -->|yes| LLM[LLM] --> ANSWER[Answer with sources]
    LLM -->|context not enough| REFUSE
```

## Embedding model

**Model:** `BAAI/bge-small-en-v1.5`

| Property | Value |
|---|---|
| Max input length | 512 tokens |
| Dimension | 384 |
| Tokenizer | BertTokenizer |
| Language | eng |

**Why this model:** It accepts up to 512 tokens, more than the other models compared, so a rule can stay with its conditions. It is also small enough to run on a normal PC, and it is made for English text retrieval.

**Models compared:** all-MiniLM-L6-v2 (256 tokens), all-mpnet-base-v2 (384 tokens).

## Evaluation metrics

### Retrieval
- **Context Precision:** checks that relevant chunks are ranked above irrelevant ones.
- **Context Recall:** checks that the retrieved chunks contain everything needed for the expected answer.

### Generation
- **Faithfulness:** checks that every claim in the answer is supported by the retrieved context.
- **Answer Relevancy:** checks that the answer actually addresses the question.
- **Answer Correctness:** compares the answer with the expected answer.

## Metric calculation

Each score is from 0 to 1, averaged over the questions.

- **Context Precision:** precision at the rank of each relevant chunk, averaged.
- **Context Recall:** claims of the expected answer supported by the context / all its claims.
- **Faithfulness:** claims of the answer supported by the context / all its claims.
- **Answer Relevancy:** similarity between the real question and a question generated from the answer.
- **Answer Correctness:** 75% F1 score on matching claims + 25% semantic similarity.

## Text splitting strategy

The text is first split by article, to keep each rule with its number and title. Long articles are then split by paragraph, line and word, in that order. The 50-token overlap keeps context across a cut. Continuation chunks repeat the article title.

## Results

Evaluated with RAGAS on 9 answerable questions (answering and judge model: gemini-3.5-flash-lite).

| Metric | Score |
|---|---|
| Context Precision | 0.97 |
| Context Recall | 1.00 |
| Faithfulness | 1.00 |
| Answer Relevancy | 0.84 |
| Answer Correctness | 0.71 |

The 2 unanswerable questions are evaluated separately: both must be refused.

## Error analysis

- Retrieval scores are high: the needed information reaches the model.
- Earlier answers omitted conditions (goalkeepers, concussion substitute). The prompt now asks for every condition and exception, which fixed this.
- The trade-off is longer answers. Answer Correctness penalizes extra statements, even when the regulations support them (substitutes: 0.34).
- Some answers that match the reference still score about 0.58, so scores must be checked by hand.

## Limitations

- Small test set (9 answerable questions).
- The same model answers and judges, which may bias the scores.
- English only.
- The PDF loader comes from `langchain-community`, which is being retired.
- Answers can vary between runs, and for ambiguous questions the model may cover only one interpretation.

## Chunking and retrieval choices

- **Chunking:** 400 tokens with 50 overlap, measured with the embedding model's tokenizer. This gave 99 chunks (maximum 408 tokens with titles), under the 512 limit.
- **Top-K:** 4, to give enough context without adding many unrelated passages.
- **Distance threshold:** 0.40. On the test questions, the expected article was at 0.17 to 0.31, and most off-topic questions were at 0.49 to 0.58. Some unanswerable questions still pass, so the prompt also tells the model to refuse.

### Web interface (Gradio)

```
uv run python app.py
```

Then open the local address shown in the terminal.