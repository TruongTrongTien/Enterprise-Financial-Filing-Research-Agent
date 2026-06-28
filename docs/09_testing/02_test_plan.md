# Test Plan

## Goal

Plan test coverage by milestone.

## Plan

| Milestone | Tests |
| --- | --- |
| Scaffolding | Health check tests and container startup verification. |
| Ingestion | Parser, chunking, metadata, and failure tests. |
| Retrieval | Embedding client mock tests and retrieval ranking checks. |
| Q&A | API response shape, citation formatting, insufficient evidence. |
| Comparison | Same-ticker validation, result classification, citation support. |
| Demo polish | Manual checklist and golden question review. |

## Key Decisions

- Provider-dependent tests should not block local unit tests.

## Assumptions

- Test tooling will be selected during scaffolding.

## Risks

- Docker verification can be slow if services are not optimized.

## Impact On Later Stages

CI/CD planning should run fast tests first.
