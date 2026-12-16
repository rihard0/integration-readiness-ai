from types import SimpleNamespace

import pytest
from streamlit.testing.v1 import AppTest

from src import engine as e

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


def test_live_contract(monkeypatch):
    monkeypatch.setenv("INPUT_USD_PER_MILLION", "1")
    monkeypatch.setenv("OUTPUT_USD_PER_MILLION", "2")
    expected = e.Review(items=e.read("data/examples/review.json"))

    def parse(**request):
        assert request["text_format"] is e.Review
        assert request["input"][1]["role"] == "user"
        return SimpleNamespace(
            output_parsed=expected,
            usage=SimpleNamespace(input_tokens=100, output_tokens=50),
        )

    client = SimpleNamespace(responses=SimpleNamespace(parse=parse))
    items, metrics = e.infer(data, client)
    assert items == expected.items
    assert metrics["estimated_usd"] == pytest.approx(0.0002)
