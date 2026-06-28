# Known Issues

## Goal

Track known limitations and unresolved issues.

## Current Issues

- Azure OpenAI live provider calls are not wired into the deterministic MVP services yet.
- Retrieval is lexical in the foundation milestone and must be upgraded to embeddings before production use.
- `POST /questions` is a temporary no-retrieval route and currently returns the insufficient-evidence fallback until retrieval and database wiring are added.
- Controlled sample filings are small and intended for workflow verification only.
- Docker runtime verification is blocked in this environment because the Docker daemon pipe is unavailable.

## Key Decisions

- Known issues should be explicit instead of hidden in implementation notes.

## Assumptions

- These issues will be resolved across planned milestones or documented as accepted constraints.

## Risks

- Unresolved provider configuration can block live demo testing.
- Temporary API contracts can be mistaken for complete MVP behaviors if frontend or demo expectations move ahead of backend wiring.
- Docker daemon access can vary across developer machines and CI agents.

## Impact On Later Stages

Update this file when issues are fixed or new limitations are found.
