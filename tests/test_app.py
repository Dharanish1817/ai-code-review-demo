from fastapi.testclient import TestClient
import app

client = TestClient(app.app)
DIFF = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1 +1 @@\n-old\n+new"

def test_success(monkeypatch):
    monkeypatch.setattr(app, "generate", lambda _: app.Summary(scope="change", risk="low", reviewers=["backend"], test_gaps=[]))
    assert client.post("/summarize", json={"diff": DIFF}).json()["risk"] == "low"

def test_empty():
    assert client.post("/summarize", json={"diff": ""}).status_code == 422

def test_malformed():
    assert client.post("/summarize", json={"diff": "bad"}).status_code == 422

def test_missing():
    assert client.post("/summarize", json={}).status_code == 422

def test_oversized():
    assert client.post("/summarize", json={"diff": "x"*100001}).status_code == 422

def test_provider_error(monkeypatch):
    def fail(_):
        raise RuntimeError("secret")
    monkeypatch.setattr(app, "generate", fail)
    response = client.post("/summarize", json={"diff": DIFF})
    assert response.status_code == 502
    assert "secret" not in response.text
