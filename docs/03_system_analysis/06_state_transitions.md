# State Transitions

## Goal

Define important lifecycle states.

## Filing States

| State | Meaning |
| --- | --- |
| received | Filing metadata or source is known. |
| parsed | Text and sections were extracted. |
| chunked | Search chunks were created. |
| embedded | Embeddings were generated. |
| ready | Filing can be used for Q&A and comparison. |
| failed | Ingestion failed with a recorded error. |

## Query States

| State | Meaning |
| --- | --- |
| received | API accepted the request. |
| retrieved | Relevant evidence was found or retrieval completed. |
| generated | Model returned an answer. |
| logged | Query metadata was stored. |
| failed | Request failed with an error. |

## Key Decisions

- Ready state requires chunks and embeddings.

## Assumptions

- State tracking can be simple for the MVP.

## Risks

- Missing state visibility can make ingestion failures hard to debug.

## Impact On Later Stages

Database design should include status and error fields for filings and queries.
