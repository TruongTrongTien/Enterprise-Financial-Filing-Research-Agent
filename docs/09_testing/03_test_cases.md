# Test Cases

## Goal

Capture initial test cases.

## Initial Cases

- Chunking preserves ticker, filing type, fiscal year, section name, and source URL.
- Empty question is rejected.
- Unknown ticker returns not found.
- Current Q&A route response includes answer, citations, confidence, and limitations.
- Query ID is deferred until query logging is connected to API responses.
- Insufficient evidence returns a limitation.
- Comparison rejects filings from different tickers.
- Comparison response includes theme, classification, summary, and citations.
- Provider failure returns a safe error and logs failure.

## Key Decisions

- Test cases start from requirements and edge cases.

## Assumptions

- Exact fixtures will be created during implementation.

## Risks

- Real filing examples may reveal additional edge cases.

## Impact On Later Stages

This file should be updated as fixtures and API contracts become concrete.
