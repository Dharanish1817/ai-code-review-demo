from typing import Literal
from pydantic import BaseModel, Field

class Request(BaseModel):
    diff: str = Field(max_length=100000)

class Summary(BaseModel):
    scope: str
    risk: Literal["low", "medium", "high"]
    reviewers: list[str]
    test_gaps: list[str]
