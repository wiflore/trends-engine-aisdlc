# Trends Engine — Task List (agent-friendly)

Last updated: 2025-10-05

Purpose: provide a numbered, ordered task list (Task 1..32) mapped from the project steps so you or an agent can execute tasks by saying "do task N". Each task includes sub-tasks, estimated effort, dependencies, outputs, and acceptance criteria.

Usage: to run a task, say: "do task N" where N is the task number below. Each task is intentionally small and contains sub-tasks so an agent can pick them off incrementally.

-------------------------------------------------------------------------------

Task 1 — Create your own repo (scaffold)
- Short: Scaffold a new repo for the Trends Engine (backend + frontend + docs + tests).
- Sub-tasks:
  1. Create project root and README.md
  2. Scaffold backend folder (FastAPI) with minimal main.py, requirements.txt, tests/
  3. Scaffold frontend folder (React + Vite) with basic App and pages
  4. Add basic CI skeleton (GitHub Actions) and .gitignore
  5. Commit and produce an initial PR description draft
- Estimate: 2–4 hours
- Dependencies: none
- Outputs: repo scaffold in filesystem, README, initial commit
- Acceptance: backend starts (uvicorn) and frontend dev server starts; README lists how to run dev servers
- Agent role: repo-scaffolder
 - Primary sub-agent: RepoScaffolder (see `sub-agents.md`)
 - Agent steps:
   1. RepoScaffolder: create file tree and minimal runnable files.
   2. RepoScaffolder: add README and run steps.
   3. PRWriter: draft initial PR body for the scaffold commit.

Task 2 — AI-written PR description
- Short: Generate a PR description for the initial scaffold or any feature PR.
- Sub-tasks:
  1. Read changed files or PR diff
  2. Create a well-structured PR body: summary, motivation, testing instructions, changelog, rollout notes
  3. Add checklist and reviewers suggestions
- Estimate: 15–30 minutes
- Dependencies: Task 1 or any pending PR
- Outputs: PR description markdown
- Acceptance: PR body is clear and includes steps to validate locally
- Agent role: documentation writer
 - Primary sub-agent: PRWriter (see `sub-agents.md`)
 - Agent steps:
   1. PRWriter: analyze diff or changed files.
   2. PRWriter: generate PR body with validation steps and checklist.
   3. Controller: attach PR body to commit/PR and return summary.

Task 3 — AI pair programming drill (NFR)
- Short: Pick one NFR (e.g., performance) and iterate on code with an agent.
- Sub-tasks:
  1. Select an NFR and target component (e.g., aggregator function)
  2. Run profiling or simple measurement
  3. Propose changes, implement, and test
  4. Validate improvement vs baseline
- Estimate: 2–6 hours (depends on scope)
- Dependencies: Task 1 (codebase present)
- Outputs: updated code, test or benchmark, PR
- Acceptance: measurable improvement (e.g., 20% faster) or readability improvement with tests
- Agent role: pair programmer
 - Primary sub-agent: Controller (orchestrates interactive Pair Programming)
 - Agent steps:
   1. Controller: select component and baseline metrics.
   2. Controller + TestAgent: propose and apply changes iteratively.
   3. TestAgent: run benchmarks/tests and report improvements.

Task 4 — Define engineering norms
- Short: Create `engineeringpractices.md` describing style, conventions, testing, branching, and PR rules.
- Sub-tasks:
  1. Draft a first version with code style and testing rules
  2. Draft a second variant (stricter or more lenient)
  3. Add sample snippet demonstrating rules (e.g., button component implementation guideline)
- Estimate: 1–2 hours
- Dependencies: Task 1
- Outputs: `engineeringpractices.md` with two versions and examples
- Acceptance: file present and referenced from README
- Agent role: policy author
 - Primary sub-agent: PromptEngineer
 - Agent steps:
   1. PromptEngineer: draft two variants of `engineeringpractices.md`.
   2. PRWriter: produce examples and snippet templates.
   3. Controller: commit and add reference in README.

Task 5 — Create new screen
- Short: Add a new page (e.g., Settings) in the React app integrated into routing.
- Sub-tasks:
  1. Add route and menu entry
  2. Implement Settings page UI with basic form controls
  3. Wire simple state (local or via context)
  4. Add a unit/visual test (Jest/React Testing Library)
