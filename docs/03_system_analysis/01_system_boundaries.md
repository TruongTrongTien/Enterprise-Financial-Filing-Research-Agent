# System Boundaries

## Goal

Clarify what the system owns.

## In Boundary

- Filing metadata and parsed chunks.
- Embedding generation requests.
- Retrieval, prompt construction, answer generation, and citation formatting.
- Query logs and evaluation records.
- Demo UI and local Docker runtime.

## Out Of Boundary

- Official investment advice.
- Full SEC monitoring.
- User account management.
- Production cloud operations.
- Paid data provider integrations.

## Key Decisions

- The system is a research assistant, not an investment recommendation engine.

## Assumptions

- Users understand that filings are source documents, not real-time market data.

## Risks

- Product copy must avoid implying financial advice.

## Impact On Later Stages

UI and README should describe the tool as filing research and evidence analysis.
