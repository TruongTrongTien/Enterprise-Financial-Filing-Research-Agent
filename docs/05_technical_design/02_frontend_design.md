# Frontend Design

## Goal

Define the MVP frontend.

## Design

The frontend is a Next.js (App Router) application implementing a single chat workspace. The visual language follows the **Application Surfaces** section of `DESIGN.md` (Superhumon Core), built on the three-region app shell:

- **Left rail** (`sidebar-rail-dark`, 260px): indigo navy `#1b1938`, wordmark, "+ New Conversation" pale-violet pill, "RECENT" list of recent conversations (line 1 ticker chip, line 2 truncated question), bottom user chip.
- **Center canvas** (white `#ffffff`): chat thread of `chat-turn-user` / `chat-turn-assistant`, embedded `card-mini-result` for structured outputs (e.g. risk comparison summary), inline `citation-chip`s, `pill-status` for Confidence / Online, sticky `composer` with primary indigo Send button.
- **Right rail** (`sidebar-rail-light`, 360px): canvas-soft `#fafaf8` with hairline left border, stacked **Technical Trace** (vertical timeline of `trace-step-card`s) and **Memory** (rows of `memory-row`).

Typography: **Inter Variable** at weights 460 / 540 / 600 (open-source substitute for Super Sans VF). Body 16px / weight 460 / line-height 1.5. Headings 28px / weight 540 / line-height 1.14 with negative tracking. Ink color `#292827` (never pure black). All radii at 8px (buttons, inputs) or 12px (cards). No drop shadows — separation is by color and 1px `#e8e4dd` hairline borders.

## Screens

- **Chat workspace** — the single MVP application screen. See `docs/06_ui_ux_design/02_screen_list.md`. Q&A, risk comparison, and recent history are rendered **inside** this screen.

Deferred (post-MVP): standalone risk comparison report view, query history page, settings, admin dashboards.

## Stitch Reference

The canonical design exists in Stitch:
- Project: `Filing Analyst (v2)` (`14320078197383773895`)
- Design system: `assets/ed36e3f8b62b42b692c75f5f08ff6026`
- Screen: `Filing Analyst Terminal` (`screens/b5372291921645d788bb0c9d2f9ec7f1`)

## Key Decisions

- Chat-only MVP. No form-based ticker/filing dropdown screen.
- Reuse the existing Next.js components (`research-workspace.tsx`, `chat-thread.tsx`, `technical-trace-panel.tsx`, `memory-panel.tsx`) and reskin them against the Superhumon tokens rather than rewriting the layout from scratch.
- Citation chips, ticker chips, and status pills are persistent (never hover-only).

## Assumptions

- The backend `/chat` contract already returns the technical trace and memory snapshot the right rail expects (verified in M2 implementation log).
- Inter Variable from Google Fonts is acceptable as the Super Sans VF substitute.

## Risks

- The current `frontend/app/globals.css` still encodes the Apple-parchment palette and must be replaced wholesale; partial edits will produce a mixed-style page.
- Stitch tonal-companion colors (e.g. `primary: #010018`) differ from the explicit `#1b1938` Superhumon token; use named tokens (`--color-indigo-navy`) rather than Material-derived `primary` when porting.

## Impact On Later Stages

- M3 reskin must touch `globals.css`, `research-workspace.tsx`, `chat-thread.tsx`, `answer-panel.tsx`, `comparison-table.tsx`, `technical-trace-panel.tsx`, `memory-panel.tsx`.
- `docs/06_ui_ux_design/05_empty_loading_error_states.md` must define chat-specific empty/loading/error states for the composer and the right-rail panels.
- Manual verification checklist (`docs/09_testing/06_manual_verification_checklist.md`) must add a "three-region layout, indigo left rail, white center, off-white right rail, Inter Variable applied, no Apple-parchment colors remaining" check.
