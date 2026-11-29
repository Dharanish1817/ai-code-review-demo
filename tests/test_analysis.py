from analysis_engine import analyze
from fastapi.testclient import TestClient
from app import app

DIFF = """diff --git a/a.py b/a.py
--- a/a.py
+++ b/a.py
@@ -4,2 +4,3 @@
-eval(old)
 unchanged()
+eval(new)
+print(new)
"""

def test_line_numbers_and_removed_code():
    result = analyze(DIFF)
    assert result["files"] == ["a.py"]
    assert result["added"] == 2
    assert result["removed"] == 1
    assert [(f["line"], f["rule"]) for f in result["findings"]] == [(5,"dynamic-execution"),(6,"debug-output")]

def test_api():
    client = TestClient(app)
    assert client.post("/analyze",json={"diff":DIFF}).json() == analyze(DIFF)
    assert client.post("/analyze",json={"diff":"bad"}).status_code == 422

def test_second_hunk():
    result = analyze(DIFF + "@@ -20 +30 @@\n-old\n+except:\n")
    assert result["findings"][-1]["line"] == 30
