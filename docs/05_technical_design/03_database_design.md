# Database Design

## Goal

Define initial database entities.

## Planned Tables

| Table | Purpose |
| --- | --- |
| companies | Ticker and company metadata. |
| filings | Filing metadata and ingestion status. |
| document_chunks | Chunk text, section name, ordering, and embedding-ready payload. |
| query_logs | User query metadata, response payload, and latency. |

## Key Decisions

- Store chunks and query records as inspectable tables in the MVP.
- Keep chunk embedding storage compatible with a later pgvector migration.
- The initial ORM layer focuses on `companies`, `filings`, `document_chunks`, and `query_logs`.

## Assumptions

- Exact embedding dimension will follow the Azure OpenAI embedding deployment.

## Risks

- Embedding schema may need migration if model choice changes.

## Impact On Later Stages

Configuration docs must record embedding model and vector dimension.
