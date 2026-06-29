# Screen Behaviors

## Goal

Define how the chat workspace reacts to user actions.

## Composer

- Empty textarea: Send button disabled.
- Non-empty textarea: Send button enabled.
- Submit: clears textarea, appends a `chat-turn-user`, shows a streaming-state assistant placeholder, disables the Send button until the response completes or errors.
- Keyboard: Enter sends; Shift+Enter inserts a newline.

## Chat Thread

- New assistant turn appears below the user turn after submission.
- Citation chips inside the assistant prose are clickable; clicking pins the citation in the Memory panel.
- Embedded `card-mini-result` (e.g. Risk Comparison) appears inline within the assistant turn when the planner returns a structured comparison output.
- Confidence and Limitations are rendered inside the same assistant turn (no separate confirmation step).

## Technical Trace (right rail)

- On submit, a new `trace-step-card` appears for each agent step (plan, search_filings, compare_risk_factors, synthesize), in order.
- Each card transitions from pending (neutral pill) → running (info pill) → done (success pill).
- Clicking a card reveals the full JSON payload (deferred for MVP; the one-line preview is sufficient for now).

## Memory Panel (right rail)

- Updates after each assistant turn completes.
- Rows: Current Ticker, Active Filings, Pinned Citations. Each row updates idempotently — values overwrite, they don't accumulate.

## Left Rail

- Wordmark and "+ New Conversation" are always visible.
- "+ New Conversation" resets the conversation thread, the trace panel, and the memory panel.
- "RECENT" list reflects past conversations during the session. Clicking an item swaps in that conversation (state restoration is best-effort for MVP).
- User chip is read-only in MVP.

## Key Decisions

- Citations must be visible inside the assistant prose; they are not relegated to a separate panel.
- Confidence and Limitations are not modals — they're part of the assistant turn.

## Assumptions

- Conversation state lives in component state for MVP; persistence across reloads is deferred.

## Risks

- Re-running a planner mid-trace could leave the right rail in a partial state; the implementation must clear or replace the trace atomically per `/chat` request.

## Impact On Later Stages

- Frontend tests should cover: disabled Send when empty, enabled after typing, correct turn order after submit, trace card progression, memory overwrite, and "+ New Conversation" reset.
