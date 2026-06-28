# Container Design

## Goal

Define local runtime containers.

## Containers

| Container | Responsibility |
| --- | --- |
| frontend | Next.js app for the demo UI. |
| backend | FastAPI app for ingestion, Q&A, comparison, and logs. |
| postgres | Relational database and future vector storage. |

## Key Decisions

- Use Docker Compose as the local runtime interface.
- Keep frontend and backend deployable as separate services.

## Assumptions

- The backend can reach Postgres through Compose networking.

## Risks

- Local model provider credentials may be missing.

## Impact On Later Stages

Deployment docs must include environment variable setup and health checks.
