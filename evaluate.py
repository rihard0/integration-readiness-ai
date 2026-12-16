import argparse
import json
import time

from src import engine as e

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
args = parser.parse_args()
labels = e.read("evals/dataset.json")


def run(live):
    usage = []

    def predict(data):
        if live:
            items, u = e.infer(data)
            usage.append(u)
            return items
        return e.baseline(data)

    start = time.perf_counter()
    cases = e.read("data/examples/specs.json")
    scores = {}
    for split in ["dev", "test"]:
        tp = fp = fn = 0
        errors = {}
        for x in labels:
            if x["split"] != split:
                continue
            text = cases[x["id"]]["text"]
            expected = set(x["missing"])
            actual = {i.area for i in predict(text)}
            tp += len(actual & expected)
            fp += len(actual - expected)
            fn += len(expected - actual)
            if expected != actual:
                errors[x["id"]] = dict(
                    extra=sorted(actual - expected), missed=sorted(expected - actual)
                )
        scores[split] = dict(
            precision=tp / (tp + fp) if tp + fp else None,
            recall=tp / (tp + fn),
            unsupported=fp,
            hits=tp,
            missed=fn,
            errors=errors,
        )
    return dict(scores=scores, seconds=time.perf_counter() - start, usage=usage)


result = {"baseline": run(False)}
if args.live:
    result["model"] = run(True)
    e.Path("evals/live.json").write_text(json.dumps(result, indent=2), encoding="utf8")
print(json.dumps(result, indent=2))
