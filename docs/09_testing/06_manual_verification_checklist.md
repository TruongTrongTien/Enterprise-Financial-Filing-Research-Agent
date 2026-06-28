# Manual Verification Checklist

## Goal

Define end-to-end demo checks.

## Checklist

- Docker Compose starts the frontend, backend, and Postgres on a Docker-enabled host.
- Frontend loads the research workspace.
- Available company and filings are visible.
- Q&A returns a cited answer for a known question.
- Q&A returns a limitation for an unsupported question.
- Citation details match source filing chunks.
- Risk comparison returns structured themes.
- Query history shows recent activity.
- Setup docs match the actual commands used for backend tests, frontend build, and Docker startup.

## Key Decisions

- Manual verification focuses on interview demo readiness.

## Assumptions

- Demo data will include at least two comparable filings.
- Docker validation will be performed on a host with working daemon access.

## Risks

- Manual checklist can miss regressions without automated tests.

## Impact On Later Stages

Automated tests should cover repeated checks where practical.
