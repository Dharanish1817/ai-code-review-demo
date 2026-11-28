from fastapi import FastAPI, HTTPException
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
