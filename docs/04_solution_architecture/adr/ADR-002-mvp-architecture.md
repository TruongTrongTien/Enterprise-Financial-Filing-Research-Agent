# ADR-002: Portfolio MVP With Production-Style Architecture

## Status

Accepted

## Context

The project should strengthen an AI Engineer resume. The initial idea includes many valuable features, but building all of them at once would create delivery risk.

## Decision

Build a portfolio MVP with production-style architecture. The MVP will focus on citation-grounded filing Q&A and year-over-year risk comparison using FastAPI, Next.js, Postgres, Docker, and Azure OpenAI-compatible configuration.

## Consequences

- The project remains finishable and demo-ready.
- The architecture still shows production thinking.
- Advanced features move to documented future milestones.
- The first implementation must prioritize evidence quality over breadth.

## Alternatives Considered

- Q&A-only MVP: faster, but less distinctive.
- Research-heavy RAG system: strong technically, but less visual for demos.
- Enterprise app prototype: visually rich, but too broad before the AI core is reliable.
