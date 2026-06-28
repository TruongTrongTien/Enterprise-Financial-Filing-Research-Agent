# Form Fields

## Goal

Define user inputs for MVP forms.

## Q&A Fields

| Field | Type | Required |
| --- | --- | --- |
| Ticker | Select or text input | Yes |
| Filing | Select | Yes |
| Question | Text area | Yes |

## Comparison Fields

| Field | Type | Required |
| --- | --- | --- |
| Ticker | Select or text input | Yes |
| Base filing | Select | Yes |
| Comparison filing | Select | Yes |

## Key Decisions

- Prefer selectors for ingested filings to reduce invalid requests.

## Assumptions

- Controlled demo data makes selectors practical.

## Risks

- Free-text ticker search can be added later if data coverage grows.

## Impact On Later Stages

API error handling still needs to support invalid IDs.
