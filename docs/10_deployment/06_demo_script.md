# Demo Script

## Goal

A repeatable 4–5 minute walkthrough of the MVP for portfolio review.

## Pre-flight

1. `cp .env.example .env` and fill Azure OpenAI values, or accept the fake-planner default for the offline demo.
2. Start the backend: from `backend/`, run `..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload`. Confirm `GET http://localhost:8000/health` returns the service-status JSON.
3. Start the frontend: from `frontend/`, run `npm run dev`. Open `http://localhost:3000`.
4. Hard-refresh the browser to clear any stale CSS.

## Beat 1 — The Workspace (30 s)

- Land on the chat workspace. Read aloud the three regions: dark indigo navigation rail on the left, white chat canvas in the center, off-white agent-context rail on the right.
- Point out the design language: Inter Variable typography at sub-default weights, hairline borders, no shadows, single primary action per region.

## Beat 2 — Year-over-Year Comparison (G1, 75 s)

- In the composer type: **"Compare Apple's risk factor language between 2022 and 2023."**
- Press Send. Narrate the right rail filling in:
  - **Technical Trace** — planner step, then `compare_risk_factors` tool step with a Success pill and a duration.
  - **Memory** — `Current Ticker` becomes `AAPL`, `Years` becomes `2022, 2023`, `Last Tool` becomes `compare_risk_factors`.
- In the assistant turn, highlight the "artificial intelligence" mention and the inline citation chips.

## Beat 3 — Memory Follow-up (G3, 60 s)

- Without restating the ticker, type: **"Summarize the risk factors section of the 2023 filing."**
- Show that the agent reuses memory — no need to repeat AAPL or the year. Trace shows a new tool step; Memory updates `Last Tool`.

## Beat 4 — Insufficient Evidence (G4, 45 s)

- Type: **"What is Apple's R&D budget for fiscal year 2031?"**
- Show the assistant turn presenting Confidence/Limitations honestly — no fabricated citation, no error pill. This is the "trustworthy outcome" demo.

## Beat 5 — Unsupported Ticker (G5, 30 s)

- Type: **"Compare Microsoft's AI risk factors between 2022 and 2023."**
- Show the limitations entry "Comparable filings were not found." and the unsupported verification status.

## Beat 6 — Reset & Wrap (30 s)

- Click "+ New Conversation" in the left rail to reset the thread, the trace, and the memory.
- Close with a one-line summary: "Citation-grounded chat, planner-mediated tool calls, transparent trace and memory, and honest limitations — all in a single design-system-driven workspace."

## Optional Add-Ons

- Stop the backend, then submit a message to show the error-state assistant card.
- Inspect DevTools to show `POST /chat` and the structured response (verification, technical_trace, memory, citations).

## Screenshots to Capture

1. Empty workspace (three regions, intro card visible).
2. Workspace right after Beat 2 with full trace and memory.
3. Insufficient-evidence assistant turn (Beat 4).
4. DevTools panel showing the `/chat` response shape.

Store screenshots under `docs/superpowers/screenshots/m4-demo/` for the README and portfolio post.

## Total Time

~4 minutes of speaking; ~30 seconds of reset/screenshots ⇒ keep the demo under five minutes for portfolio review.
