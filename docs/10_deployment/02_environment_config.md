# Environment Config

## Goal

Document runtime configuration needs.

## Required Configuration

- APP_ENV for local execution mode.
- Database connection string.
- Azure OpenAI-compatible endpoint.
- Azure OpenAI-compatible API key.
- Azure OpenAI API version.
- Chat deployment name.
- Embedding deployment name.
- `README.md` will explain how to copy `.env.example` to `.env` for local setup.
- `.env.example` will contain the non-secret local contract for backend, frontend, and Docker Compose tasks.

## Key Decisions

- Use environment variables for all provider configuration.
- Do not commit secrets.
- Keep the example environment file aligned with the implementation plan.

## Assumptions

- `.env.example` is the canonical example for local setup.

## Risks

- Missing or wrong deployment names can cause runtime failures.

## Impact On Later Stages

Setup docs must include configuration validation steps.
