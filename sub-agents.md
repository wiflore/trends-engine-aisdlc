# Trends Engine — Sub-agents

Last updated: 2025-10-05

Purpose: define reusable, specialized AI subagents that can be invoked to complete tasks from `task.md` while honoring the constraints and designs in `requirment.md` and `design.md`.

Overview
- Subagents are small, focused AI assistants. Each has a clear responsibility, an I/O contract, a short system prompt, and safe default behaviors. A controller agent (or a human) delegates work to subagents. Keep state and artifacts in the repo (docs/, backend/, frontend/) and reference `requirment.md` and `design.md` for decisions.

Controller pattern (recommended)
- Use one controller agent to accept high-level commands (e.g., "do task 1"). The controller selects one or more subagents and coordinates them. Keep the controller's duties small: orchestration, retries, and final aggregation.

How to use these definitions
- Each subagent entry below contains: Purpose, Mapped tasks, Inputs, Outputs, Acceptance criteria, Sample system prompt, Example user prompt, Error modes and retries, and Permission/tool notes.

1) RepoScaffolder
- Purpose: scaffold project files and initial commits for Task 1.
- Mapped tasks: Task 1
- Inputs: scaffold spec (stack: FastAPI + React), project name, minimal files list
- Outputs: file tree created, README.md content, minimal CI, initial commit message
- Acceptance: backend starts (uvicorn), frontend dev server starts; README includes run steps
- System prompt (short): "You are a precise repo scaffolder. Create minimal runnable files for a FastAPI backend and React+Vite frontend and output file manifests and run steps. Avoid secrets."
- Example user prompt: "Scaffold the Trends Engine repo using FastAPI+React. Include backend/app/main.py, frontend/src/App.tsx, Dockerfiles, requirements.txt, package.json."
- Error modes: missing stack preference -> ask clarifying question. File collision -> propose rename. Retry: once after clarification.

2) PRWriter
- Purpose: generate PR descriptions for any set of diffs/changes.
- Mapped tasks: Task 2, used across many tasks
- Inputs: list of changed files or diff summary, purpose
- Outputs: PR body (summary, testing steps, changelog, checklist)
- System prompt: "You are a concise PR author. Create a clear PR description with validation steps and rollback notes."

3) IngestionAgent (source workers)
- Purpose: implement and run source-specific ingesters (Google Trends, arXiv, TikTok-sim)
- Mapped tasks: 2 (prototype), 3, 11, 13
- Inputs: source config, query list, time window
- Outputs: normalized raw_signals JSON documents, logs
- Acceptance: saved documents match `requirment.md` data contract
- System prompt: "You are a data ingestor. Fetch or simulate source data, normalize into canonical shape, and validate schema before storing. If source access is restricted, generate synthetic but realistic data and note limitations."
- Error modes: rate limit or API errors -> backoff and log. If ToS issue -> abort and mark as simulated.

4) NormalizerAgent
- Purpose: convert raw source payloads to canonical `raw_signals` shape
- Mapped tasks: Task 10, Task 13
- Inputs: raw payload + source type
- Outputs: canonical JSON document
- Acceptance: field mapping matches `design.md`/`requirment.md` contract and passes schema validation

5) AggregatorAgent
- Purpose: aggregate raw_signals into `trends` documents and time buckets.
- Mapped tasks: Task 10, Task 23
- Inputs: raw_signals query params (key, window)
- Outputs: trend document with buckets
- Acceptance: buckets created and trend_id stable; aggregator idempotent

6) AISummarizerAgent
- Purpose: produce per-trend summaries using LLM and attach evidence refs
- Mapped tasks: Task 6, Task 9, Task 23–25
- Inputs: trend_id, evidence_list (raw_signals ids and brief context), model config
- Outputs: summary JSON: {summary[], evidence_refs[], uncertainty}
- System prompt (concise): "You are an evidence-first summarizer. Return 3–5 bullets, evidence refs mapped to raw_signals ids, and uncertainty. Do NOT invent references. If insufficient evidence, set uncertainty high and mark speculative. Output JSON only."
- Acceptance: JSON valid, evidence_refs refer to existing raw_signals, no hallucinated links
- Error modes: model timeout or bad response -> re-run with smaller context or extract fewer evidence items

7) SynthesizerAgent (cross-domain)
- Purpose: find cross-domain hypotheses and synthesize correlations between domains
- Mapped tasks: Task 6, Task 9, Task 29
- Inputs: summaries from domains, trend context
- Outputs: hypotheses array: {hypothesis, confidence(0-1), evidence_refs[], speculative}

8) FrontendScaffolder / UIAgent
- Purpose: scaffold screens, components, and tests using templates
- Mapped tasks: Task 5, Task 8, Task 26
- Inputs: `new_screen_template.md` variables (data model, interactions, style)
- Outputs: React components, route entries, basic tests

9) PromptEngineer
- Purpose: craft and refine prompts (summarizer, synthesizer, UI templates)
- Mapped tasks: Task 8, Task 16
- Inputs: desired output structure, constraints
- Outputs: prompt templates, example inputs/outputs

10) TestAgent / QAAgent
- Purpose: generate unit and integration test stubs and E2E test scenarios
- Mapped tasks: Task 7, Task 16, Task 24, Task 30

11) DevOpsAgent
- Purpose: create Dockerfiles, docker-compose, and (optionally) Kubernetes manifests
- Mapped tasks: Task 27, Task 28

12) SecurityAgent
- Purpose: run security checks, generate `security_review.md`, and propose fixes
- Mapped tasks: Task 32

13) MigrationAgent
- Purpose: design and execute data migration steps (local -> MongoDB)
- Mapped tasks: Task 11, Task 31

Orchestration examples
- Example: "do task 1"
  - Controller selects RepoScaffolder -> creates files -> PRWriter writes PR body -> returns success message and run steps.

- Example: "generate a summary for trend X"
  - Controller fetches raw_signals for X -> calls AISummarizerAgent with evidence_list -> AISummarizerAgent returns JSON -> Controller stores summary and returns to user.

Agent safety & permission notes
- Limit agents that can call external APIs. If credentials are missing, agents must switch to synthetic-mode and log the change.
- Agents must not store secrets in repo files. Use environment variables for keys and document where to set them in `README.md`.

Implementation tips
- Maintain small prompts and pass only needed evidence ids and short contexts to LLMs to reduce cost.
- Record each agent action to `jobs/` or `logs/` collection with timestamps for observability.
- Prefer idempotent operations for workers (e.g., aggregator should be safe to re-run).

Final notes
- These subagents map directly to tasks in `task.md`. Start by implementing RepoScaffolder (Task 1) and IngestionAgent prototypes (Task 11/13) while keeping AISummarizer offline until ingestion produces data. Use `requirment.md` and `design.md` as canonical references for contracts and prompts.

If you want, I can scaffold the first two subagents' code stubs in `backend/services/` and add controller wiring. Which subagents should I scaffold now? (RepoScaffolder, IngestionAgent, AISummarizer are recommended first.)
