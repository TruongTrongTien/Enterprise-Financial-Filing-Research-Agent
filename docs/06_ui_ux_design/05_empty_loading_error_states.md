# Empty, Loading, And Error States

## Goal

Define expected UI states.

## States

- Empty companies: tell the user no filings are ingested yet.
- Empty filings: tell the user the ticker has no available filings.
- Loading answer: show progress and prevent duplicate submission.
- Loading comparison: show progress and prevent duplicate submission.
- Insufficient evidence: display the limitation returned by the backend.
- Provider error: show a concise message and suggest checking configuration.
- Validation error: show the field or selection that needs correction.

## Key Decisions

- Insufficient evidence should appear as a normal analytical outcome.

## Assumptions

- Backend returns structured error codes.

## Risks

- Vague loading or error states can make the app feel unreliable.

## Impact On Later Stages

Frontend implementation should model states explicitly.
