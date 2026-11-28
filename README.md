# AI Code Review Demo

Reconstructed FastAPI prototype for summarizing pull request diffs with OpenAI structured output. This is a new implementation, not recovered historical source code.

## Run

```sh
pip install -r requirements.txt
export OPENAI_API_KEY=your_key
uvicorn app:app --reload
```

POST `/summarize` with JSON `{"diff":"diff --git a/example.py b/example.py\n--- a/example.py\n+++ b/example.py\n@@ -1 +1 @@\n-old\n+new"}`. Review generated scope, risk, reviewer roles and test gaps manually. Never submit secrets or proprietary diffs without authorization. Run `pytest -q` for mocked tests. Live API results are not yet verified.
