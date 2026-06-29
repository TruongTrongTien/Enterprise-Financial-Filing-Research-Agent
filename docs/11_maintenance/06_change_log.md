# Change Log

## Goal

Record notable project changes.

## 2026-06-28

- Started SDLC documentation baseline.
- Approved MVP direction: portfolio MVP with production-style architecture.
- Approved headline workflows: citation-grounded filing Q&A and year-over-year risk comparison.
- Approved stack: Python FastAPI, React/Next.js, Postgres, Docker, Azure OpenAI-compatible API.
- Defined the local configuration contract and repository hygiene baseline.
- Added `.env.example`, `README.md`, and ignore rules for local build and cache artifacts.

## 2026-06-29

- Verified the MVP foundation with the full backend test suite and the frontend production build.
- Ran the marker scan with generated dependency and build directories excluded and found no tracked file markers.
- Recorded the Docker runtime limitation for this environment instead of claiming an unverified local container startup.
- Updated the test summary, manual verification checklist, implementation log, and known issues to match the verified state.
- Enabled explicit local frontend-to-backend CORS support for the FastAPI app.
- Added route-level `/questions` limitation coverage and localhost preflight coverage.
- Marked temporary foundation API behavior and deferred query history/listing features explicitly in the API contract and maintenance docs.

## Key Decisions

- Change log entries should stay concise and factual.

## Assumptions

- Git history will provide detailed diffs.

## Risks

- Change log can become noisy if every tiny edit is recorded.

## Impact On Later Stages

Record milestone-level changes here.

## 2026-06-29 · DESIGN.md scoped for application surfaces

- Added a scope note distinguishing **Marketing Surfaces** from **Application Surfaces** in `DESIGN.md`.
- Added a new top-level section `## Application Surfaces` documenting app-only patterns: app shell (three-region), chat turns, composer, citation chips, ticker chips, status pills, stat pills, trace step cards, memory rows, recent items, user chip, and application spacing rules.
- Clarified the marketing-only Do/Don't rules (teal closing band, portrait hero, pill-on-hero) so they no longer apply globally.
- Added citation chips and ticker chips to the `{rounded.xs}` use list.
- No token values were changed; this is a scoping update so the Next.js reskin (M3) can reference explicit app component names.


## 2026-06-29 · M3 readiness — documentation refresh

- Refreshed the frontend technical design, UI/UX docs (user flows, screen behaviors, form fields, empty/loading/error states), milestones, sprint plan, and task breakdown so they describe the chat-only workspace targeting the Superhumon `DESIGN.md`.
- Marked M0–M2 complete; queued M3 (Superhumon UI reskin) and M4 (evaluation & demo polish).
- No code or token-value changes.


## 2026-06-29 · M3 — Frontend reskin to Superhumon

- Wholesale CSS replacement to Superhumon tokens.
- Three-region app shell implemented (indigo rail / white canvas / off-white rail).
- Reskinned chat thread, technical trace, and memory panels against the Application Surfaces component names from `DESIGN.md`.
- Loaded Inter Variable via `next/font/google`.
- Removed orphan legacy components `answer-panel.tsx` and `comparison-table.tsx`.
- TypeScript type-check passes. `npm run build` deferred (running dev server held `.next/`).

- M3 verification: backend `pytest` (31 passed) and `next build` (success, 3 static routes) both green.


## 2026-06-29 · M4 — Evaluation & demo polish (in progress)

- Added the Golden Question Set (`docs/09_testing/07_golden_set.md`) and automated golden tests (`backend/tests/test_golden_set.py`).
- Backend suite: 34 tests pass (3 new golden tests).
- Rewrote the manual verification checklist for the chat-first workspace.
- Added the demo script (`docs/10_deployment/06_demo_script.md`).
- Refreshed `README.md` for the chat-first MVP.

- UI fix pass on left + right rail: removed horizontal-scroll hack, fixed ticker/question layout, stuck user chip to bottom, replaced fake account with Anonymous, added collapse toggle. Right rail switched to Trace/Memory tabs with expandable trace step cards (Input + Output JSON visible).

- UI iteration: removed fake seed prompts from left rail; left rail now shows real in-session conversation history (timestamp, title from first user message, turns + trace step count, active indicator). Added a collapse toggle for the right rail, including an in-header re-open button.


## 2026-06-29 · M4 complete

- Golden tests, manual checklist, demo script, README refresh, and UI iteration pass all landed.
- Lazy conversation creation fixes the hydration mismatch and removes empty placeholder rows from history.
- Backend `pytest -q`: 34 passed. Frontend `tsc --noEmit`: clean. Frontend `npm run build`: success.
- MVP is demo-ready. Live Azure OpenAI planner verification remains credential-dependent and is not part of the MVP gate.
