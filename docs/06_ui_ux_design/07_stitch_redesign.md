# Stitch UI Redesign (v2)

## Goal

Re-do the MVP UI in a fresh Stitch project using the updated `DESIGN.md` (Superhumon — indigo navy / white / deep teal). The MVP is **chat-only**; the previous v1 project rendered the workspace as an all-white page, so we restarted in a clean project.

## Scope

The MVP UI is a single screen: the chat workspace. Q&A results, risk comparison, and recent history are rendered **inside** the chat surface (cards inside assistant turns, recent list in the left rail). There are no other routes for MVP. See `02_screen_list.md`.

## Stitch Project (canonical)

- Project name: `Filing Analyst (v2)`
- Project id: `14320078197383773895`
- Design system asset id: `ed36e3f8b62b42b692c75f5f08ff6026` (displayName "Superhumon")
- Font: Hanken Grotesk (substitute for Super Sans VF / Inter Variable)
- Primary `#1b1938` · Secondary `#0e3030` · Neutral ink `#292827` · Roundness 8px

## Screen

**Filing Analyst Terminal** — `projects/14320078197383773895/screens/b5372291921645d788bb0c9d2f9ec7f1`

Three side-by-side regions explicitly required in the prompt to avoid the previous blank-white failure:
- **Left rail (260px, indigo navy):** wordmark, "+ New Conversation" pale-violet pill, RECENT list (AAPL/MSFT/GOOG/NVDA/TSLA), user chip.
- **Center (white):** header + chat thread with assistant intro, user turn, assistant answer with inline indigo citation chips and embedded "Risk Comparison · AAPL" mini-card (Added 4 / Changed 7 / Removed 2), Confidence + Limitations turn, sticky composer with API caption + indigo Send button.
- **Right rail (360px, off-white):** "TECHNICAL TRACE" vertical timeline (plan → search_filings → compare_risk_factors → synthesize) and "MEMORY" rows (Current Ticker, Active Filings, Pinned Citations).

## Deprecated

- Stitch project `Filing Research Agent` (`1963679018318545435`) — superseded; remove manually if desired. No delete-screen tool is available in this MCP surface.

## Key Decisions

- Chat-only MVP. No standalone risk-comparison report screen.
- Reuse a single design system asset across the project.
- Omit the marketing teal closing band on the app surface — it is reserved for marketing pages.

## Risks / Open Questions

- Stitch occasionally generates blank-white surfaces when the prompt is ambiguous about region backgrounds. v2 prompt explicitly forbids "mostly-white" output and pins each region's background hex.
- Stitch tonal-companion colors (e.g. `primary: #010018`) differ from the explicit `#1b1938` Superhumon token; when porting to the Next.js frontend, prefer the explicit token names over Material-derived `primary`.

## Impact On Later Stages

- Next milestone: reskin `frontend/app/globals.css`, `research-workspace.tsx`, `chat-thread.tsx`, `technical-trace-panel.tsx`, `memory-panel.tsx` against the Superhumon tokens shown above.
- Update `docs/05_technical_design/02_frontend_design.md` to reference the new token names and remove leftover Apple-parchment guidance.
