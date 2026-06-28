# Edge Cases

## Goal

Document expected handling for difficult inputs.

## Cases

- Unknown ticker: return a clear not-found response.
- Filing not ingested: tell the user which filings are available.
- Question outside retrieved evidence: state that evidence is insufficient.
- Two comparison filings from different tickers: reject the request.
- Missing risk factor section: state that comparison cannot be completed reliably.
- Empty or very short filing chunks: skip or flag during ingestion.
- Azure OpenAI request failure: return a user-safe error and log the failure.
- Embedding dimension mismatch: fail ingestion with a configuration error.

## Key Decisions

- Edge cases should produce explicit responses, not silent fallbacks.

## Assumptions

- Backend validation can catch most invalid comparison inputs.

## Risks

- Some filing sections may be named inconsistently.

## Impact On Later Stages

API contracts and tests must include invalid input cases.
