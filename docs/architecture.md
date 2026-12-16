# Data flow

```mermaid
flowchart TD
 A[Text or Markdown] --> B[Input checks]
 B --> C[Keyword baseline]
 B --> D[Optional OpenAI request]
 D --> E[Pydantic schema and source checks]
 E --> F[Human review]
 C --> F
 F --> G[Markdown download]
```

One finding per unresolved area with a verbatim excerpt, reason and question. Source lines use the first matching excerpt in the trimmed input.

A refusal, invalid schema or mismatched source blocks the model output. Baseline review remains available. The static demo uses bundled examples and browser memory. No backend or account is required.
