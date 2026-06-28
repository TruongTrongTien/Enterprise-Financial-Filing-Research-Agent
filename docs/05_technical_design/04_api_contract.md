# API Contract

## Goal

Define initial API surfaces.

## Planned Endpoints

| Endpoint | Purpose |
| --- | --- |
| `GET /health` | Check backend health. |
| `GET /companies` | List available companies. |
| `GET /companies/{ticker}/filings` | List ingested filings for a ticker. |
| `POST /filings/ingest` | Ingest controlled filing data. |
| `POST /questions` | Answer a question against a selected filing. |
| `POST /comparisons/risk-factors` | Compare risk factors across two filings. |
| `GET /queries` | List recent query history. |

## Response Requirements

- Q&A responses include answer text, citations, confidence, limitations, and query ID.
- Comparison responses include structured themes, classifications, citations, limitations, and query ID.
- Error responses include a clear message and machine-readable code.

## Key Decisions

- REST endpoints are sufficient for the MVP.

## Assumptions

- Streaming can be added later if needed.

## Risks

- API contracts may change after implementation planning.

## Impact On Later Stages

API tests should verify success and error response shapes.
