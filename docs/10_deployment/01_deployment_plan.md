# Deployment Plan

## Goal

Define deployment approach.

## MVP Plan

1. Run locally with Docker Compose.
2. Document required environment variables in `.env.example` and the README.
3. Verify frontend, backend, and database health with `docker compose up --build`.
4. Add screenshots or demo notes after UI implementation.

## Future Plan

- Add CI/CD.
- Deploy frontend and backend to cloud services.
- Use managed Postgres.
- Add secret management and authentication.

## Key Decisions

- Local Docker Compose is the first deployment target for the frontend, backend, and Postgres.
- The runtime uses host ports `3000`, `8000`, and `5432` for the local developer loop.

## Assumptions

- Cloud deployment follows after MVP quality is proven.
- Developers keep secrets in local `.env` files instead of committing them.

## Risks

- Cloud deployment can add complexity before the demo is reliable.
- Docker Desktop or daemon availability can block local verification on some machines.

## Impact On Later Stages

Release checklist should stay local-first until cloud deployment starts, and runtime verification should remain part of the acceptance flow for local changes.
