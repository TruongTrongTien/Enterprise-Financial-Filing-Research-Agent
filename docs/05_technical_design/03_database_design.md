# Database Design

## Goal

Define initial database entities.

## Planned Tables

| Table | Purpose |
| --- | --- |
| companies | Ticker and company metadata. |
| filings | Filing metadata and ingestion status. |
| filing_sections | Section names and offsets when available. |
| document_chunks | Chunk text and metadata. |
| chunk_embeddings | Embedding vectors or vector-ready storage. |
| queries | User query metadata and status. |
| query_retrievals | Retrieved chunk references and scores. |
| answers | Generated answer text and response metadata. |
| evaluations | Manual or automated quality records. |

## Key Decisions

- Store chunks and citations as inspectable records.
- Keep schema compatible with pgvector.

## Assumptions

- Exact embedding dimension will follow the Azure OpenAI embedding deployment.

## Risks

- Embedding schema may need migration if model choice changes.

## Impact On Later Stages

Configuration docs must record embedding model and vector dimension.
