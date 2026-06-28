# Risks, Assumptions, And Open Questions

## Goal

Track uncertainty before implementation.

## Assumptions

- Controlled filings are enough for the first demo.
- Azure OpenAI-compatible APIs provide chat and embeddings.
- Postgres can support initial metadata and chunk storage, with pgvector compatibility planned.

## Risks

- Filing HTML and text structure can be inconsistent.
- Retrieval may miss the most relevant risk sections.
- Azure OpenAI credentials may not be available to all reviewers.
- Cost and latency may vary by model and deployment.

## Open Questions

- Which initial company should be used for the first demo dataset?
- Should the first parser ingest SEC HTML directly or use prepared filing text?
- Which embedding dimension will be used by the configured Azure OpenAI deployment?

## Impact On Later Stages

Open questions should be resolved during technical design and implementation planning.
