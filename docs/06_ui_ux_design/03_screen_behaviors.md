# Screen Behaviors

## Goal

Define how MVP screens respond to user actions.

## Behaviors

- Ticker selection loads available filings.
- Filing selection enables the Q&A form.
- Submit question shows loading state, then answer or error.
- Comparison requires two filings for the same ticker.
- Citation selection highlights or displays source chunk details.
- Query history allows reopening recent results when available.

## Key Decisions

- Citations must be visible beside the generated result.

## Assumptions

- The first UI can use backend API responses without client-side persistence.

## Risks

- Citation UX may need iteration after real data is available.

## Impact On Later Stages

Frontend tests should cover disabled states and result rendering.
