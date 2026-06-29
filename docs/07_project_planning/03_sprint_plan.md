# Sprint Plan

## Goal

Define practical sprint sequencing.

## Sprint 1 ✅ — Foundations

- SDLC docs, ADR baseline, implementation plan.
- Backend FastAPI scaffold, frontend Next.js scaffold, Docker Compose.
- Health checks, baseline tests.

## Sprint 2 ✅ — Backend MVP

- Database schema, controlled filing ingestion, chunking.
- Retrieval, citation formatting.
- Q&A and risk comparison endpoints with tests.

## Sprint 3 ✅ — Chat agent

- Planner abstraction, tool registry, memory, trace, answer writer, verifier.
- `POST /chat` endpoint.
- Chat-first frontend workspace consuming `/chat`.

## Sprint 4 ⏳ — UI redesign (M3)

- Replace `frontend/app/globals.css` with Superhumon tokens (indigo, ink, canvas-soft, hairline, pale violet, teal-deep).
- Load Inter Variable from Google Fonts; remove SF Pro stack and Apple-parchment colors.
- Reskin `research-workspace.tsx` to the three-region layout (left rail / center / right rail).
- Reskin `chat-thread.tsx`, `answer-panel.tsx`, `comparison-table.tsx`, `technical-trace-panel.tsx`, `memory-panel.tsx` against the Application Surfaces component names in `DESIGN.md`.
- Verify with `npm run build` and a manual three-region walkthrough.

## Sprint 5 ⏳ — Evaluation & demo polish (M4)

- Golden test set against the chat agent.
- Demo script and screenshots using the reskinned UI.
- Final README polish, optional Azure OpenAI live verification when credentials are available.

## Key Decisions

- Sprint boundaries match milestones to keep the change log readable.

## Assumptions

- Sprint length is flexible for a personal project.

## Risks

- Bundling backend and frontend changes in one sprint risks merge conflicts; M3 is intentionally frontend-only.

## Impact On Later Stages

- Task breakdown (`04_task_breakdown.md`) tracks the individual steps inside each sprint.
