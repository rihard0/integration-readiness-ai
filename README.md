# Integration Readiness AI

Technical PMs and architects need to spot missing decisions before an integration reaches engineering. “Sync regularly” sounds actionable until two teams choose different schedules.

[Try the interactive demo](https://rihard0.github.io/integration-readiness-ai/) · [Evaluation](evals/results.md) · [Portfolio](https://rihard0.github.io/Portfolio/)

![Integration Readiness AI example](assets/preview.png)

## Why try AI?

A checklist sees the word “approval” even in “approval pending.” A model could distinguish a commitment from an unresolved decision.

## Walkthrough

Compare the six checks with proposed gaps. Inspect excerpts, edit clarification questions and exclude findings before exporting Markdown. The browser uses prepared examples. The local Streamlit app accepts plain text and Markdown and offers a keyword baseline or a live OpenAI request.

## What the test found

The checklist found 2 of 4 missing decisions in four held-out specifications. It raised no extra flags. Live inference has yet to be benchmarked. [Inspect the method and misses](evals/results.md).

## Trade-offs and rollout

A missing requirement has no direct quotation. Show nearby text as context, then ask a question. The integration owner must confirm the answer.

Pilot with architects only if recall beats the checklist without reducing precision. Track accepted questions, review time and rework on independent specifications.

[Product brief](docs/product-brief.md) · [Architecture](docs/architecture.md) · [Decisions](docs/decisions.md)

## Run locally

Use Python 3.12 in a fresh virtual environment. From the repository root run

```sh
python -m pip install -r requirements.txt
python -m pytest -q
python evaluate.py
python -m streamlit run app.py
```

For optional paid inference, set OPENAI_API_KEY in the process environment. See [.env.example](.env.example) for the model and optional input/output dollar rates per million tokens. The app does not load files containing keys. Use fictional data only. Live requests transmit the input to OpenAI. Run `python evaluate.py --live` for the comparison and inspect the ignored local file `evals/live.json`.

Rebuild the standalone demo with `python build.py` using only the bundled, trusted synthetic examples. Open `index.html` directly.
