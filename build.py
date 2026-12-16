import json

from src import engine as e

review = e.read("data/examples/review.json")
cases = e.read("data/examples/specs.json")[:4]
options = [r["name"] for r in cases]
data = []
for i, r in enumerate(cases):
    flags = [x.area for x in e.baseline(r["text"])]
    items = (
        review
        if i == 0
        else [
            dict(
                area=k,
                quote=r["text"],
                reason="The specification leaves this decision open.",
                action=e.questions[list(e.rules).index(k)],
            )
            for k in [
                ["Cadence", "Approval"],
                ["Mapping", "Compatibility"],
                list(e.rules),
                [],
            ][i]
        ]
    )
    data.append(dict(**r, items=items, flags=flags))
html = e.Path("template.html").read_text(encoding="utf8")
options = "".join(f'<option value="{i}">{v}</option>' for i, v in enumerate(options))
e.Path("index.html").write_text(
    html.replace("OPTIONS", options).replace(
        "DATA", json.dumps(data, ensure_ascii=False)
    ),
    encoding="utf8",
)