- Estimate: 2–4 hours
- Dependencies: Task 1, Task 4 (style guidelines)
- Outputs: new UI route and tests
- Acceptance: page accessible from nav; tests pass
- Agent role: UI engineer
 - Primary sub-agent: FrontendScaffolder / UIAgent
 - Agent steps:
   1. FrontendScaffolder: scaffold Route + Component + CSS.
   2. FrontendScaffolder: wire state and navigation.
   3. TestAgent: add basic unit/visual tests.

Task 6 — Visual redesign (GPT-4o assisted)
- Short: Ask a visual model for improved UI proposal and implement adjustments.
- Sub-tasks:
  1. Export current screen snapshot / describe layout
  2. Query DIAL/GPT for redesign suggestions
  3. Implement changes (CSS + layout)
  4. Validate via a visual/UX checklist
- Estimate: 2–6 hours
- Dependencies: Task 5
- Outputs: redesigned screen and short design rationale
- Acceptance: visual layout improved per checklist (spacing, hierarchy, contrast)
- Agent role: design assistant + implementer
 - Primary sub-agent: PromptEngineer
 - Agent steps:
   1. PromptEngineer: create a visual redesign prompt and suggestions.
   2. FrontendScaffolder: apply layout/CSS changes.
   3. TestAgent: run visual/UX checklist and report.

Task 7 — Script: Most changed files
- Short: Create a script (git-based) that lists files with highest churn.
- Sub-tasks:
  1. Implement a script using `git log --name-only --pretty=format:` and aggregate counts
  2. Add CLI flags (since, top N)
  3. Add tests or example run
- Estimate: 30–90 minutes
- Dependencies: repo with git history (Task 1)
- Outputs: script in tools/ or scripts/ and README example
- Acceptance: script outputs ranked list and supports `--since` and `--top` flags
- Agent role: tooling author
 - Primary sub-agent: TestAgent
 - Agent steps:
   1. TestAgent: implement git-based churn script and CLI flags.
   2. TestAgent: add example run and unit test for parser.
   3. Controller: commit script and add usage to tools/README.

Task 8 — UI template prompt generator
- Short: Create `new_screen_template.md` prompt template to generate new screens with the agent.
- Sub-tasks:
  1. Write prompt template with required inputs (data model, interactions, styling)
  2. Test it by generating a second screen and saving result
  3. Store template and generated output in repo
- Estimate: 1–2 hours
- Dependencies: Task 5
- Outputs: `new_screen_template.md` and one generated screen
- Acceptance: template generates consistent screen scaffolds
- Agent role: prompt engineer
 - Primary sub-agent: PromptEngineer
 - Agent steps:
   1. PromptEngineer: author `new_screen_template.md` with placeholders.
   2. FrontendScaffolder: use template to scaffold a screen and commit result.
   3. TestAgent: verify generated screen compiles and tests run.

Task 9 — AI-generated `engineeringpractices.md`
- Short: Ask AI to analyze the repo and produce `engineeringpractices.md` and `userflows.md`.
- Sub-tasks:
  1. Gather repo structure and key files
  2. Generate tech summary and conventions
  3. Commit `engineeringpractices.md` and `userflows.md`
- Estimate: 1–2 hours
- Dependencies: Task 1
- Outputs: two docs in `docs/`
- Acceptance: docs reflect codebase and include sample rules
- Agent role: repo analyst
 - Primary sub-agent: PromptEngineer
 - Agent steps:
   1. PromptEngineer: scan repo and infer conventions.
   2. PromptEngineer: draft `engineeringpractices.md` and `userflows.md`.
   3. Controller: commit docs and link in README.

Task 10 — Define DB layer (datastructure.md)
- Short: Introduce DB and define schema for core feature (Trend, Summary, RawSignal, User).
- Sub-tasks:
  1. Create `datastructure.md` describing collections and fields
  2. Create starter models (pydantic/mongoengine) in backend/models
  3. Add migration notes and sample queries
- Estimate: 2–4 hours
- Dependencies: Task 1
- Outputs: `datastructure.md` and model stubs
- Acceptance: models exist and are imported by backend with no syntax errors
- Agent role: data modeller
 - Primary sub-agent: MigrationAgent
 - Agent steps:
   1. MigrationAgent: draft `datastructure.md` with collection schemas.
   2. MigrationAgent: create starter pydantic/mongo models.
   3. TestAgent: run import checks to ensure models load.

