# Implementation Log

## Goal

Record implementation history.

## Entries

### 2026-06-28: Documentation baseline started

- Created SDLC documentation baseline from the approved portfolio MVP direction.
- Confirmed MVP scope: filing Q&A and year-over-year risk comparison.
- Confirmed stack: FastAPI, Next.js, Postgres, Docker, Azure OpenAI-compatible API.

### 2026-06-28: Configuration contract planned

- Added the implementation plan for the MVP.
- Defined the local environment variable contract.
- Confirmed that application code will start after the implementation plan is approved.

### 2026-06-28: Backend health check scaffolded

- Added `backend/requirements.txt` with the pinned FastAPI test stack from Task 2.
- Created the project-local `.venv` and installed the backend dependencies there.
- Added the FastAPI app entrypoint, health router, and health test.
- Verified `GET /health` returns the exact service status payload required by the task.
- Verified the app works from the backend working directory with the project-local Python 3.12 venv.

### 2026-06-28: Database models and session layer implemented

- Added the environment-driven backend settings contract in `backend/app/core/config.py`.
- Added the SQLAlchemy declarative base and session factory in `backend/app/db/base.py` and `backend/app/db/session.py`.
- Added the MVP ORM models for `companies`, `filings`, `document_chunks`, and `query_logs` in `backend/app/db/models.py`.
- Added a model metadata test in `backend/tests/test_models.py` and verified it fails before implementation and passes after implementation.
- Kept the initial schema compatible with a future pgvector migration by storing chunk embedding payloads in text for now.

### 2026-06-28: Controlled filing samples and chunking service implemented

- Added the controlled AAPL 2022 and 2023 risk factor sample texts under `sample-data/filings/`.
- Added `app.services.chunking` with the `Chunk` dataclass and `chunk_text()` helper for section-aware fixed-size chunking.
- Added focused tests in `backend/tests/test_chunking.py`, verified the expected import failure first, then verified both tests pass after implementation.
- Updated the maintenance known-issues list to remove the resolved sample-dataset gap.

### 2026-06-28: Ingestion repository and filing persistence service implemented

- Added `app.repositories.filings` with company lookup, filing persistence, and chunk persistence helpers.
- Added `app.services.ingestion` with the `FilingInput` dataclass and `ingest_filing()` orchestration for company, filing, and chunk writes.
- Added `backend/tests/conftest.py` with a reusable in-memory SQLite session fixture for backend database tests.
- Added the ingestion persistence test, verified the expected import failure first, then verified the service persists the company, filing, and chunk records.

### 2026-06-28: Retrieval scoring and citation formatting implemented

- Added `app.services.retrieval` with `Citation` and `RetrievedChunk` dataclasses plus `score_text()` and `format_citation()`.
- Added focused retrieval tests, verified the expected import failure first, then verified citation shaping and shared-term scoring pass.
- Kept citation formatting in services so later Q&A and comparison code can reuse the same stable citation shape.

### 2026-06-28: Q&A service and temporary questions API implemented

- Added `app.schemas.questions` with the request and response contracts for the Q&A endpoint.
- Added `app.services.qa` with `AnswerResult` and `answer_question()` so later tasks can pass retrieved chunks into the service without changing the API contract.
- Added `app.api.questions` and registered it in `app.main` to expose the temporary `POST /questions` route required by the task brief.
- Added focused Q&A service tests, verified the expected import failure first, then verified the service returns the low-confidence fallback and retrieved-context answer shape.
- Confirmed the full backend test suite still passes after the new route and schema additions.

### 2026-06-28: Risk comparison service and temporary comparison API implemented

- Added `app.schemas.comparisons` with request and response models for the risk comparison contract.
- Added `app.services.comparison` with `RiskTheme` and `compare_risk_factors()` so later tasks can pass retrieved chunks into the comparison workflow.
- Added `app.api.comparisons` and registered it in `app.main` to expose the temporary `POST /comparisons/risk-factors` route required by the task brief.
- Added focused comparison tests, verified the expected import failure first, then verified the service detects the added artificial intelligence theme and the route returns the temporary limitation payload.
- Updated the API contract to note that comparison responses currently return limitations until retrieval is wired in.

### 2026-06-28: Next.js research workspace scaffolded

