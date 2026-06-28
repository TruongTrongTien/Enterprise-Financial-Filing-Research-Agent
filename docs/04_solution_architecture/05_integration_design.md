# Integration Design

## Goal

Define system integrations.

## Integrations

| Integration | Purpose |
| --- | --- |
| Frontend to Backend | REST API calls for filings, Q&A, comparison, and history. |
| Backend to Postgres | Store metadata, chunks, embeddings, and query logs. |
| Backend to Azure OpenAI-compatible API | Generate embeddings and answers. |
| Ingestion to filing source | Load controlled public filing data. |

## Key Decisions

- REST is sufficient for the MVP.
- Streaming responses are not required in the first milestone.

## Assumptions

- Provider SDK or HTTP client will support Azure OpenAI-compatible configuration.

## Risks

- Provider API versions may differ by deployment.

## Impact On Later Stages

Configuration and API contract docs must include provider settings and error behavior.