Task 11 — Tech migration: local -> MongoDB
- Short: Migrate feature data storage from in-memory/local files to local MongoDB.
- Sub-tasks:
  1. Add MongoDB connection and config
  2. Rewire storage layer to use collections
  3. Provide a migration script to move sample local data
  4. Add integration test (local Mongo container or mocked client)
- Estimate: 3–6 hours
- Dependencies: Task 10
- Outputs: Mongo-backed storage and migration script
- Acceptance: API endpoints return same data with Mongo backend
- Agent role: DB integrator
 - Primary sub-agent: MigrationAgent
 - Agent steps:
   1. MigrationAgent: add MongoDB connection/config and env guidance.
   2. MigrationAgent: rewire storage layer to use new collections.
   3. TestAgent: run integration test against local Mongo and validate data parity.

Task 12 — Script: mock config generator
- Short: Generate a script that emits mock JSON configs (e.g., topics, simulation parameters).
- Sub-tasks:
  1. Implement generator CLI producing JSON or .env-style output
  2. Include templates for trend seeds (topics + time-series)
  3. Add instructions for using the generated mock data
- Estimate: 30–90 minutes
- Dependencies: none
- Outputs: scripts/mock_config_generator.py and sample output
- Acceptance: script produces valid JSON and sample can be ingested by ingestion workers
- Agent role: data tooling
 - Primary sub-agent: TestAgent
 - Agent steps:
   1. TestAgent: implement CLI generator producing JSON mock seeds.
   2. TestAgent: produce sample output and ingestion example.
   3. Controller: commit script and document usage.

Task 13 — Web scraping: real data collector
- Short: Find a permissible public data source (HTML/table) and implement a parser that saves structured output.
- Sub-tasks:
  1. Identify a public source (example: NOAA, NASA, arXiv API is preferred over scraping)
  2. Implement a scraper/parser with rate limiting and error handling
  3. Save output to JSON/Mongo
  4. Add tests or sample run script
- Estimate: 3–6 hours
- Dependencies: Task 1, Task 10
- Outputs: scraper code and sample dataset
- Acceptance: data persists to raw_signals; respects robots.txt and rate limits
- Agent role: data engineer
 - Primary sub-agent: IngestionAgent
 - Agent steps:
   1. IngestionAgent: identify permissable source (prefer API over scrape).
   2. IngestionAgent: implement fetch + NormalizerAgent: normalize to canonical shape.
   3. TestAgent: persist a small sample to `raw_signals` and validate schema.

Task 14 — MCP: integrate external context (IDE augmentation)
- Short: Connect an MCP server (or simulate its responses) to enrich agent context.
- Sub-tasks:
  1. Decide MCP endpoint and API format
  2. Implement adapter in agent service to query MCP
  3. Add sample enrichment flow (e.g., weather context)
- Estimate: 2–4 hours
- Dependencies: Task 1
- Outputs: adapter and example usage
- Acceptance: agent can call MCP adapter and include context in prompts
- Agent role: integrator
 - Primary sub-agent: IngestionAgent
 - Agent steps:
   1. IngestionAgent: implement adapter to MCP or simulated MCP responses.
   2. Controller: provide an example enrichment flow that augments prompts.
   3. TestAgent: verify enriched prompts include MCP context.

Task 15 — MCP + project tool integration (Notion/JIRA)
- Short: Connect to Notion/JIRA (or mock) to import tasks/requirements and generate docs.
- Sub-tasks:
  1. Add connector that reads from the planning tool API
  2. Map pages / issues to requirement templates
  3. Generate `requirements.md` or `spec.md` from tool data
- Estimate: 3–6 hours (may require credentials)
- Dependencies: Task 1
- Outputs: connector and generated docs
- Acceptance: sample import works with provided test data
- Agent role: project tool integrator
 - Primary sub-agent: Controller (use dedicated connector modules)
 - Agent steps:
   1. Controller: attempt to connect to the tool (or run in mock mode).
   2. Controller: map pages/issues to requirement templates.
   3. PRWriter: produce generated requirement docs and commit.

