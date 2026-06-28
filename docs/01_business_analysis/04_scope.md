# Scope

## Goal

Separate MVP scope from future scope.

## In Scope For MVP

- Controlled filing ingestion for selected companies and filings.
- Single-company filing Q&A with citations.
- Year-over-year risk factor comparison for one company.
- Query logging for retrieved chunks, model configuration, latency, and cost metadata when available.
- Docker Compose local setup.
- SDLC documentation and implementation logs.

## Out Of Scope For MVP

- Full SEC universe ingestion.
- Multi-company comparison.
- Advanced reranking dashboard.
- User accounts and permissions.
- Production cloud deployment.
- Human feedback collection.

## Key Decisions

- Multi-company comparison remains a future milestone.
- Cloud deployment is planned after the local demo is reliable.

## Assumptions

- The first controlled dataset can prove the system design.

## Risks

- Ingestion scope may expand unless explicitly constrained.

## Impact On Later Stages

Requirements, API contracts, and tests should enforce the MVP boundary.
