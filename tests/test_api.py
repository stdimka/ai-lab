import httpx
from fastapi.testclient import TestClient
from openai import APITimeoutError

import app as app_module

client = TestClient(app_module.app)


def test_summarize_returns_summary(monkeypatch):
    monkeypatch.setattr(app_module, "summarize_text", lambda text: "Краткое резюме")

    response = client.post("/summarize", json={"text": "Длинный текст"})

    assert response.status_code == 200
    assert response.json() == {"summary": "Краткое резюме"}


def test_summarize_timeout_returns_504(monkeypatch):
    def fake_summarize(text: str) -> str:
        raise APITimeoutError(request=httpx.Request("POST", "http://test"))

    monkeypatch.setattr(app_module, "summarize_text", fake_summarize)

    response = client.post("/summarize", json={"text": "Длинный текст"})

    assert response.status_code == 504
    assert response.json() == {"detail": "LLM request timed out"}


def test_summarize_rejects_non_string():
    response = client.post("/summarize", json={"text": 123})

    assert response.status_code == 422