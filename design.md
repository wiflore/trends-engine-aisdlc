# Trends Engine — Design

Last updated: 2025-10-05

## 1. Purpose

This design document explains the architecture, data flow, API contract, data models, prompt templates, and an initial folder structure for the Trends Engine web app, using the FastAPI + React stack (as requested in requirements).

## 2. High-level architecture

- Ingestion workers (source-specific): Google Trends worker, arXiv harvester, TikTok hashtag collector (initially synthetic or third-party dataset to avoid ToS issues).
- Normalization layer that converts each source into the canonical ingestion output schema.
- Storage: MongoDB for time-series and metadata (collections: raw_signals, trends, summaries, jobs, logs).
- AI Agent service: separate component (same repo) that performs summarization and synthesis using a configured LLM API. Exposes an internal queue API and logs evidence references.
- Backend API: FastAPI app that serves the dashboard, provides endpoints for listing trends and trend details, and triggers ingestion/jobs in dev.
- Frontend: React + Vite app that calls the backend and renders dashboards and charts.
- Worker queue: lightweight in-process async tasks for MVP; replaceable with Redis + RQ/Celery for scale.

Diagram (textual):

  [Scheduler/HTTP Trigger]
               |
          Ingestion workers
   /----- google_trends_worker -----\
  |-- arxiv_harvester --|-- tiktok_sim --|
               |                 |
            Normalizer -> MongoDB (raw_signals)
               |
          Aggregator -> trends collection
               |
        AI Agent (summarizer & synthesizer) -> summaries collection
               |
        FastAPI (API & admin) <-> React frontend

## 3. Data flow (detailed)

1. Worker fetches source items (e.g., google_trends: topic/time-series; arXiv: metadata; tiktok_sim: hashtag counts).
2. Worker normalizes to canonical signal shape and stores in `raw_signals`.
3. Aggregator job groups by canonical_key and time window, creating/updating a `trends` document with time-series buckets and metadata.
4. For new or changed trends, push a synthesis job to the AI Agent queue.
5. Agent generates `summaries` entries linked to trend_id; stores evidence refs (raw_signals ids and timestamps).
6. Frontend requests trend list and detail (includes `latest_summary`) from FastAPI.

## 4. Key data models (examples)

- raw_signals (MongoDB collection) example document:

  {
    _id: ObjectId,
    source: "google_trends",
    canonical_key: "quantum_computing",
    timestamp: "2025-10-05T12:00:00Z",
    payload: { score: 78, geo: "US", related_queries: [{q:"quantum supremacy", score:80}] },
    retrieved_at: ISODate,
    raw: { ... original raw data ... }
  }

- trends collection example:

  {
    trend_id: "trend:quantum_computing",
    canonical_label: "Quantum computing",
    canonical_key: "quantum_computing",
    domains: ["google_trends","arxiv","tiktok"],
    buckets: [{start: iso, end: iso, google_score_avg: 45, arxiv_count: 3, tiktok_count: 1200}, ...],
    last_updated: ISODate
  }

- summaries collection example:

  {
    summary_id: "sum:trend:quantum_computing:2025-10-05",
    trend_id: "trend:quantum_computing",
    model_version: "gpt-4o-xx",
    text: "...3-5 bullet summary...",
    uncertainty: "low",
    evidence_refs: [{raw_signal_id: ObjectId, source: "arxiv", ts: ISODate, note: "paper: ..."}],
    generated_at: ISODate
  }

## 5. API contract (OpenAPI-style examples)

- GET /api/trends
  - query params: domain?, q?, start?, end?, limit?, sort?
  - response: { items: [{trend_id, canonical_label, domains, snippet, last_summary_excerpt}], next_cursor }

- GET /api/trends/{trend_id}
  - response: { trend: {trend_id, canonical_label, buckets, domains}, latest_summary: {text, evidence_refs}, related_trends: [...] }

- POST /api/ingest/run
  - dev-only; body: {source: "google_trends", params: {...}}
  - response: {job_id, status}

## 6. Prompt templates (summarizer & synthesizer)

