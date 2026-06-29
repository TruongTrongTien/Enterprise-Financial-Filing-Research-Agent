# Form Fields

## Goal

Define user inputs for the MVP.

## Composer (the only form)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| Message | Multiline textarea | Yes | Placeholder example: "Ask about a filing… try: Compare risk factors for MSFT 2022 vs 2023". |

The user expresses ticker, filings, and intent in natural language inside the message. The agent's planner translates the message into tool calls. There are **no** ticker, filing, base/comparison dropdowns in the MVP UI.

## Key Decisions

- A single free-form composer replaces the earlier proposed ticker/filing/question form. Discovery (filing list endpoint, ticker picker) is deferred until ingestion coverage grows.

## Assumptions

- The seed prompt and sample questions in `docs/09_testing/03_test_cases.md` cover the realistic phrasings users will try in the MVP demo.

## Risks

- A user may phrase a question ambiguously enough that the planner picks the wrong tool. The Confidence pill and the Limitations list inside the assistant turn must communicate this honestly.

## Impact On Later Stages

- API error handling must surface invalid or unsupported ticker/filing references inside the assistant turn (not as a banner).
- A future filing picker can be added as a left-rail panel without changing the composer contract.
