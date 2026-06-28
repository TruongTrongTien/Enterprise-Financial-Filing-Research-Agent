# Dependency Map

## Goal

Show sequencing dependencies.

## Dependencies

- Docker Compose depends on backend, frontend, and database service definitions.
- Ingestion depends on database schema.
- Retrieval depends on chunks and embeddings.
- Q&A depends on retrieval and provider client.
- Comparison depends on section-aware chunks and retrieval.
- Frontend result views depend on API contracts.
- Golden tests depend on sample filings and expected evidence.

## Key Decisions

- Data and API contracts come before UI completion.

## Assumptions

- Provider client can be mocked for tests.

## Risks

- Frontend may need adjustment if API response shapes change.

## Impact On Later Stages

Implementation should avoid building comparison before chunk metadata is reliable.
