# Enterprise Financial Filing Research Agent

This project is a portfolio-grade AI research assistant for public company filings. The MVP supports citation-grounded filing Q&A and year-over-year risk factor comparison for controlled sample filings.

## Stack

- FastAPI backend
- Next.js frontend
- Postgres database
- Docker Compose local runtime
- Azure OpenAI-compatible chat and embedding configuration

## Local Setup

1. Copy `.env.example` to `.env`.
2. Replace the Azure OpenAI example values in `.env` with local or real values.
3. Run `docker compose up --build`.
4. Open `http://localhost:3000`.

### Services

- Frontend: `http://localhost:3000`
- Backend health: `http://localhost:8000/health`
- Postgres: `localhost:5432`

## Documentation

Project documents live in `docs/`. The approved MVP design is in `docs/superpowers/specs/2026-06-28-enterprise-financial-filing-research-agent-design.md`.
