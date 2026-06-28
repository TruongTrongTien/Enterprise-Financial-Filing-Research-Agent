# Observability

## Goal

Define what the MVP should log and measure.

## Logged Data

- Query ID and request type.
- Ticker and filing IDs.
- Retrieved chunk IDs and scores.
- Model provider configuration names without secrets.
- Latency.
- Token usage when available.
- Estimated cost when available.
- Error type and message for failures.

## Key Decisions

- Query logs support debugging and evaluation.

## Assumptions

- Logs can start in Postgres and application logs.

## Risks

- Logging full prompts may expose large or sensitive text in future hosted versions.

## Impact On Later Stages

Security design should revisit prompt logging before public deployment.
