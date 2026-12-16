import hashlib

import streamlit as st
from openai import OpenAIError

from src import engine as e

st.set_page_config(layout="wide")
st.title("Integration Readiness AI")
st.caption("Synthetic samples • Local baseline • Optional live OpenAI analysis")
cases = e.read("data/examples/specs.json")
sample = cases[0]["text"]
case = st.selectbox(
    "Example", range(len(cases)), format_func=lambda i: cases[i]["name"]
)
file = st.file_uploader("Optional specification", type=["txt", "md"])
try:
    raw = file.getvalue().decode("utf-8-sig") if file else cases[case]["text"]
except UnicodeDecodeError:
    st.error("Use UTF-8.")
    st.stop()
text = st.text_area("Requirements", raw, key="spec" + str(case) + raw[:120], height=140)
try:
    data = e.parse(text)
except ValueError as exc:
    st.error(str(exc))
    st.stop()
key = hashlib.sha256(text.encode()).hexdigest()
simple = e.baseline(data)
st.caption(
    "Live analysis sends your input to OpenAI and may incur costs. Use fictional data only."
)
if st.button("Run live analysis"):
    st.session_state.pop("live", None)
    try:
        st.session_state.live = (key, *e.infer(data))
    except (ValueError, OpenAIError) as exc:
        st.error(
            str(exc)
            if isinstance(exc, ValueError)
            else "Model request failed. Check access and try again."
        )
saved = st.session_state.get("live")
if saved and saved[0] == key:
    items = saved[1]
    st.write(saved[2])
    mode = "Live inference"
elif data == sample:
    items = e.Review(items=e.read("data/examples/review.json")).items
    e.validate(data, items)
    mode = "Illustrative review • precomputed"
else:
    items = simple
    mode = "Keyword baseline only"
st.subheader(mode)
report = ["# " + "Integration Readiness AI", mode]
key += str(items)
left, right = st.columns(2)
left.subheader("Checklist")
left.write([i.area for i in simple] or "All keywords present")
right.subheader("Proposed gaps")
right.write([i.area for i in items] or "No flags. Verify manually.")
for i in items:
    st.divider()
    st.write(i.area, i.reason)
    line = data[: data.index(i.quote)].count("\n") + 1
    st.text(f"Line {line} · {i.quote}")
    action = st.text_input("Clarification", i.action, key=key + i.area)
    if st.checkbox("Include in report", True, key=key + i.area + "keep"):
        report.append(f"## {i.area}\n{i.reason}\n\n> L{line} {i.quote}\n\n{action}")
st.download_button("Download Markdown", "\n\n".join(report), "report.md")