Task 16 — Use Playwright MCP for automation
- Short: Automate simple UI flows with Playwright and agent commands.
- Sub-tasks:
  1. Add Playwright tests for TrendList -> TrendDetail -> export flow
  2. Integrate with Playwright MCP (if available) or run local tests
  3. Add CI step to run E2E tests
- Estimate: 3–8 hours
- Dependencies: Task 5
- Outputs: Playwright test suite and CI job
- Acceptance: E2E tests run in CI or locally and pass against dev server
- Agent role: QA automation
 - Primary sub-agent: TestAgent
 - Agent steps:
   1. TestAgent: author Playwright tests for core UI flows.
   2. TestAgent: integrate tests into CI pipeline (optional MCP integration).
   3. Controller: run tests and report flakiness.

Task 17 — Postman API collection creation
- Short: Generate a Postman collection for the backend API.
- Sub-tasks:
  1. Build requests for list and detail endpoints and ingest triggers
  2. Add example responses and environment variables
  3. Export collection and add to repo
- Estimate: 30–90 minutes
- Dependencies: Task 1, Task 10
- Outputs: postman_collection.json
- Acceptance: collection imports into Postman and sample requests succeed against dev server
- Agent role: API documenter
 - Primary sub-agent: TestAgent
 - Agent steps:
   1. TestAgent: collect OpenAPI spec or endpoint descriptions.
   2. TestAgent: create Postman collection with example requests/responses.
   3. Controller: save `postman_collection.json` to repo.

Task 18 — Auth flow: Day 1 — Registration
- Short: Implement registration endpoint and user model.
- Sub-tasks:
  1. Add User model and DB collection
  2. Implement POST /register with validation and hashing
  3. Add simple tests
- Estimate: 2–4 hours
- Dependencies: Task 10, Task 11
- Outputs: /register endpoint and tests
- Acceptance: new user can register and is persisted (no plaintext password)
- Agent role: backend engineer
 - Primary sub-agent: Controller (orchestrates backend changes)
 - Agent steps:
   1. Controller: add User model and DB collection using MigrationAgent if needed.
   2. Controller: implement POST /register with validation and hashing.
   3. TestAgent: add unit tests validating password hashing and storage.

Task 19 — Auth flow: Day 2 — Login + session
- Short: Implement login and session or JWT token issuance.
- Sub-tasks:
  1. Implement POST /login returning JWT or session cookie
  2. Add token validation middleware
  3. Add tests for login and token validation
- Estimate: 2–4 hours
- Dependencies: Task 18
- Outputs: /login endpoint, token management
- Acceptance: token-protected endpoints accept valid tokens only
- Agent role: backend engineer
 - Primary sub-agent: Controller
 - Agent steps:
   1. Controller: implement POST /login issuing JWT or session cookie.
   2. Controller: add token validation middleware.
   3. TestAgent: add tests for login flow and token expiry.

Task 20 — Auth flow: Day 3 — Protected route
- Short: Add at least one protected GET route requiring auth.
- Sub-tasks:
  1. Create GET /api/me or /api/protected that returns user-specific data
  2. Add integration test that calls route with and without token
- Estimate: 1–2 hours
- Dependencies: Task 19
- Outputs: protected endpoint and tests
- Acceptance: unauthenticated requests receive 401; authenticated receive 200
- Agent role: backend engineer
 - Primary sub-agent: Controller
 - Agent steps:
   1. Controller: add GET /api/me or similar protected route.
   2. TestAgent: write integration tests for authenticated vs unauthenticated calls.
   3. Controller: ensure proper error codes (401) on failures.

Task 21 — Error policy: define and enforce
- Short: Create error handling conventions and implement in routes.
- Sub-tasks:
  1. Draft `error_policy.md` with structure and codes
  2. Implement a global error handler returning standard JSON
  3. Update routes to use structured errors
- Estimate: 1–3 hours
- Dependencies: Task 1
- Outputs: `error_policy.md` and handler implementation
- Acceptance: API returns documented error shapes and tests validate codes
- Agent role: reliability engineer
 - Primary sub-agent: PromptEngineer
 - Agent steps:
   1. PromptEngineer: draft `error_policy.md` with standard JSON error shapes.
   2. Controller: implement global error handler middleware.
   3. TestAgent: add tests to assert error responses and codes.

