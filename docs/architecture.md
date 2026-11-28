# Architecture

```mermaid
flowchart LR
 A[Client] --> B[FastAPI validation]
 B --> C[Summary service]
 C --> D[OpenAI structured output]
 D --> E[Pydantic schema]
 E --> A
```

The service has no repository write access and never merges changes. Diff text is untrusted. Prompt instructions are not a complete defense against injection; human review is required. The API is a local demo without authentication or rate limiting. Do not expose publicly without adding both. Example response is illustrative, not a recorded model result.
