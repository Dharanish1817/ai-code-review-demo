from fastapi import FastAPI, HTTPException
from pathlib import Path
from fastapi.responses import FileResponse
from schemas import Request, Summary
from service import generate

app = FastAPI(title="PR Summarizer")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/summarize", response_model=Summary)
def summarize(request: Request):
    diff = request.diff.strip()
    if not diff:
        raise HTTPException(422, "Empty PR")
    if not diff.startswith("diff --git ") or "\n@@" not in diff:
        raise HTTPException(422, "Expected a unified Git text diff")
    try:
        return generate(diff)
    except Exception:
        raise HTTPException(502, "Summary provider unavailable")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")

@app.post("/analyze")
def static_analysis(request: Request):
    from analysis_engine import analyze
    if not request.diff.startswith("diff --git ") or "\n@@" not in request.diff:
        raise HTTPException(422, "Expected a unified Git text diff")
    return analyze(request.diff)