Task 22 — Review day: engineering audit
- Short: Ask agent to review 10 random files for alignment with engineering practices.
- Sub-tasks:
  1. Select 10 files randomly
  2. Run automated linter/static checks and gather findings
  3. Produce `audit_report.md` with issues and fixes
- Estimate: 1–2 hours
- Dependencies: Task 4, Task 1
- Outputs: audit report and action items
- Acceptance: report created and actionable
- Agent role: code auditor
 - Primary sub-agent: TestAgent
 - Agent steps:
   1. TestAgent: select files and run linters/static analyzers.
   2. TestAgent: summarize non-conformance and generate `audit_report.md`.
   3. Controller: open issues/PRs for high-priority fixes.

Task 23 — API addition end-to-end (1st run)
- Short: Add a new POST endpoint (e.g., create a saved search or project) with docs and tests.
- Sub-tasks:
  1. Design request/response schema
  2. Implement endpoint and DB model
  3. Add unit and integration tests
  4. Document in OpenAPI and Postman
- Estimate: 3–6 hours
- Dependencies: Task 10
- Outputs: new endpoint and tests
- Acceptance: tests pass and API documented
- Agent role: feature developer
 - Primary sub-agent: Controller
 - Agent steps:
   1. Controller: design request/response and create pydantic schemas.
   2. Controller: implement endpoint and DB model (MigrationAgent if needed).
   3. TestAgent: add unit/integration tests and add to Postman collection.

Task 24 — API addition end-to-end (2nd run)
- Short: Repeat previous pattern on another endpoint and improve quality.
- Sub-tasks: same as Task 23, with retrospective improvements
- Estimate: 2–5 hours
- Dependencies: Task 23
- Outputs: second endpoint and comparison notes
- Acceptance: improved code quality or speed vs previous run
- Agent role: feature developer
 - Primary sub-agent: Controller
 - Agent steps:
   1. Controller: repeat Task 23 flow with improvements from prior run.
   2. TestAgent: run regression and compare performance/coverage.
   3. PRWriter: generate PR body and notes about improvements.

Task 25 — API addition end-to-end (3rd run)
- Short: Add another endpoint with slightly higher complexity (2 data types).
- Sub-tasks: design, implement, test, document
- Estimate: 4–8 hours
- Dependencies: Task 24
- Outputs: complex endpoint and tests
- Acceptance: endpoint works with multi-entity validation and tests
- Agent role: feature developer
 - Primary sub-agent: Controller
 - Agent steps:
   1. Controller: design the multi-entity endpoint and validation rules.
   2. Controller: implement, and MigrationAgent: update models.
   3. TestAgent: add comprehensive tests and run coverage.

Task 26 — UI Screen addition x3
- Short: Add three new UI screens using templates and agent pair programming.
- Sub-tasks:
  1. Use `new_screen_template.md` to scaffold screens
  2. Implement navigation and basic tests
  3. Review with design checklist
- Estimate: 6–12 hours total
- Dependencies: Task 5, Task 8
- Outputs: 3 new screens and tests
- Acceptance: screens pass tests and match template
- Agent role: UI engineer + prompt-driven scaffolder
 - Primary sub-agent: FrontendScaffolder / UIAgent
 - Agent steps:
   1. FrontendScaffolder: use `new_screen_template.md` to create screens.
   2. FrontendScaffolder: wire routing and state management.
   3. TestAgent: provide snapshot/unit tests for each screen.

Task 27 — Dockerize the app
- Short: Create Dockerfiles for backend and frontend and a docker-compose for local dev.
- Sub-tasks:
  1. Add backend Dockerfile and healthcheck
  2. Add frontend Dockerfile and nginx static serve
  3. Create docker-compose.yml with mongo and services
  4. Document local dev steps
- Estimate: 2–4 hours
- Dependencies: Task 1, Task 11
- Outputs: Dockerfiles and docker-compose
- Acceptance: `docker-compose up` brings services up and they can talk to mongo
- Agent role: devops
 - Primary sub-agent: DevOpsAgent
 - Agent steps:
   1. DevOpsAgent: author backend and frontend Dockerfiles.
   2. DevOpsAgent: create `docker-compose.yml` including mongo.
   3. TestAgent: verify `docker-compose up` boots services and healthchecks.

