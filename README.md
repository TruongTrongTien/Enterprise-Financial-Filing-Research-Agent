# Enterprise Financial Filing Research Agent

A portfolio-grade AI research assistant for public-company filings. The MVP is a citation-grounded chat workspace over a controlled set of SEC 10-K filings, with a transparent planner-mediated agent that exposes its tool calls and structured memory in side panels.

## Stack

- **Backend:** FastAPI + SQLAlchemy + Postgres (pgvector-compatible schema).
- **Agent:** planner abstraction (Azure OpenAI-compatible) + tool registry + memory store + technical trace + citation verifier.
- **Frontend:** Next.js (App Router), Inter Variable, Superhumon design system (see `DESIGN.md`).
- **Runtime:** Docker Compose for local development.

## What the MVP Does

- Single chat workspace (no form screens). Ask any question about a US 10-K in natural language.
- The agent plans a tool call, executes it against the ingested filings, returns prose with inline citation chips, and exposes its planning trace and memory state in the right rail.
- Two flagship workflows:
  - **Q&A** over a single filing with citations, confidence, and limitations.
  - **Year-over-year risk factor comparison** showing Added / Changed / Removed themes with citations.

## Local Setup

1. Copy `.env.example` to `.env` and fill the Azure OpenAI values (or leave defaults for the offline `FakePlanner` test path).
2. **Option A — Docker (one command):**
   ```
   docker compose up --build
   ```
   Then open `http://localhost:3000`.
3. **Option B — Native dev (two terminals):**
   - Backend: from `backend/`
     ```
     ..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
     ```
   - Frontend: from `frontend/`
     ```
     npm install
     npm run dev
     ```
   - Open `http://localhost:3000`.

### Services

- Frontend: `http://localhost:3000`
- Backend health: `http://localhost:8000/health`
- Postgres: `localhost:5432`

## Demo

Walk-through script: `docs/10_deployment/06_demo_script.md`. Recommended seed prompts:

1. "Compare Apple's risk factor language between 2022 and 2023."
2. "Summarize the risk factors section of the 2023 filing." (after #1 — exercises memory)
3. "What is Apple's R&D budget for fiscal year 2031?" (exercises honest limitations)

The full deterministic prompt set used by automated tests is in `docs/09_testing/07_golden_set.md`.

## Verification

- Backend tests: `..\.venv\Scripts\python.exe -m pytest -q` from `backend/` → 34 tests pass (3 of them golden-set tests).
- Frontend type-check: `npx tsc --noEmit` from `frontend/`.
- Frontend production build: `NEXT_DIST_DIR=.next-build npm run build` from `frontend/` (the `NEXT_DIST_DIR` override works around stale Windows file locks on `.next/`).
- Manual UI walkthrough: `docs/09_testing/06_manual_verification_checklist.md`.

## Documentation

Project documents live in `docs/`. Highlights:

- **Design system:** `DESIGN.md` (Superhumon — indigo / white / teal, application surfaces section for the chat workspace).
- **Stitch reference:** project `Filing Analyst (v2)` (`14320078197383773895`), canonical screen `Filing Analyst Terminal` (`b5372291921645d788bb0c9d2f9ec7f1`).
- **Approved MVP spec:** `docs/superpowers/specs/2026-06-28-enterprise-financial-filing-research-agent-design.md`.
- **Milestones:** `docs/07_project_planning/02_milestones.md` (M0–M3 complete; M4 in progress).
- **Demo script:** `docs/10_deployment/06_demo_script.md`.