- Summarizer prompt template (concise):

  System: You are a concise research assistant. Given time-series and evidence, produce a short summary.

  User: "Summarize the trend `{canonical_label}` using these pieces of evidence. Provide:
    - A 3–5 bullet summary explaining what changed and why it might matter.
    - Evidence list with source, timestamp, and short justification.
    - An uncertainty label: low/medium/high.
  Evidence:
    {evidence_list}
  Output format: JSON {summary: [..bullets..], evidence:[{source, ts, id, note}], uncertainty: "low|medium|high"}

- Cross-domain synthesizer prompt template (concise):

  System: You are a synthesis agent. Given summaries or signals from multiple domains, explain plausible causal or correlative connections.

  User: "Synthesize and list up to 5 hypotheses explaining relationships across these domains for `{canonical_label}`. For each hypothesis include supporting evidence references and a confidence score (0-1)."

  Output: JSON [{hypothesis, confidence, evidence_refs: [...]}, ...]

Notes:
- Always require the model to return evidence_refs that map to `raw_signals` ids. If the model cannot find direct evidence, set confidence low and flag the hypothesis as `speculative=true`.

## 7. Folder structure (scaffold)

trends-engine/
  backend/
    app/
      main.py (FastAPI app)
      api/
        trends.py
        ingest.py
      services/
        ingestion/
          google_trends.py
          arxiv.py
          tiktok_sim.py
        normalizer.py
        aggregator.py
        ai_agent.py
      models/
        mongo_models.py
      jobs/
        scheduler.py
    tests/
    requirements.txt
    Dockerfile

  frontend/
    src/
      App.tsx
      pages/
        TrendList.tsx
        TrendDetail.tsx
      components/
        Chart.tsx
    package.json
    vite.config.ts

  infra/
    docker-compose.yml
    k8s/

  docs/
    design.md
    requirment.md
    engineeringpractices.md

## 8. Deployment and Docker notes

- Backend Dockerfile (MVP): base python:3.11-slim; install requirements, copy app, expose 8000, run uvicorn app.main:app --host 0.0.0.0 --port 8000
- Frontend Dockerfile: node:18; build with Vite; serve with a static server like nginx or serve.
- docker-compose.yml: includes `mongo`, `backend`, `frontend` services and a simple `traefik` or reverse proxy for local testing.

## 9. Observability & testing

- Logs: ship structured logs (JSON) to stdout. Keep ingestion/job logs in `jobs` collection for debugging.
- Metrics: expose Prometheus metrics on /metrics (uvicorn instrumented) for ingestion rates, job queue length, LLM calls, and API latency.
- Tests: unit tests for normalizers and aggregator; integration test to run a small ingest sample and assert `trends` created.

## 10. Security & compliance

- Respect ToS for sources. If scraping is needed, implement rate limits and honor robots.txt.
- Sanitize and do not store any PII. Mask or drop personal identifiers in example posts.
- Secure LLM keys via environment variables and secrets manager in production.

## 11. Scaling & future improvements

- Replace in-process queue with Redis + RQ/Celery for scale.
- Add partitioned time-series store (InfluxDB/TimescaleDB) if time-series read/write becomes heavy.
- Add role-based access control and user accounts for saving dashboards and sharing.

## 12. Milestones (next 7 days)

1. Create repo scaffold with backend + frontend and CI skeleton — Day 1
2. Implement Google Trends ingestion prototype (store to raw_signals) — Day 2–3
3. Implement arXiv harvester and normalizer — Day 3–4
4. Implement aggregator and a minimal trends endpoint + static frontend — Day 4–5
5. Integrate simple LLM summarizer for one trend (dev key) and show in UI — Day 6–7

## 13. Open questions / decisions

- TikTok data sourcing: use synthetic sample data or find a permissible public dataset? (recommended: start synthetic)
- LLM provider: use OpenAI by default or local LLM? (recommended: OpenAI for MVP, keep adapter pattern)
- Do we want authentication for the API in MVP? (optional; recommended: no, but plan tokens for AI calls)

---

If you want, I can now scaffold the repository files (FastAPI app, minimal React app, Dockerfiles) and create `task.md` and `sub-agents.md`. Which would you like me to do next? (I suggest scaffolding minimal backend + frontend next so we can run a tiny demo.)
