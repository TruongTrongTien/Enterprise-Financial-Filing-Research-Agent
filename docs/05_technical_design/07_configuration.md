# Configuration

## Goal

Define configuration contracts for local setup.

## Environment Variables

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | Backend connection string for Postgres. |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-compatible endpoint. |
| `AZURE_OPENAI_API_KEY` | Provider API key. |
| `AZURE_OPENAI_API_VERSION` | API version for provider requests. |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | Chat model deployment name. |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Embedding model deployment name. |
| `APP_ENV` | Local, test, or production-like runtime flag. |

## Key Decisions

- Azure OpenAI-compatible API is the default provider target.
- Secrets must not be committed.

## Assumptions

- Example env files will use placeholder values.

## Risks

- Provider API versions can change and should be documented with exact values used during implementation.

## Impact On Later Stages

Setup docs and Docker Compose must reference the same variable names.
