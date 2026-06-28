# Known Issues

## Goal

Track known limitations and unresolved issues.

## Current Issues

- Azure OpenAI live provider calls are not wired into the deterministic MVP services yet.
- Retrieval is lexical in the foundation milestone and must be upgraded to embeddings before production use.
- Controlled sample filings are small and intended for workflow verification only.
- Docker runtime verification is blocked in this environment because the Docker daemon pipe is unavailable.

## Key Decisions

- Known issues should be explicit instead of hidden in implementation notes.

## Assumptions

- These issues will be resolved across planned milestones or documented as accepted constraints.

## Risks

- Unresolved provider configuration can block live demo testing.
- Docker daemon access can vary across developer machines and CI agents.

## Impact On Later Stages

Update this file when issues are fixed or new limitations are found.
