# Deployment Plan

## Goal

Define deployment approach.

## MVP Plan

1. Run locally with Docker Compose.
2. Document required environment variables.
3. Verify frontend, backend, and database health.
4. Add screenshots or demo notes after UI implementation.

## Future Plan

- Add CI/CD.
- Deploy frontend and backend to cloud services.
- Use managed Postgres.
- Add secret management and authentication.

## Key Decisions

- Local Docker Compose is the first deployment target.

## Assumptions

- Cloud deployment follows after MVP quality is proven.

## Risks

- Cloud deployment can add complexity before the demo is reliable.

## Impact On Later Stages

Release checklist should stay local-first until cloud deployment starts.
