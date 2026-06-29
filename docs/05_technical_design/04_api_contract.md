# API Contract

## Goal

Define initial API surfaces.

## Planned Endpoints

| Endpoint | Purpose |
| --- | --- |
| `GET /health` | Check backend health. |
| `GET /companies` | Planned: list available companies after repository and route wiring is added. |
| `GET /companies/{ticker}/filings` | Planned: list ingested filings for a ticker after repository and route wiring is added. |
| `POST /filings/ingest` | Planned: ingest controlled filing data after persistence route wiring is added. |
| `POST /questions` | Temporary foundation route for question submission. |
| `POST /comparisons/risk-factors` | Compare risk factors across two filings. |
| `GET /queries` | Planned: list recent query history after query logging and route wiring are added. |

## Response Requirements

- Current `POST /questions` responses include `answer`, `citations`, `confidence`, and `limitations`.
- Current `POST /questions` is intentionally temporary: it calls the fallback Q&A service without retrieval or database wiring, so it currently returns an insufficient-evidence response instead of cited filing answers.
- Query ID and query history are planned for a later milestone and are not part of the current foundation response contract.
- Comparison responses include structured themes, classifications, citations, and limitations.
- The current `POST /comparisons/risk-factors` route is a temporary contract that returns a limitation until filing retrieval is connected in a later task.
- Error responses include a clear message and machine-readable code.

## Key Decisions

- REST endpoints are sufficient for the MVP.

## Assumptions

- Streaming can be added later if needed.

## Risks

- Temporary foundation routes can be mistaken for fully wired MVP behavior unless the deferred pieces stay explicitly documented.

## Impact On Later Stages

API tests should verify success and error response shapes.


## POST /chat

Request fields: `conversation_id` and `message`.

Response fields: `conversation_id`, `assistant_message`, `citations`, `verification`, `technical_trace`, `memory`, and `limitations`.
