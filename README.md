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