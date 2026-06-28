# Actors And Permissions

## Goal

Define actors for the MVP.

## Actors

| Actor | Permissions |
| --- | --- |
| Demo user | View filings, ask questions, run comparisons, inspect citations. |
| Maintainer | Run ingestion, configure providers, run tests, update docs. |
| External LLM provider | Receives prompts and embedding inputs through configured API calls. |

## Key Decisions

- The MVP does not include user accounts or role-based access control.

## Assumptions

- Local demo users are trusted.

## Risks

- A future hosted version will need authentication and rate limits.

## Impact On Later Stages

Security design should document MVP non-goals and future auth needs.
