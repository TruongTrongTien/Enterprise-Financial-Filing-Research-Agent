# Non-Functional Requirements

## Goal

Define quality attributes for the MVP.

## Requirements

| ID | Requirement |
| --- | --- |
| NFR-001 | The backend shall keep route handlers thin and place business logic in services. |
| NFR-002 | The system shall use environment variables for Azure OpenAI-compatible settings. |
| NFR-003 | The app shall be runnable locally with documented Docker Compose commands. |
| NFR-004 | The system shall avoid unsupported answer generation when evidence is weak. |
| NFR-005 | The codebase shall separate UI, API, AI workflow, data access, and infrastructure concerns. |
| NFR-006 | The system shall log enough metadata to support debugging and evaluation. |
| NFR-007 | Tests shall cover core parsing, retrieval result shaping, citation formatting, and API behavior. |

## Key Decisions

- Trustworthiness and maintainability are first-class quality requirements.

## Assumptions

- Production hardening will happen after the portfolio MVP.

## Risks

- Without strong boundaries, AI workflow code can become hard to test.

## Impact On Later Stages

Architecture and technical design must define module boundaries before implementation.
