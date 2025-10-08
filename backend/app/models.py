from pydantic import BaseModel
from typing import List, Optional


class Trend(BaseModel):
    trend_id: str
    canonical_label: str
    domains: List[str]


class Summary(BaseModel):
    text: str
    evidence_refs: Optional[List[str]] = None
