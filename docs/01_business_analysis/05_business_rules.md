# Business Rules

## Goal

Capture product rules that should guide implementation and testing.

## Rules

- Answers must be based on retrieved filing evidence.
- Answers must include citations when evidence is used.
- If evidence is insufficient, the system must state the limitation.
- Year-over-year comparison must compare filings for the same ticker.
- Risk comparison should classify themes as added, removed, changed, or unchanged when evidence supports it.
- The system must preserve filing metadata such as ticker, filing type, fiscal year, filing date, accession number, section name, and source URL.

## Key Decisions

- Citation grounding is a core product rule, not a UI enhancement.

## Assumptions

- Filing chunks can be linked back to stable section metadata.

## Risks

- Weak metadata extraction can make citations unclear.

## Impact On Later Stages

Tests must verify citation formatting, insufficient-evidence behavior, and same-company comparison constraints.
