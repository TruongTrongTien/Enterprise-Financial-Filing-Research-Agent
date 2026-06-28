# Deployment View

## Goal

Define the first deployment target and future path.

## MVP Deployment

The MVP runs locally with Docker Compose:

- Next.js frontend container.
- FastAPI backend container.
- Postgres container.

## Future Deployment

A later milestone may deploy the frontend and backend to cloud services, attach managed Postgres, configure CI/CD, and add secrets management.

## Key Decisions

- Local Docker Compose is required before cloud deployment.

## Assumptions

- Reviewers can run Docker locally or inspect screenshots and docs.

## Risks

- Cloud deployment too early can distract from core AI reliability.

## Impact On Later Stages

Deployment planning should focus first on reproducible local setup.
