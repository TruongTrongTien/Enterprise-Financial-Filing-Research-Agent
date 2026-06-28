# System Context

## Goal

Show how the system interacts with users and external systems.

## Context

| External Actor Or System | Interaction |
| --- | --- |
| Demo user | Uses the web UI for Q&A and comparisons. |
| Maintainer | Runs ingestion, tests, Docker Compose, and documentation updates. |
| Azure OpenAI-compatible API | Provides chat completions and embeddings. |
| Filing source | Provides public company filing content. |

## Key Decisions

- The MVP does not require live SEC search for every company.
- Provider configuration is externalized.

## Assumptions

- Filing source data can be prepared or ingested in a controlled way.

## Risks

- External provider outages or credentials can block live generation.

## Impact On Later Stages

Implementation should plan provider abstraction and sample data paths.
