# Task Breakdown

## Goal

Track concrete implementation tasks per milestone.

## M0 — Documentation baseline ✅

- Initialize repository and SDLC documentation.
- Define configuration contract and `.env.example`.

## M1 — Project scaffolding ✅

- Create backend FastAPI scaffold and health check.
- Create frontend Next.js scaffold and research workspace.
- Create Docker Compose for frontend / backend / Postgres.
- Define database schema and migrations (text-embedding placeholder).
- Implement controlled filing ingestion, chunking, retrieval, citation formatting.
- Implement Q&A and risk comparison endpoints with tests.

## M2 — Chat agent ✅

- Implement planner abstraction with fake-planner test seam.
- Implement tool registry, memory store, technical trace, answer writer, verifier.
- Implement `POST /chat` and route-level tests.
- Implement chat-first frontend workspace consuming `/chat`.

## M3 — UI redesign (Superhumon reskin) ⏳

- **M3-T1** Replace `frontend/app/globals.css` with Superhumon tokens: indigo `#1b1938`, ink `#292827`, canvas-soft `#fafaf8`, hairline `#e8e4dd`, pale-violet `#c9b4fa`, teal-deep `#0e3030`. Define CSS custom properties for colors, radii, and spacing. Load Inter Variable from Google Fonts.
- **M3-T2** Rewrite `frontend/components/research-workspace.tsx` to the three-region shell (260px indigo left rail, flexible white center with sticky composer, 360px off-white right rail with hairline left border).
- **M3-T3** Reskin `chat-thread.tsx`: implement `chat-turn-user` and `chat-turn-assistant` per `DESIGN.md`. Add citation chip rendering.
- **M3-T4** Reskin `answer-panel.tsx` / `comparison-table.tsx` as embedded `card-mini-result` components rendered inside an assistant turn.
- **M3-T5** Reskin `technical-trace-panel.tsx`: `trace-step-card` list with status dot, name, success pill, duration, JSON preview.
- **M3-T6** Reskin `memory-panel.tsx`: `memory-row` pattern with label + value + optional ticker chip.
- **M3-T7** Add a left-rail component with wordmark, "+ New Conversation" pill, RECENT list of in-session conversations, user chip.
- **M3-T8** Update `docs/09_testing/06_manual_verification_checklist.md` with a chat-workspace walkthrough and a "no Apple-parchment colors remaining" check.
- **M3-T9** Run `npm run build` in `frontend/`; verify zero TypeScript errors and zero unused-style warnings.
- **M3-T10** Log the milestone in `docs/08_implementation/03_implementation_log.md` and `docs/11_maintenance/06_change_log.md`.

## M4 — Evaluation & demo polish ⏳

- Build golden test set against the chat agent.
- Capture demo screenshots with the reskinned UI.
- Finalize README and demo script.
- Optional: live Azure OpenAI planner verification with credentials.

## Key Decisions

- M3 is frontend-only — no backend or `/chat` contract changes.

## Assumptions

- The existing component file structure (`research-workspace.tsx`, `chat-thread.tsx`, etc.) stays. Tasks reskin in place rather than restructure.

## Risks

- The current `globals.css` mixes parchment and chat-era tokens; a clean replacement is safer than incremental edits.

## Impact On Later Stages

- M4 demo and screenshots block on M3 completion.
