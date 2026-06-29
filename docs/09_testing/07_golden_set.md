# Golden Question Set

## Goal

A fixed set of demo prompts that exercise the chat agent's planner, tools, citations, memory, and limitation handling against the controlled AAPL filings (`sample-data/filings/AAPL-2022-10K-risk-factors.txt`, `AAPL-2023-10K-risk-factors.txt`).

The set is used:
- During the demo (script in `docs/10_deployment/06_demo_script.md`).
- As input to the automated golden pytest (`backend/tests/test_golden_set.py`).

## Prompts

### G1 — Year-over-year risk comparison (happy path)

- **Prompt:** "Compare Apple's risk factor language between 2022 and 2023."
- **Expected planner tool:** `compare_risk_factors` with `ticker=AAPL`, `base_year=2022`, `comparison_year=2023`.
- **Expected assistant content:** mentions "artificial intelligence" as an added theme.
- **Expected memory:** `ticker=AAPL`, `selected_years=[2022, 2023]`.
- **Expected trace:** ≥ 2 steps; one planner step + one `compare_risk_factors` tool step, both with status `completed`.
- **Verification status:** `verified` if any citation is returned; `unsupported` otherwise.

### G2 — Targeted Q&A on the 2023 filing

- **Prompt:** "What new AI-related risks does Apple call out in 2023?"
- **Expected planner tool:** `search_filing` with `ticker=AAPL`, `fiscal_year=2023`, query mentioning AI or artificial intelligence.
- **Expected assistant content:** references the AI / regulation chunk from the 2023 sample.
- **Expected memory:** `ticker=AAPL`, `selected_years=[2023]`, `last_tool_name=search_filing`.

### G3 — Memory follow-up (no ticker, no years)

- **Prompt sequence:**
  1. "Compare Apple's risk factor language between 2022 and 2023."
  2. "Summarize the risk factors section of the 2023 filing."
- **Expected behavior on turn 2:** the planner reuses memory (ticker=AAPL, year=2023) without re-asking the user; tool call is `summarize_section` or `search_filing` scoped to `AAPL` and `2023`.
- **Expected memory after turn 2:** `ticker` still `AAPL`, `selected_years` includes `2023`.

### G4 — Insufficient evidence (out-of-corpus)

- **Prompt:** "What is Apple's R&D budget for fiscal year 2031?"
- **Expected behavior:** assistant turn includes a limitations entry; verification status is `unsupported` (no real citations available); no error pill — this is an analytical outcome, not an error.

### G5 — Unsupported ticker

- **Prompt:** "Compare Microsoft's AI risk factors between 2022 and 2023."
- **Expected behavior:** comparison tool returns a "comparable filings were not found" limitation because only AAPL is ingested. Assistant turn surfaces the limitation; verification status is `unsupported`.

## Notes

- The automated test uses a `FakePlanner` so it is deterministic and Azure-OpenAI-independent. The live demo uses the real planner; minor wording variation is expected — the test asserts on structural properties, not exact prose.
- New prompts should be added to both this file and the automated test when added to the demo.
