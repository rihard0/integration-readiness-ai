# Product decisions

A missing requirement has no direct quotation. Show nearby text as context, then ask a question. The integration owner must confirm the answer.

The public demo uses fixed examples so a reviewer can reproduce the same decision at zero inference cost. The Streamlit app separates live results from those examples.

Before production, review data handling, define retention and access controls, test adversarial inputs and measure errors across segments. Pilot with architects only if recall beats the checklist without reducing precision. Track accepted questions, review time and rework on independent specifications.
