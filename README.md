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
Open http://localhost:8000 for the browser review interface or http://localhost:8000/docs for interactive API documentation. Use Load example, then Generate review. The interface uses the same /summarize API.

## Offline demo (no API key)
Set `REVIEW_MODE=demo` (PowerShell: `$env:REVIEW_MODE = "demo"`) before starting Uvicorn. This deterministic keyword-based demonstration is not AI-generated and does not execute tests. The default mode is `ai`.

## Example
```sh
curl -X POST http://localhost:8000/summarize -H "Content-Type: application/json" --data-binary @examples/request.json
```
See examples/response.json for an illustrative response. GET /health checks process availability only.

## Tests
Run python -m pytest -q. Eighteen test cases cover success, empty and malformed input, missing fields, oversized input and provider errors. Additional tests cover health, offline mode, provider refusals and missing completions. The provider is mocked. GitHub Actions runs the suite on pushes and PRs.

## Design
See docs/architecture.md. app.py handles routing, schemas.py defines the request and response contracts, service.py handles the provider. OPENAI_MODEL optionally overrides the default gpt-4o-mini.

## Limitations
This is a local demonstration, not a production review system. Binary and rename-only diffs are unsupported; validation is intentionally lightweight. AI summaries can be wrong and require human review. Do not send confidential diffs without permission. Authentication and rate limiting are not implemented. Live provider testing is pending. Historical AI prompts are unavailable; see AI_CHANGELOG.md.

## Static analysis
POST `/analyze` accepts the same diff payload and returns changed file paths, added/removed line counts and line-level heuristic findings. Rules flag dynamic execution, shell execution, disabled TLS verification, bare exceptions and debug output. These are review hints, not proven vulnerabilities; quoted strings and comments can trigger false positives. Only added lines in ordinary unified text hunks are analyzed.

## Reviewer quick start
Clone this repository, install requirements, then set `REVIEW_MODE=demo` in your shell and run `python -m uvicorn app:app`. Visit http://localhost:8000. For live AI, set `REVIEW_MODE=ai` and `OPENAI_API_KEY` in your shell. `.env.example` lists configuration variables; it is not automatically loaded. No credentials are required for the offline demo or automated tests.
