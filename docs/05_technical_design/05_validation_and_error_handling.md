# Validation And Error Handling

## Goal

Define expected validation and failure behavior.

## Validation

- Ticker is required and normalized to uppercase.
- Filing IDs must exist before Q&A or comparison.
- Comparison filings must belong to the same ticker.
- Question text must be non-empty.
- Provider configuration must be validated on startup or first provider call.

## Error Handling

- Not found errors return clear available options when possible.
- Provider failures are logged and returned as safe API errors.
- Insufficient evidence returns a limitation rather than unsupported analysis.
- Ingestion failures record filing status and error detail.

## Key Decisions

- Insufficient evidence is a valid response state, not a system failure.

## Assumptions

- FastAPI validation models will enforce request shape.

## Risks

- Unclear errors can make local setup frustrating.

## Impact On Later Stages

Tests must cover validation failures and insufficient evidence behavior.
