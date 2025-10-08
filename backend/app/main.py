from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Trends Engine API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health():
    return {"status": "ok"}


@app.get("/api/trends")
async def list_trends(q: str = None, limit: int = 10):
    # Minimal static response for scaffold/demo
    items = [
        {"trend_id": "trend:example_1", "canonical_label": "Example Trend 1", "domains": ["google_trends"]},
        {"trend_id": "trend:example_2", "canonical_label": "Example Trend 2", "domains": ["arxiv"]},
    ]
    return {"items": items[:limit]}


@app.get("/api/trends/{trend_id}")
async def get_trend(trend_id: str):
    return {
        "trend": {"trend_id": trend_id, "canonical_label": "Example Trend", "buckets": []},
        "latest_summary": {"text": "No summary yet", "evidence_refs": []},
    }
