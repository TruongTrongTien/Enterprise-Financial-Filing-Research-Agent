# Functional Requirements

## Goal

Define what the MVP must do.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-001 | The system shall store company and filing metadata. |
| FR-002 | The system shall ingest controlled 10-K and 10-Q filing text. |
| FR-003 | The system shall split filings into section-aware chunks. |
| FR-004 | The system shall generate and store embeddings for filing chunks. |
| FR-005 | The system shall answer user questions about a selected filing. |
| FR-006 | The system shall return citations for answer claims based on retrieved chunks. |
| FR-007 | The system shall compare risk factors across two filings for the same ticker. |
| FR-008 | The system shall classify comparison results as added, removed, changed, or unchanged when supported. |
| FR-009 | The system shall log query inputs, retrieved chunks, model configuration, latency, and token or cost metadata when available. |
| FR-010 | The system shall run locally through Docker Compose. |
| FR-011 | The system shall provide a chat-first analyst endpoint for filing research requests. |
| FR-012 | The system shall let an LLM planner choose from registered filing tools. |
| FR-013 | The system shall persist chat messages and structured research context. |
| FR-014 | The system shall return a technical trace for planner, tool, writer, verifier, and memory steps. |
| FR-015 | The system shall verify whether final answers have citation support. |

## Key Decisions

- Requirements target the MVP only.

## Assumptions

- Advanced features will be tracked as future improvements, not hidden requirements.

## Risks

- Requirements may grow if future features are mixed into MVP implementation.

## Impact On Later Stages

Acceptance criteria and tests must map back to these IDs.
