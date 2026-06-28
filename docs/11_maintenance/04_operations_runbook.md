# Operations Runbook

## Goal

Prepare for local operation procedures.

## Current Runbook

The local runtime now runs through Docker Compose.

## Planned Procedures

- Start local services with Docker Compose.
- Run backend tests.
- Run frontend checks.
- Ingest sample filings.
- Verify provider configuration.
- Inspect query logs.

## Key Decisions

- `docker compose up --build` is the standard command for local startup.
- Frontend, backend, and Postgres should be available on ports `3000`, `8000`, and `5432`.

## Assumptions

- Local development is the first operating environment.
- Azure OpenAI settings come from a local `.env` file and are not committed.

## Risks

- Missing Docker tooling can slow reviewer setup.

## Impact On Later Stages

Update this file when startup, health, or verification commands change.

## Start Local Services

Run:

```bash
docker compose up --build
```

Expected:

- Frontend listens on `http://localhost:3000`.
- Backend health check responds at `http://localhost:8000/health`.
- Postgres listens on localhost port `5432`.
