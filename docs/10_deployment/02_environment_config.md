# Environment Config

## Goal

Document runtime configuration needs.

## Required Configuration

- Database connection string.
- Azure OpenAI-compatible endpoint.
- Azure OpenAI-compatible API key.
- Azure OpenAI API version.
- Chat deployment name.
- Embedding deployment name.

## Key Decisions

- Use environment variables for all provider configuration.
- Do not commit secrets.

## Assumptions

- `.env.example` will be added during scaffolding.

## Risks

- Missing or wrong deployment names can cause runtime failures.

## Impact On Later Stages

Setup docs must include configuration validation steps.
