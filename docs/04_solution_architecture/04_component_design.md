# Component Design

## Goal

Define backend and frontend components at a solution level.

## Backend Components

- API routers for filings, Q&A, comparison, and health.
- Services for ingestion, chunking, embeddings, retrieval, answer generation, comparison, and query logging.
- Repositories for Postgres persistence.
- Provider clients for Azure OpenAI-compatible chat and embeddings.

## Frontend Components

- Filing selector.
- Question input.
- Answer panel with citations.
- Comparison form.
- Risk comparison table.
- Query history view.

## Key Decisions

- Business logic belongs in services and repositories, not route handlers.

## Assumptions

- UI state can call backend APIs directly in the MVP.

## Risks

- Component boundaries may blur if the first implementation is rushed.

## Impact On Later Stages

File structure docs should map these components to directories.
