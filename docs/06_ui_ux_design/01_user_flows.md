# User Flows

## Goal

Define MVP user journeys.

## Chat Flow (only MVP flow)

1. User opens the app and lands on the chat workspace.
2. User types a question in the composer. Example seed: "Compare Apple's AI risk language between 2022 and 2023."
3. User submits with Send (button or Enter without modifier).
4. The app shows a streaming/loading state in the chat thread and updates the right-rail Technical Trace step-by-step (plan → tool calls → synthesize).
5. The assistant turn appears with prose, inline citation chips, optional embedded `card-mini-result` for structured outputs (Q&A confidence, risk comparison summary), and limitations when applicable.
6. The Memory panel updates with current ticker, active filings, and pinned citations.
7. User may continue the conversation (follow-up questions) or click "+ New Conversation" in the left rail to start over.
8. Past conversations appear in the left-rail "RECENT" list; clicking one re-opens it.

## Sub-flows (handled inside the chat)

- **Q&A:** rendered as an assistant turn with prose + citation chips + Confidence pill + Limitations list.
- **Year-over-year risk comparison:** rendered as an embedded `card-mini-result` ("Risk Comparison · TICKER") inside an assistant turn, showing Added / Changed / Removed counts and inline citations.
- **Insufficient evidence:** rendered as an assistant turn with the Confidence pill set to Low and an explicit limitations list.

## Key Decisions

- The app opens directly into the chat workspace; no landing page, no form screen.
- All result types live inside the conversation thread.

## Assumptions

- A controlled set of filings is ingested for the demo (e.g. AAPL 2022, AAPL 2023).
- The user knows which ticker/filing they care about — discovery (filing list endpoint) is deferred.

## Risks

- Without a filing picker, a user must phrase the question precisely enough for the planner to choose the right tool.
- Empty memory and empty trace states need clear copy on the very first turn.

## Impact On Later Stages

- Screen behavior doc must define how the chat thread, composer, trace panel, and memory panel react to each step of the flow.
- Empty/loading/error states doc must cover composer disabled, mid-stream trace, and assistant-error turns.
