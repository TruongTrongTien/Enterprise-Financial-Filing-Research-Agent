# Milestones

## Goal

Define staged delivery.

## Status Legend

- ✅ Complete · 🟡 In progress · ⏳ Planned

## Milestones

1. ✅ **M0 — Documentation & architecture baseline.** SDLC docs, ADRs, MVP scope and stack confirmed.
2. ✅ **M1 — Project scaffolding & local runtime.** Backend FastAPI, frontend Next.js, Docker Compose, Postgres schema and ingestion of controlled filings, retrieval and citation formatting, Q&A and comparison endpoints, frontend research workspace.
3. ✅ **M2 — Chat-first agent.** Planner abstraction, tool registry, memory, technical trace, answer writer, verifier, `POST /chat` endpoint, chat-first frontend workspace, 29 backend tests passing.
4. ✅ **M3 — Frontend reskin to Superhumon (UI redesign).** Reskin the existing chat workspace against the `DESIGN.md` Application Surfaces section: indigo left rail, white center, off-white right rail, Inter Variable, hairline borders, no shadows, no Apple-parchment colors. Drives `frontend/app/globals.css` and the chat-related components.
5. ✅ **M4 — Evaluation & demo polish.** Golden test set (3 automated golden pytests against AAPL fixtures), manual verification checklist, demo script, README refresh. Iterated on the chat workspace: collapsible left and right rails, real (lazily-created) in-session conversation history, conversation id display with copy-to-clipboard, expandable trace step cards with full Input/Output JSON, Trace/Memory tabs, Anonymous user state, hydration-safe state model.

## Deferred (post-MVP)

- Standalone risk comparison report screen.
- Query history persistence across reloads.
- Filing picker / discovery endpoint.
- Settings, admin ingestion dashboard, evaluation dashboard.

## Key Decisions

- M3 is a UI reskin, not a redesign of the chat contract. The `POST /chat` shape and the React component boundaries stay the same.
- M3 must be reachable inside a single sprint; no new backend endpoints.

## Assumptions

- Stitch v2 (`projects/14320078197383773895`, screen `b5372291921645d788bb0c9d2f9ec7f1`) is the canonical visual reference for M3.

## Risks

- Partial CSS edits can produce a mixed-style page. M3 must replace `globals.css` wholesale rather than patch it.

## Impact On Later Stages

- M4 demo screenshots depend on M3 being complete and verified.
- Implementation log should record M3 completion with files changed, tests/checks run, and any documented deviations.
