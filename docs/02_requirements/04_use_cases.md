# Use Cases

## Goal

Define the main product interactions.

## Use Case 1: Citation-Grounded Filing Q&A

1. User selects a ticker and filing.
2. User asks a business question.
3. Backend retrieves relevant chunks.
4. LLM generates an evidence-bound answer.
5. UI displays answer, citations, confidence, and limitations.

## Use Case 2: Year-Over-Year Risk Comparison

1. User selects one ticker and two filings.
2. Backend retrieves risk-factor chunks for both filings.
3. Backend groups and compares risk themes.
4. LLM synthesizes added, removed, and changed themes.
5. UI displays a structured comparison with citations.

## Use Case 3: Controlled Filing Ingestion

1. Maintainer provides filing source data.
2. Backend parses and chunks the filing.
3. Backend generates embeddings.
4. Backend stores filing, chunk, and embedding metadata.

## Key Decisions

- The MVP assumes filings are ingested before user-facing Q&A.

## Assumptions

- Ingestion may be triggered by a script or admin endpoint in the first milestone.

## Risks

- User-facing ingestion can expand UI scope too early.

## Impact On Later Stages

Technical design should clarify whether ingestion starts as CLI, API, or both.
