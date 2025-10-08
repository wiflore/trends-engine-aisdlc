# Trends Engine — Requirements

Last updated: 2025-10-05

## 1. Summary

A web dashboard that aggregates and analyzes emerging trends from three digital ecosystems: public curiosity (Google Trends), academic research (arXiv publications), and social media culture (TikTok hashtags). The product's core is an AI agent that summarizes individual trends and synthesizes cross-domain insights that reveal connections between public interest, academic activity, and social-media cultural signals.

## 2. Objectives & Users

- Primary objective: surface emerging signals and actionable insights across the three domains to help product teams, researchers, and analysts identify opportunities and risks.
- Secondary objective: provide an exploratory UI and programmatic API for trend queries, time-series visualizations, and AI-generated summaries.

- Target users:
  - Product managers and strategists
  - Market researchers and data journalists
  - Academic researchers scanning topics and diffusion to public/social media

## 3. High-level Features (MVP)

1. Data ingestion pipelines (ETL) for each source:
   - Google Trends: topic search volumes / related queries / geographic breakdowns (via public Trends tooling or via API wrappers/scrapers where allowed)
   - arXiv: ingest new publication metadata and abstracts by subject/category and keywords (via arXiv API/OAI-PMH)
   - TikTok: collect hashtag counts and exemplar posts (subject to ToS; initially use public hashtag counts or third-party datasets / synthetic data if necessary)

2. Storage: time-series and metadata store (initially in-memory or local files; planned DB: MongoDB)

3. AI Agents:
   - Trend Summarizer: generate concise summaries (what, why, signal strength, evidence) for a single trend in a given domain
   - Cross-Domain Synthesizer: identify and explain relationships (e.g., a spike in Google Trends for "quantum" correlates with arXiv submission volumes and a viral TikTok hashtag)
   - Evidence Linker: provide supporting references (timestamps, top sources, example posts/papers)

4. UI Dashboard:
   - Trend list / discovery view with filters (domain, date range, category)
   - Detail view per trend: time-series charts, top signals from each source, AI summary, evidence list
   - Synthesis view: cross-domain graphs and AI-generated insights
   - Export/share: PDF or JSON export of a trend report

5. API endpoints (minimal):
   - GET /api/trends - list trends with filters
   - GET /api/trends/{id} - get trend detail and AI summary
   - POST /api/ingest/run - trigger a data ingestion job (dev only)

## 4. Non-Functional Requirements (NFRs)

- Reliability: scheduled ingestion jobs must complete or surface errors. Retry policy for transient failures.
- Latency: UI requests that read aggregated data should respond within 300–500ms for common queries (MVP: best-effort)
- Scalability: design modular ingestion workers so sources can scale separately.
- Security & Privacy: do not store any PII; respect robots.txt and API ToS for scraping; rate-limit scrapers.
- Explainability: AI summaries must include a list of sources and timestamps used as evidence.

## 5. Data Contracts (inputs / outputs)

- Source ingestion outputs (normalized shape):
  - id: string
  - source: enum[google_trends, arxiv, tiktok]
  - canonical_key: string (normalized topic/hashtag or arXiv query)
  - timestamp: ISO8601
  - metric: object (depends on source):
    - google_trends: {score: number (0-100), geo?: string, related_queries?: [{q, score}]}
    - arxiv: {title, authors[], abstract, categories[], doi?, published_date}
    - tiktok: {hashtag, count_estimate, example_posts: [{id, text, author, ts}]}

- Trend object (aggregated):
  - trend_id: string
  - canonical_label: string
  - domain_signals: {google_trends?: [...], arxiv?: [...], tiktok?: [...]} (time-sliced series)
  - latest_summary: {text, generated_at, model_version, evidence_refs[]}

## 6. AI Agent Behavior and Safety

- Use an explicit prompt template for the summarizer and synthesizer that requests:
  - concise explanation (3–5 bullets)
  - evidence list (with timestamps & source links/ids)
  - uncertainty estimate (low / medium / high)

- Model usage: start with a small LLM locally or via API (developer choice). Log prompt and model response for audit.
- Do not hallucinate links: if the model cannot find direct evidence, flag uncertainty instead of inventing references.

## 7. Compliance & Legal Notes

- Verify allowed usage for Google Trends, arXiv, and TikTok data sources. If scraping TikTok is disallowed, fall back to public third-party datasets or mock data for MVP.
- Provide a data retention policy (default 90 days for detailed raw posts; aggregated time-series can be kept longer).

## 8. Success Criteria (MVP)

- Ingest at least 30 topics across the three domains over a 7-day simulation or live run.
- AI summaries for 80% of topics should include correct source references (manual sampling).
- Dashboard enables discovery and export for a trend in <= 3 clicks.

## 9. Constraints & Risks

- Data access is the key constraint (TikTok scraping risks, rate limits on Google Trends).
- LLM cost and latency may limit real-time synthesis; plan for async synthesis jobs.

## 10. Minimal Tech Stack (MVP suggestion)

- Backend: Python (FastAPI) or Node (Express/Fastify) — FastAPI recommended for quick async ingestion and OpenAPI.
- Storage: MongoDB (or local JSON + plan to migrate to MongoDB later)
- UI: React + Vite + a charting library (Chart.js, Recharts, or visx)
- Worker/Job queue: Celery/RQ or Python Async tasks / lightweight cron for MVP
- LLM: OpenAI or local LLM adapter (configurable in env)

## 11. Initial Milestones (first 2 weeks)

1. Repo scaffold + README + basic FastAPI server (endpoints stubbed) — Day 1–2
2. Google Trends ingestion prototype (sample queries, normalized output) — Day 3–5
3. arXiv ingestion prototype (harvest metadata) — Day 4–6
4. Local synthetic TikTok hashtag ingestion (or third-party dataset) — Day 5–8
5. Basic React dashboard with trend list and detail view (static data) — Day 6–10
6. Integrate AI summarizer for one domain, show summary in UI — Day 9–12

## 12. Operational Notes

- Logging: structured logs for ingestion jobs and model calls. Store recent logs in the DB and rotate.
- Metrics: ingest success rate, model token usage, UI latency, number of trends surfaced.

## 13. Acceptance Checklist (for the MVP requirement doc)

- [ ] Repo scaffold created and bootstrapped
- [ ] Ingestion prototype for at least two sources
- [ ] Dashboard with list and detail view
- [ ] AI summarizer integrated and visible in UI
- [ ] Export of a single trend report to JSON/PDF

---

If this looks good, I'll create `design.md` next with architecture diagrams, API contract examples, data-flow, and initial folder structure. If you want changes to the requirements, tell me which sections to update.
