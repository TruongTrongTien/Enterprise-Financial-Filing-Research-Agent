# Configuration

## Goal

Define configuration contracts for local setup.

## Environment Variables

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | Backend connection string for Postgres. |
| `CORS_ALLOWED_ORIGINS` | Comma-separated local frontend origins allowed to call the FastAPI API with credentials enabled. |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-compatible endpoint. |
| `AZURE_OPENAI_API_KEY` | Provider API key. |
| `AZURE_OPENAI_API_VERSION` | API version for provider requests. |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | Chat model deployment name. |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Embedding model deployment name. |
| `APP_ENV` | Local, test, or production-like runtime flag. |

## Key Decisions

- Azure OpenAI-compatible API is the default provider target.
- Secrets must not be committed.
- `Settings.database_url` defaults to an in-memory SQLite URL for local task bootstrap, but production and integration use Postgres through `DATABASE_URL`.
- `Settings.cors_allowed_origins` defaults to explicit local frontend origins so browser-based Next.js development works without allowing wildcard origins, methods, or headers.
- Provider settings remain environment-driven through `pydantic-settings`.

## Assumptions

- Example env files will use placeholder values.

## Risks

- Provider API versions can change and should be documented with exact values used during implementation.

## Impact On Later Stages

Setup docs and Docker Compose must reference the same variable names.
