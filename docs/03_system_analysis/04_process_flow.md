# Process Flow

## Goal

Describe major system processes.

## Filing Ingestion Flow

1. Receive filing source.
2. Extract metadata.
3. Parse clean text.
4. Detect sections.
5. Create chunks.
6. Generate embeddings.
7. Store filing, chunks, and embeddings.

## Q&A Flow

1. Receive ticker, filing, and question.
2. Retrieve relevant chunks.
3. Generate evidence-bound answer.
4. Format citations.
5. Log query metadata.
6. Return response.

## Comparison Flow

1. Receive ticker and two filings.
2. Retrieve risk-factor chunks.
3. Group evidence into themes.
4. Compare themes.
5. Generate structured result with citations.
6. Log query metadata.

## Key Decisions

- Retrieval and generation are backend responsibilities.

## Assumptions

- Comparison is initially limited to risk factors.

## Risks

- Theme grouping may need refinement after sample filing tests.

## Impact On Later Stages

Technical design must define service interfaces for each flow.
