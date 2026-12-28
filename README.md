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