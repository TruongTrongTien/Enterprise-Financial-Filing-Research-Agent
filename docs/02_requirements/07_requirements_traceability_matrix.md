# Requirements Traceability Matrix

## Goal

Map requirements to planned design and verification artifacts.

| Requirement | Design Area | Verification |
| --- | --- | --- |
| FR-001 | Database design | Metadata tests and API listing tests |
| FR-002 | Ingestion workflow | Ingestion tests |
| FR-003 | Chunking service | Unit tests |
| FR-004 | Embedding service | Integration or mocked provider tests |
| FR-005 | Q&A service | API tests and golden questions |
| FR-006 | Citation formatter | Unit tests and manual review |
| FR-007 | Comparison service | API tests |
| FR-008 | Comparison result schema | Unit tests and manual review |
| FR-009 | Observability | Query log tests |
| FR-010 | Deployment view | Docker Compose verification |
| NFR-001 | Backend design | Code review |
| NFR-002 | Configuration | Environment config tests |
| NFR-003 | Deployment docs | Local setup verification |
| NFR-004 | Prompt and retrieval design | Golden question review |
| NFR-005 | File structure | Code review |
| NFR-006 | Observability design | Log inspection |
| NFR-007 | Test strategy | Test suite execution |

## Key Decisions

- Traceability will be updated as implementation files are created.

## Assumptions

- Some verification remains manual until the MVP has stable sample data.

## Risks

- Traceability can become stale if implementation changes without documentation updates.

## Impact On Later Stages

Implementation logs must reference requirement IDs when possible.
