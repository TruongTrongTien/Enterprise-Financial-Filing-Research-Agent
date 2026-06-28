# Manual Verification Checklist

## Goal

Define end-to-end demo checks.

## Checklist

- Docker Compose starts all services.
- Frontend loads the research workspace.
- Available company and filings are visible.
- Q&A returns cited answer for a known question.
- Q&A returns limitation for unsupported question.
- Citation details match source filing chunks.
- Risk comparison returns structured themes.
- Query history shows recent activity.
- Setup docs match actual commands.

## Key Decisions

- Manual verification focuses on interview demo readiness.

## Assumptions

- Demo data will include at least two comparable filings.

## Risks

- Manual checklist can miss regressions without automated tests.

## Impact On Later Stages

Automated tests should cover repeated checks where practical.
