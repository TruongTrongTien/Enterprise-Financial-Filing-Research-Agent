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


### 2026-06-29: M3 readiness — documentation refresh

- Refreshed `docs/05_technical_design/02_frontend_design.md` to describe the Superhumon chat-only workspace; removed Apple-parchment language.
- Refreshed `docs/06_ui_ux_design/01_user_flows.md`, `03_screen_behaviors.md`, `04_form_fields.md`, `05_empty_loading_error_states.md` to describe the single chat workspace with composer-only input; removed the legacy ticker/filing form-screen language.
- Refreshed `docs/07_project_planning/02_milestones.md`, `03_sprint_plan.md`, `04_task_breakdown.md` to mark M0–M2 complete, add M3 (Superhumon reskin) and M4 (evaluation & demo polish).
- Logged the refresh in `docs/11_maintenance/06_change_log.md`.
- No code changes in this entry; M3 implementation tasks (M3-T1 through M3-T10) are queued in the task breakdown.


### 2026-06-29: M3 frontend reskin to Superhumon implemented

- Replaced `frontend/app/globals.css` wholesale with Superhumon tokens (indigo `#1b1938`, ink `#292827`, canvas-soft `#fafaf8`, hairline `#e8e4dd`, pale-violet `#c9b4fa`, teal-deep `#0e3030`) and the three-region app shell CSS (`.app-shell`, `.rail-left`, `.center`, `.rail-right`). Removed Apple-parchment and SF Pro stack.
- Updated `frontend/app/layout.tsx` to load Inter Variable via `next/font/google` with `--font-inter` CSS variable; updated metadata title to "Filing Analyst".
- Rewrote `frontend/components/research-workspace.tsx` as the canonical three-region shell: indigo left rail with wordmark, "+ New Conversation" pill, recent list (clickable to pre-fill composer), and user chip; white center with chat thread, sticky composer (Enter to send, Shift+Enter newline), and an "Online" status pill; right rail wired to the Technical Trace and Memory components.
- Rewrote `frontend/components/chat-thread.tsx` to render the `DESIGN.md` Application Surfaces patterns: `chat-turn-user` (right-aligned canvas-soft bubble), `chat-turn-assistant` (white card with hairline border), assistant intro turn, pending-state turn with pulsing violet dot, error-state turn, inline citation chips as `<a class="citation-chip">`, and a Verification status pill.
- Rewrote `frontend/components/technical-trace-panel.tsx` as a `trace-step-card` vertical list with leading status dot (done / running / pending / error), step name, status pill, duration, and a one-line monospace JSON preview. Adds a transient "Running…" card while the request is in flight.
- Rewrote `frontend/components/memory-panel.tsx` as the `memory-row` pattern (label / value / optional ticker chip) with explicit "—" placeholders before the first response.
- Deleted orphan legacy components `frontend/components/answer-panel.tsx` and `frontend/components/comparison-table.tsx` (no longer imported after the chat-first migration in M2).
- Verified with `npx tsc --noEmit` from `frontend/` — no TypeScript errors.
- `npm run build` could not run to completion because a `next dev` process in the workspace was holding `.next/app-path-routes-manifest.json` (`EPERM`). Build verification deferred until the dev server is stopped; the type-check covers the substantive risk of the reskin.
- No backend or `/chat` contract changes. Files changed: `frontend/app/globals.css`, `frontend/app/layout.tsx`, `frontend/components/research-workspace.tsx`, `frontend/components/chat-thread.tsx`, `frontend/components/technical-trace-panel.tsx`, `frontend/components/memory-panel.tsx`. Deleted: `frontend/components/answer-panel.tsx`, `frontend/components/comparison-table.tsx`.


### 2026-06-29: M3 verification completed

- Ran the backend test suite: **31 passed** (`..\\.venv\\Scripts\\python.exe -m pytest tests -q` from `backend/`).
- Ran the frontend production build with a fresh `distDir`: **passed** (`NEXT_DIST_DIR=.next-build npm run build` from `frontend/`). Output: 3 static routes.
- Added `next.config.ts` `distDir` override gated on `NEXT_DIST_DIR` to work around stale Windows file locks on `.next/`.
- Updated `docs/09_testing/05_test_summary.md` with the M3 verification entry.


### 2026-06-29: M4 evaluation & demo polish (in progress)

