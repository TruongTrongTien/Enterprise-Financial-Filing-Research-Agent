# Backend Design

## Goal

Define backend responsibilities before implementation.

## Design

The backend will be a FastAPI service with thin routers and testable application services.

## Planned Modules

- API routers: health, filings, questions, comparisons, query history.
- Services: ingestion, parsing, chunking, embedding, retrieval, answer generation, comparison, logging.
- Repositories: company, filing, chunk, query, evaluation.
- Provider clients: Azure OpenAI-compatible chat and embeddings.

## Key Decisions

- Route handlers validate and delegate.
- Services own business and AI workflow logic.
- Repositories own database access.

## Assumptions

- Python is the primary AI engineering language for the project.

## Risks

- Provider-specific code can leak into business services without an abstraction.

## Impact On Later Stages

Implementation planning must define package names and service interfaces.


## Milestone 2 Backend Agent Design

`POST /chat` delegates to `AgentOrchestrator`. The orchestrator loads conversation memory, calls the configured planner, executes registered filing tools, writes a final answer, verifies citation support, persists messages and memory, and returns the technical trace.
