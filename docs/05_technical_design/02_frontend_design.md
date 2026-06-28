# Frontend Design

## Goal

Define the MVP frontend.

## Design

The frontend will be a Next.js app focused on the actual research workflow, not a marketing landing page.

## Screens

- Main research workspace with ticker and filing selectors.
- Q&A panel with question input, answer, citations, confidence, and limitations.
- Year-over-year comparison panel with filing selectors and risk theme table.
- Query history panel for recent questions and comparisons.

## Key Decisions

- The first screen should be the usable application.
- UI should be dense, clear, and work-focused.

## Assumptions

- Users can select from ingested filings in the MVP.

## Risks

- Too much dashboard decoration could reduce clarity.

## Impact On Later Stages

UI/UX docs must define states for empty data, loading, errors, and insufficient evidence.
