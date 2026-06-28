# Project Overview

## Goal

Build a resume-ready Enterprise Financial Filing Research Agent that answers questions about public company filings and compares year-over-year risk factors with grounded citations.

## Key Decisions

- Optimize the MVP for resume and demo impact with production-style architecture.
- Focus the first product milestone on single-company filing Q&A and year-over-year risk comparison.
- Use Python FastAPI, React/Next.js, Postgres, Docker, and Azure OpenAI-compatible configuration.
- Treat documentation as the source of truth before implementation.

## Assumptions

- The first demo can use a controlled set of filings instead of full SEC-scale ingestion.
- Azure OpenAI-compatible chat and embedding deployments will be configured through environment variables.
- Postgres is the system of record and should remain compatible with pgvector.

## Risks

- SEC filing formats vary and can make parsing fragile.
- Citation quality will determine whether the system feels trustworthy.
- Reviewers may not have Azure OpenAI credentials, so sample or mocked outputs should be planned.

## Impact On Later Stages

Architecture, technical design, tests, and implementation milestones must preserve the MVP boundary and avoid advanced features until the core workflows are reliable.
