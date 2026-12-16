# Evaluation · Synthetic data

The checklist found 2 of 4 missing decisions in four held-out specifications. It raised no extra flags.

| Split | Hits | Extra flags | Misses | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Eight development cases | 9 | 0 | 12 | 100% | 42.9% |
| Four reserved cases | 2 | 0 | 2 | 100% | 50% |

Scoring counts each (specification, missing area) pair once. Case 8 mentions pending approval. Case 10 gives competing schedules. Both passed their keyword checks. Only two positive predictions support the held-out precision estimate.

One baseline run across all 12 took about 2.5 ms locally.

The baseline uses no paid tokens. Timing is one local observation, not a service-level prediction. [Reference labels](dataset.json) were authored alongside the synthetic fixtures with AI assistance. They lack independent human adjudication. Repeated patterns and a small sample limit generalization.

## Model comparison

No live model run was recorded. Model quality, unsupported claims, incremental lift, latency and dollar cost are unmeasured. Prepared demo reviews are excluded from scoring.

Use `python evaluate.py --live` after configuring credentials and rates. Compare test recall and precision, then inspect every extra finding. Review claims against source text manually. The validator rejects invalid citations before scoring. Record failed runs separately. The cost estimate uses uncached input and output rates and excludes other fees.