- Added the Golden Question Set doc at `docs/09_testing/07_golden_set.md` (5 deterministic prompts: G1 comparison, G2 targeted Q&A, G3 memory follow-up, G4 insufficient evidence, G5 unsupported ticker).
- Added automated golden tests in `backend/tests/test_golden_set.py` covering G1, G3, G5 with `FakePlanner` against the AAPL fixtures. Backend suite now reports **34 passed**.
- Rewrote the manual verification checklist (`docs/09_testing/06_manual_verification_checklist.md`) for the chat-first workspace: app shell checks, left/right rail checks, chat thread, error/edge states, API/CORS, optional build sanity.
- Added the demo script at `docs/10_deployment/06_demo_script.md` (~4–5 min walkthrough, screenshots list).
- Rewrote `README.md` with the chat-first MVP description, native + Docker setup paths, demo pointers, and the verified test counts.
- Still pending: live manual walkthrough against the new checklist and screenshot capture (host-side activity; not run from this session).


### 2026-06-29: UI fix pass — left rail + right rail

Addressed the user-reported issues from the M3 live walkthrough:

- **Left rail horizontal scroll** — removed the `width: calc(100% + 24px); margin: 0 -12px` hack. Recent items now use a 2-column CSS grid (44px ticker + 1fr question) inside a properly bounded button. Width is exactly 100%, no overflow.
- **Ticker vs question layout** — the ticker is now a compact violet-tinted badge to the left of a two-line clamped question (was: a full-width bordered pill stacked above the question, which made the chip look like a separate button).
- **User chip stuck to bottom** — the rail is now a column flexbox with the `recent-section` consuming `flex: 1` and the `user-chip` pinned at the bottom with a top hairline divider. No more floating-in-middle behaviour.
- **Fake account** — replaced "Tien Tran / Analyst" with **"Anonymous / Local session"** until auth is implemented. Avatar shows "?".
- **Collapse button** — added a chevron toggle in the rail header. Collapsed state shrinks the rail to 56px and shows only the brand dot, a compact "+ New Conversation" icon button, and the user avatar. State is local React state.
- **Auto-collapse on narrow viewports** — at ≤1024px the rail collapses by default via CSS grid columns.

Right rail:
- **Switched to a tabbed layout** (Trace / Memory) so the panel uses the available vertical space for whichever view the user needs. Each tab has a count badge (e.g., "Trace 4", "Memory 3").
- **Trace step cards are now expandable** — collapsed view shows step index, name, type, status pill, and duration; expanded view shows formatted Input and Output JSON in scrollable code blocks (max 220px each) with proper word-wrap. No more single-line ellipsis-clipping that made debugging impossible.
- **Expand-all / collapse-all** controls for the whole trace.
- **Memory rows** restructured: label on a small caps line above the value, so long values (filings list, tool name) read left-to-right rather than wrapping awkwardly to the right edge.
- **Right rail body scrolls independently** so a long trace can't push memory off-screen.
- Errors/0ms durations: `duration_ms === 0` is now hidden instead of showing "0ms".

Files changed: `frontend/app/globals.css`, `frontend/components/research-workspace.tsx`, `frontend/components/technical-trace-panel.tsx`. (`memory-panel.tsx` already produced the correct shape; the new CSS rules update its rendering.)

Verification:
- `npx tsc --noEmit` → clean.
- `NEXT_DIST_DIR=.next-build npm run build` → success, 3 static routes.
- Backend tests unaffected: not re-run.


### 2026-06-29: M4 evaluation & demo polish complete

- Golden test set: 3 automated golden pytests in `backend/tests/test_golden_set.py` cover G1 (year-over-year comparison), G3 (memory follow-up), G5 (unsupported ticker). Backend suite: 34 tests pass.
- Manual verification checklist rewritten for the chat-first workspace.
- Demo script published at `docs/10_deployment/06_demo_script.md`.
- README rewritten for the chat-first MVP.
- UI iteration pass driven by live walkthrough feedback:
  - Removed the horizontal-scroll hack in the left rail.
  - Replaced the fake user account with "Anonymous / Local session".
  - Pinned the user chip to the bottom of the rail.
  - Added a collapse toggle for both rails (left and right) with auto-collapse at ≤1024px.
  - Replaced the hardcoded RECENT_PROMPTS list with a real in-session conversation history (timestamps, titles from first user message, turns + trace step counts, active indicator).
  - Added conversation id display in the center header with a copy-to-clipboard button. Shows server id when available; otherwise the local id with a `(local)` suffix.
  - Switched the right rail to Trace / Memory tabs with count badges.
  - Trace step cards are now expandable, showing formatted Input and Output JSON in scrollable code blocks.
  - Fixed a hydration mismatch by making conversation creation **lazy** — conversations are only created on the first message, not during initial render. Avoids `crypto.randomUUID()` / `Date.now()` in `useState` initializers.
- Verification: `npx tsc --noEmit` clean, `NEXT_DIST_DIR=.next-build npm run build` success (3 static routes), `pytest -q` 34 passed.
- M4 marked complete in `docs/07_project_planning/02_milestones.md`.