- Added the `frontend/` Next.js workspace with App Router entrypoints, API client, shared types, and reusable answer/comparison components.
- Built the first-screen research workspace so the app opens directly into single-company filing Q&A and year-over-year risk comparison.
- Styled the workspace to follow the project Apple-style guidance: parchment canvas, white utility cards, SF Pro system stack, blue pill actions, 18px radii, and no decorative gradients or shadows.
- Verified `npm install` completed and `npm run build` passed for the frontend after scaffolding.

### 2026-06-29: Task 9 frontend verification completed

- Re-verified the frontend worktree with `npm install` and `npm run build` from `frontend/`.
- Confirmed the Next.js app builds successfully and opens directly into the research workspace.
- Prepared the Task 9 delivery report in `.superpowers/sdd/task-9-report.md`.

### 2026-06-29: Task 10 Docker Compose local runtime implemented

- Added `backend/Dockerfile`, `frontend/Dockerfile`, and `docker-compose.yml` to define the local runtime for the API, UI, and Postgres.
- Updated `README.md`, `docs/10_deployment/01_deployment_plan.md`, and `docs/11_maintenance/04_operations_runbook.md` with the Compose startup flow and expected local URLs.
- Verified the backend test suite with `..\.venv\Scripts\python.exe -m pytest tests` from `backend/`.
- Verified the frontend production build with `npm run build` from `frontend/`.
- Attempted `docker compose up --build`, but Docker Desktop/daemon access was unavailable in this environment.

### 2026-06-29: Task 11 verification and documentation updates completed

- Re-ran the full backend test suite with `..\.venv\Scripts\python.exe -m pytest -v` from `backend/` and confirmed all 11 tests passed.
- Re-ran the frontend production build with `npm run build` from `frontend/` and confirmed the Next.js build completed successfully.
- Ran the marker scan with generated dependency and build directories excluded and confirmed no tracked project-file matches.
- Updated `docs/09_testing/05_test_summary.md` with the current verification status table and the Docker runtime limitation for this environment.
- Updated `docs/09_testing/06_manual_verification_checklist.md` to reflect the demo-ready verification checklist.
- Updated `docs/11_maintenance/01_known_issues.md` and `docs/11_maintenance/06_change_log.md` to match the current MVP foundation state.
- Recorded the task report in `.superpowers/sdd/task-11-report.md`.

### 2026-06-29: Final review fixes for local frontend integration completed

- Added `Settings.cors_allowed_origins` in `backend/app/core/config.py` with explicit local frontend defaults and registered FastAPI `CORSMiddleware` in `backend/app/main.py`.
- Added route-level backend coverage in `backend/tests/test_qa.py` for the current `POST /questions` insufficient-evidence response and the `http://localhost:3000` preflight request.
- Updated the API contract, configuration doc, known issues, and manual verification checklist to mark `/questions`, query history, and other unwired behaviors as temporary or deferred instead of current.
- Re-ran the backend suite and frontend production build after the fixes, then prepared the final review report in `.superpowers/sdd/final-review-fix-report.md`.

## Key Decisions

- Implementation remains aligned to the approved docs and Task 2 brief.
- Project-local virtual environments are required for this Python 3.14 host because the pinned stack installs cleanly on Python 3.12 but not on the default interpreter.
- Database access is centralized through a single SQLAlchemy session factory.

## Assumptions

- Later backend tasks will continue using the same project-local venv approach.
- The session layer will be consumed by repositories, not route handlers.

## Risks

- Running the pinned backend stack on the host Python 3.14 interpreter is not reliable in this workspace.
- The MVP embedding field is a text placeholder, so a follow-up migration will be needed when vector storage is wired in.
- The frontend uses manually entered filing IDs until the filing list endpoint is available.
- Docker verification can be blocked when the local Docker daemon or Docker Desktop is unavailable in the workspace.
- Browser-to-API integration depends on the documented local origins remaining aligned with frontend development URLs.

## Impact On Later Stages

Future entries should reference milestone, files changed, tests run, and documentation updates.


## 2026-06-29 Milestone 2 Agent Implementation

- Added chat-first agent architecture with planner abstraction, tool registry, memory, trace, answer writer, and verifier.
- Added `POST /chat`.
- Added chat-first frontend workspace.
- Automated tests use fake planners; Azure OpenAI live verification remains credential-dependent.
