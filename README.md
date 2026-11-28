# AI Code Review Demo

A reconstructed FastAPI prototype for structured pull request summaries using OpenAI. It reports scope, risk, suggested reviewer roles and missing tests. It does not merge or modify PRs.

## Setup
Python 3.11 recommended.
```sh
python -m venv .venv
# Activate the virtual environment for your OS
pip install -r requirements.txt
export OPENAI_API_KEY=your_key
uvicorn app:app --reload
```
On PowerShell use $env:OPENAI_API_KEY = "your_key" instead of export. Never commit keys.
Open http://localhost:8000/docs for interactive API documentation.

## Example
```sh
curl -X POST http://localhost:8000/summarize -H "Content-Type: application/json" --data-binary @examples/request.json
```
See examples/response.json for an illustrative response. GET /health checks process availability only.

## Tests
Run python -m pytest -q. Six tests cover success, empty and malformed input, missing fields, oversized input and provider errors. The provider is mocked. GitHub Actions runs the suite on pushes and PRs.

## Design
See docs/architecture.md. app.py handles routing, schemas.py defines the request and response contracts, service.py handles the provider. OPENAI_MODEL optionally overrides the default gpt-4o-mini.

## Limitations
This is a local demonstration, not a production review system. Binary and rename-only diffs are unsupported; validation is intentionally lightweight. AI summaries can be wrong and require human review. Do not send confidential diffs without permission. Authentication and rate limiting are not implemented. Live provider testing is pending. Historical AI prompts are unavailable; see AI_CHANGELOG.md.
