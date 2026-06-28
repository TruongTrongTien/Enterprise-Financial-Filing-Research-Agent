# Data Flow

## Goal

Track data movement through the system.

## Flow

1. Filing source data enters ingestion.
2. Parsed text and metadata are stored in Postgres.
3. Chunk text is sent to Azure OpenAI-compatible embedding deployment.
4. Embeddings and chunk metadata are stored.
5. User query enters FastAPI from the Next.js frontend.
6. Backend retrieves relevant chunks from Postgres.
7. Prompt context is sent to Azure OpenAI-compatible chat deployment.
8. Answer, citations, and logs are stored or returned.

## Key Decisions

- Environment variables control provider endpoint, deployment names, and API versions.

## Assumptions

- No secrets are stored in source control.

## Risks

- Filing text sent to the model provider should be treated as external data transfer.

## Impact On Later Stages

Security and configuration docs must describe provider data flow and secret handling.
