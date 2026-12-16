from src import engine as e
from streamlit.testing.v1 import AppTest
import pytest
from types import SimpleNamespace

data = e.read("data/examples/specs.json")[0]["text"]


def test_invalid():
    for raw in ["", "x" * 12001]:
        with pytest.raises(ValueError):
            e.parse(raw)


def test_schema():
    with pytest.raises(ValueError):
        e.Review(items=[{}])


def test_evidence():
    review = e.Review(items=e.read("data/examples/review.json"))
    e.validate(data, review.items)
    review.items[0].quote = "invented"
    with pytest.raises(ValueError):
        e.validate(data, review.items)


def test_no_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(ValueError):
        e.infer(data)


def test_refusal():
    client = SimpleNamespace(
        responses=SimpleNamespace(
            parse=lambda **kw: SimpleNamespace(output_parsed=None)
        )
    )
    with pytest.raises(ValueError):
        e.infer(data, client)


def test_baseline():
    assert not e.baseline(data)


def test_app():
    at = AppTest.from_file("../app.py", default_timeout=30).run()
    assert not at.exception and at.text_area
    at.selectbox[0].select_index(1).run()
    assert not at.exception


