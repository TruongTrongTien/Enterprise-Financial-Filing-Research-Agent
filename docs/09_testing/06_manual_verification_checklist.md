# Manual Verification Checklist

## Goal

Define current foundation checks without overstating unavailable behaviors.

## Current Foundation Checks

- Docker Compose starts the frontend, backend, and Postgres on a Docker-enabled host.
- Frontend loads the research workspace.
- Q&A submission returns the current insufficient-evidence limitation response.
- Risk comparison submission returns the current limitation response.
- Browser requests from `http://localhost:3000` to `http://localhost:8000` succeed through the configured local CORS policy.
- Setup docs match the actual commands used for backend tests, frontend build, and Docker startup.

## Deferred Demo-Readiness Checks

- Available company and filings are visible after the listing routes are implemented.
- Q&A returns a cited answer for a known question after retrieval and database wiring are added.
- Q&A returns a limitation for an unsupported question.
- Citation details match source filing chunks after cited Q&A is wired through the API.
- Risk comparison returns structured themes after retrieval-backed comparison is implemented.
- Query history shows recent activity after query logging and history routes are implemented.

## Key Decisions

- Manual verification is split between foundation-ready checks and deferred demo-readiness checks.

## Assumptions

- Demo data will include at least two comparable filings when retrieval-backed comparison is ready.
- Docker validation will be performed on a host with working daemon access.

## Risks

- Manual checklist can miss regressions without automated tests.
- Deferred items can drift if they are not promoted into active milestone work.

## Impact On Later Stages

Automated tests should cover repeated checks where practical.
