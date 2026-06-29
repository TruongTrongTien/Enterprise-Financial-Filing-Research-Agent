# Manual Verification Checklist

## Goal

Pre-demo verification of the chat workspace and backend agent.

## Setup (one-time per session)

1. From `backend/`: `..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload`. Verify `GET http://localhost:8000/health` returns the service-status JSON.
2. From `frontend/`: `npm run dev`. Open `http://localhost:3000`.

## App Shell Checks

- The page renders three distinct regions side-by-side:
  - **Left rail** (260px) is solid indigo navy (`#1b1938`) with white text.
  - **Center** is pure white with the "Filing Analyst" header and an "Online" pill.
  - **Right rail** (360px) is off-white (`#fafaf8`) with a hairline left border, showing "TECHNICAL TRACE" and "MEMORY" headers.
- Body type uses Inter Variable (not SF Pro or system default). Confirm by inspecting `<body>` `font-family`.
- No drop shadows anywhere; cards separate by 1px hairline borders only.
- Confirm no Apple-parchment colors remain: `#f5f5f7`, `#fafafc`, `#0066cc`, `#1d1d1f` must not appear in any rendered element.

## Left Rail

- Wordmark "● Filing Analyst" (violet dot, white text) appears at the top.
- "+ New Conversation" button is a pale-violet (#c9b4fa) pill with indigo text.
- "RECENT" list shows five clickable items (AAPL, MSFT, GOOG, NVDA, TSLA). Clicking one pre-fills the composer with the seed prompt.
- User chip at the bottom shows the "T" avatar, "Tien Tran", "Analyst".

## Chat Thread

- On first load, the assistant intro card is visible with the welcome text and no other turns.
- Submitting "Compare Apple's AI risk language between 2022 and 2023." pushes a right-aligned user bubble (canvas-soft) and shows a pending assistant card with a pulsing violet dot.
- When the response arrives, the pending card is replaced by an assistant card with prose, an Inline Citations strip, and a Verification status pill.
- Citation chips are clickable and open the source URL in a new tab.
- Composer Send button is disabled when the textarea is empty and shows "Thinking…" while the request is in flight.
- Enter sends the message; Shift+Enter inserts a newline.

## Technical Trace

- Empty state: "Steps will appear here when the agent runs."
- After a request, at least two `trace-step-card`s appear (one planner step, one tool step). Each shows a colored status dot, step name, status pill, duration, and a one-line JSON preview.

## Memory Panel

- Empty state shows "—" placeholders.
- After a request that mentions Apple, "Current Ticker" shows an AAPL ticker chip and other rows populate (Years, Active Filings, Last Tool, Pinned Citations count).

## Error & Edge States

- Stop the backend, then submit a message. An error assistant card appears with the message: "Couldn't reach the API. Check the backend service and the API base URL." Send re-enables.
- Restart the backend; submitting again succeeds without a full reload.
- Insufficient evidence: ask "What is Apple's R&D budget in 2031?" — the assistant turn shows the Confidence pill and a Limitations list (not an error).

## API & CORS

- From the browser DevTools, confirm the `POST http://localhost:8000/chat` request from `http://localhost:3000` succeeds without CORS errors.
- The `OPTIONS /chat` preflight returns `access-control-allow-origin: http://localhost:3000`.

## Optional Build Sanity

- `npx tsc --noEmit` from `frontend/` — clean.
- `NEXT_DIST_DIR=.next-build npm run build` from `frontend/` — success.
- `..\.venv\Scripts\python.exe -m pytest -q` from `backend/` — all tests pass.

## Key Decisions

- The chat workspace is the only MVP surface; the checklist focuses there.
- The Apple-parchment color audit is explicit because the reskin replaced an entire palette.

## Risks

- A stale `frontend/.next/` cache can mask the new CSS during `npm run dev`. If colors look wrong, restart the dev server with a fresh `.next-build` dir.

## Impact On Later Stages

- M4 demo screenshots should follow this checklist in order, with one screenshot per major region/state.
