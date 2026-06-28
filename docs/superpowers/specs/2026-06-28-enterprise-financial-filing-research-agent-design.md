# Enterprise Financial Filing Research Agent Design

## Primary Audience

This spec is for an engineering reviewer or maintainer who needs to understand the approved MVP before implementation planning.

## Goal

Build a resume-ready AI research agent for SEC financial filings. The MVP should look polished in a demo while using production-style architecture and documentation.

## Approved Direction

The project will use a portfolio MVP with production-style architecture. It will focus on two workflows:

1. Single-company filing Q&A with citations.
2. Year-over-year risk factor comparison for the same company.

Advanced features such as multi-company comparison, hybrid search, reranking, evaluation dashboards, feedback collection, and cloud CI/CD are future milestones.

## Architecture

The system will be a Dockerized full-stack app:

| Layer | Choice | Responsibility |
| --- | --- | --- |
| Frontend | React/Next.js | Research workspace, filing selection, Q&A, citations, comparison table, query history. |
| Backend | Python FastAPI | APIs for filings, ingestion, Q&A, comparison, and logs. |
| AI workflow | Backend services | Query planning, retrieval, prompt construction, answer generation, citations, comparison synthesis. |
| Data layer | Postgres | Companies, filings, sections, chunks, embeddings, queries, retrieval logs, evaluations. |
| Model provider | Azure OpenAI-compatible API | Chat completions and embeddings through environment-driven configuration. |
| Runtime | Docker Compose | Local frontend, backend, and database services. |

Business and AI workflow logic belongs in backend services, not route handlers or frontend code.

## Core Workflows

### Filing Ingestion

The system stores company and filing metadata, parses filing text, detects sections, splits content into section-aware chunks, generates embeddings, and stores chunk metadata. Important metadata includes ticker, filing type, fiscal year, filing date, accession number, section name, and source URL.

The first milestone may use controlled filings instead of full SEC-scale ingestion.

### Citation-Grounded Q&A

The backend receives a ticker, filing, and question. It retrieves relevant chunks, builds a constrained prompt, generates an answer from retrieved evidence only, formats citations, records query metadata, and returns answer text, citations, confidence, and limitations.

If evidence is weak or missing, the system must say so instead of inventing an answer.

### Year-Over-Year Risk Comparison

The backend receives one ticker and two filings. It retrieves risk-factor chunks from both filings, groups evidence into themes, compares themes, and returns a structured table of added, removed, changed, and unchanged risks when supported by evidence. Each theme includes citations.

## MVP Acceptance Criteria

- A reviewer can run the app with Docker Compose.
- The demo includes at least one company with two comparable filings.
- Q&A answers include citations tied to filing chunks or sections.
- Unsupported questions return clear limitations.
- Year-over-year comparison returns structured risk themes with evidence.
- Query logs capture prompt inputs or references, retrieved chunks, model configuration, latency, and token or cost metadata when available.
- The repository includes architecture docs, setup docs, test strategy, and later demo screenshots.

## Testing Approach

- Unit tests for chunking, metadata parsing, citation formatting, and comparison result shaping.
- API tests for ingestion, filing listing, Q&A, and comparison endpoints.
- Mocked provider tests for Azure OpenAI-compatible chat and embedding clients.
- A small golden test set with known filing questions and expected supporting evidence.
- Manual verification checklist for interview demo readiness.

## Risks And Mitigations

| Risk | Mitigation |
| --- | --- |
| SEC filing parsing is messy. | Start with controlled filings and document parser limitations. |
| Citation quality is weak. | Prioritize retrieval, chunk metadata, and citation formatting before extra UI features. |
| Azure OpenAI credentials may be unavailable. | Document required env vars and plan mocked or sample outputs for limited review. |
| Scope expands too quickly. | Keep multi-company comparison, dashboards, and cloud deployment as future milestones. |

## Open Questions

- Which company and filing years should be used for the first demo dataset?
- Should the first ingestion path use SEC HTML, prepared text, or both?
- Which Azure OpenAI embedding deployment and vector dimension will be used?

## Next Step

After this spec is reviewed, create an implementation plan that sequences documentation completion, scaffolding, database design, ingestion, retrieval, Q&A, comparison, tests, and demo polish.
