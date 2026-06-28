# Module Plan

## Goal

Plan modules for implementation.

## Backend Modules

- `api`: FastAPI route definitions.
- `core`: configuration, logging, and shared errors.
- `services`: ingestion, retrieval, Q&A, comparison, evaluation.
- `repositories`: database persistence.
- `providers`: Azure OpenAI-compatible clients.
- `schemas`: request and response models.

## Frontend Modules

- `components`: reusable UI pieces.
- `app`: routes and page composition.
- `lib`: API client and shared types.

## Key Decisions

- AI services should be independently testable.

## Assumptions

- Exact paths may adjust to framework conventions.

## Risks

- Shared types between frontend and backend may drift.

## Impact On Later Stages

API contract tests should protect frontend/backend alignment.
