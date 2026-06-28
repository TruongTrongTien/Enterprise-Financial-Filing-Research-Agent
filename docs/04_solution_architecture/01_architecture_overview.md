# Architecture Overview

## Goal

Define the high-level system architecture.

## Architecture

The system is a Dockerized full-stack application with a Next.js frontend, FastAPI backend, Postgres database, and Azure OpenAI-compatible model provider.

## Components

- Frontend: user workflow, result display, citations, and comparison tables.
- Backend API: request validation and route orchestration.
- Application services: ingestion, retrieval, Q&A, comparison, logging, and evaluation.
- Data layer: company, filing, chunk, embedding, query, and evaluation storage.
- Provider layer: Azure OpenAI-compatible chat and embedding clients.

## Key Decisions

- Backend services own AI workflow logic.
- Frontend does not construct prompts or run retrieval.
- Postgres remains compatible with pgvector.

## Assumptions

- Local Docker Compose is the first deployment target.

## Risks

- Mixing AI logic into routes would reduce testability.

## Impact On Later Stages

Technical design must define package boundaries and API contracts.
