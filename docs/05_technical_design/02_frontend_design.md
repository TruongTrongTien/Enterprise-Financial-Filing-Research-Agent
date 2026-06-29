# Frontend Design

## Goal

Define the MVP frontend.

## Design

The frontend will be a Next.js app focused on the actual research workflow, not a marketing landing page.
The visual language should follow the Apple-style guidance in `DESIGN.md`: light parchment canvas, white utility cards, SF Pro system font stack, quiet blue accent, 17px body text, 18px utility radii, and no decorative shadows or gradients.

## Screens

- Main research workspace with ticker and filing ID inputs.
- Q&A panel with question input, answer, citations, confidence, and limitations.
- Year-over-year comparison panel with base/comparison filing ID inputs and risk theme table.
- Query history panel remains deferred for the MVP.

## Key Decisions

- The first screen should be the usable application.
- UI should be dense, clear, and work-focused.

## Assumptions

- Users can work from manually entered filing IDs until the filing list endpoint is added.

## Risks

- Too much dashboard decoration could reduce clarity.

## Impact On Later Stages

UI/UX docs must define states for empty data, loading, errors, and insufficient evidence.


## Milestone 2 Chat Workspace

The frontend uses a chat-first workspace. The main pane renders user and assistant turns. The side panes render technical trace and structured memory context returned by `POST /chat`.
