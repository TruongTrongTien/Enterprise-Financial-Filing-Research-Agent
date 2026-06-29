# Screen List

## Goal

Define MVP screens.

## Screens

- **Research workspace (chat).** The single application surface. Hosts the conversation thread, composer, technical trace, and memory panel.

## Inline Result Surfaces (rendered inside the chat workspace, not separate screens)

- **Q&A result.** Rendered as an assistant turn with prose + inline citation chips + Confidence pill + Limitations list.
- **Risk comparison result.** Rendered as an embedded mini-card inside an assistant turn, with a compact "Added / Changed / Removed" summary and inline citations.
- **Query history.** Rendered as the "Recent Conversations" list in the left rail of the workspace.

## Deferred Screens

- User settings.
- Admin ingestion dashboard.
- Evaluation dashboard.
- Cloud operations dashboard.
- Standalone full-page Risk Comparison report view (an earlier Stitch exploration; deferred past MVP).

## Key Decisions

- The MVP is **chat-only**. Every result lives inside the conversation thread; there are no separate result routes.
- Recent Conversations in the left rail replaces a standalone history screen for MVP.

## Assumptions

- Users can complete Q&A and risk comparison entirely through the chat composer plus inline cards.

## Risks

- Dense comparison results may eventually outgrow the inline mini-card and need a full-page view; tracked as a deferred screen above.

## Impact On Later Stages

- Frontend implementation reskins the existing chat workspace; no new routes.
- The Stitch project (`1963679018318545435`) contains a `Filing Analyst Workspace` screen as the canonical MVP design. The `Risk Factor Comparison — AAPL` screen in the same project is an exploration of the deferred full-page view and is not part of the MVP build.
