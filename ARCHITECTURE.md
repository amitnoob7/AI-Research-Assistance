
# AI Research Assistant Architecture

```mermaid
flowchart TD
    A[User enters research topic] --> B[Python CLI]
    B --> C[arXiv API]
    C --> D[Paper Collector]
    D --> E[Extract paper information]
    E --> F[Gemini API]
    F --> G[Research Analysis]
    G --> H[Structured JSON Report]
    H --> I[Save report in data folder]
```
