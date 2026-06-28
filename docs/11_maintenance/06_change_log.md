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