Task 28 — Run on local Kubernetes
- Short: Prepare k8s manifests and run app on local k3d/minikube/kind cluster.
- Sub-tasks:
  1. Create deployment and service YAMLs for backend, frontend, and mongo
  2. Add simple ingress (optional)
  3. Provide instructions for running locally
- Estimate: 4–8 hours
- Dependencies: Task 27
- Outputs: k8s manifests and run instructions
- Acceptance: app reachable in local cluster
- Agent role: devops
 - Primary sub-agent: DevOpsAgent
 - Agent steps:
   1. DevOpsAgent: create k8s manifests and optional ingress.
   2. DevOpsAgent: document local cluster setup steps (k3d/minikube/kind).
   3. TestAgent: validate service reachability in the cluster.

Task 29 — E2E feature spec with agent QA
- Short: Create a new feature spec and ask agent to QA it against code and requirements.
- Sub-tasks:
  1. Write spec doc with acceptance criteria
  2. Ask agent to check for contradictions with `requirment.md` and code
  3. Resolve found gaps
- Estimate: 1–3 hours
- Dependencies: Task 1, Task 4
- Outputs: spec and QA report
- Acceptance: spec validated and updated
- Agent role: product + QA
 - Primary sub-agent: PromptEngineer
 - Agent steps:
   1. PromptEngineer: write feature spec with acceptance criteria.
   2. PromptEngineer: run QA checks against `requirment.md` and `design.md`.
   3. Controller: resolve contradictions and update spec.

Task 30 — Edge case generator for testing
- Short: Generate 5+ non-obvious edge cases for an endpoint and add test stubs.
- Sub-tasks:
  1. Pick an endpoint
  2. Use agent to produce edge cases and expected outcomes
  3. Implement test stubs or full tests
- Estimate: 1–3 hours
- Dependencies: Task 23
- Outputs: test cases and/or tests
- Acceptance: tests exist and are reviewable
- Agent role: test generator
 - Primary sub-agent: TestAgent
 - Agent steps:
   1. TestAgent: generate non-obvious edge cases for the selected endpoint.
   2. TestAgent: implement test stubs or full tests.
   3. Controller: add tests to CI and report coverage gaps.

Task 31 — Legacy upgrade / refactor
- Short: Migrate backend to newer Python version or refactor API using modern patterns.
- Sub-tasks:
  1. Identify language/runtime changes necessary
  2. Run automated fixes and tests
  3. Produce migration notes
- Estimate: 4–12 hours (varies)
- Dependencies: Task 1
- Outputs: migrated code and notes
- Acceptance: tests pass and code compiles under target version
- Agent role: migration assistant
 - Primary sub-agent: MigrationAgent
 - Agent steps:
   1. MigrationAgent: identify breaking changes and propose fixes.
   2. MigrationAgent: apply automated refactors and run tests.
   3. Controller: document migration notes and open PRs.

Task 32 — Security review
- Short: Ask agent to analyze auth flow and code for vulnerabilities and produce `security_review.md`.
- Sub-tasks:
  1. Run static checks (bandit, Snyk, or linters) and gather findings
  2. Ask agent to review auth routes and LLM usage
  3. Produce `security_review.md` with prioritized fixes
- Estimate: 2–6 hours
- Dependencies: Task 18–20 (auth implemented)
- Outputs: `security_review.md` and remediation plan
- Acceptance: at least one critical issue fixed or a tracked mitigation
- Agent role: security auditor
 - Primary sub-agent: SecurityAgent
 - Agent steps:
   1. SecurityAgent: run static security scans and gather findings.
   2. SecurityAgent: review auth flows and LLM usage for weaknesses.
   3. Controller: produce `security_review.md` and prioritize fixes.

-------------------------------------------------------------------------------

Notes:
- Tasks are intentionally modular. Agents can be assigned to a single task (e.g., "do task 1") or chained ("do tasks 1, 2, 3").
- If a task fails due to missing credentials (e.g., Notion/JIRA, TikTok access), the agent should fall back to mock/simulated data and note the limitation.
- For every task that modifies code, create a PR with tests and a clear PR description (Task 2 template can be reused).

If you'd like, I can now scaffold the repo (Task 1) and create a sample PR description (Task 2). Which task should I run first?"*** End Patch