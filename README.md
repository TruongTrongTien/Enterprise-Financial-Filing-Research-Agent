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
2. Replace Azure OpenAI example values in `.env`.
3. Run `docker compose up --build`.
4. Open `http://localhost:3000`.

## Documentation

Project documents live in `docs/`. The approved MVP design is in `docs/superpowers/specs/2026-06-28-enterprise-financial-filing-research-agent-design.md`.
