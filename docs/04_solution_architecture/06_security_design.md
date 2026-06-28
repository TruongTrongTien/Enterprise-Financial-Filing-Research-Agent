# Security Design

## Goal

Capture MVP security boundaries and non-goals.

## Security Requirements

- Store secrets only in environment variables or local ignored files.
- Do not commit API keys.
- Validate ticker, filing, and comparison inputs.
- Treat provider calls as external data transfer.
- Avoid presenting outputs as investment advice.

## Non-Goals For MVP

- User authentication.
- Role-based access control.
- Public internet hosting.
- Multi-tenant isolation.

## Key Decisions

- Local demo users are trusted.
- Hosted deployment security is a future milestone.

## Assumptions

- Public filing text is acceptable to send to the configured provider.

## Risks

- A future hosted version will need authentication, rate limits, and abuse controls.

## Impact On Later Stages

Deployment docs should warn against exposing the MVP publicly without additional controls.
