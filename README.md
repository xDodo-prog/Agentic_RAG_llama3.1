## Agentic RAG Workflow

This project uses LangGraph to build an Agentic RAG workflow with Llama 3.1, Ollama and ChromaDB.

```mermaid
flowchart TD
    START([START]) --> ROUTER[Route Question Node]

    ROUTER -->|Local documents| RETRIEVE[Retrieve Documents Node]
    ROUTER -->|External information| WEB[Web Search Node]

    RETRIEVE --> GRADE[Grade Documents Node]

    GRADE -->|Relevant documents| GENERATE[Generate Answer Node]
    GRADE -->|Not relevant| WEB

    WEB --> GENERATE

    GENERATE --> EVALUATE[Evaluate Answer Node]

    EVALUATE -->|Answer accepted| END([END])
    EVALUATE -->|Retry generation| GENERATE
    EVALUATE -->|Need more context| WEB
```