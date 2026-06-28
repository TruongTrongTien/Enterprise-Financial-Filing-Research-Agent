# Problem Statement

## Goal

Define the business problem the project solves for analysts, students, investors, and technical reviewers.

## Problem

Financial filings are long, dense, and hard to compare manually. Generic chatbots can summarize text, but they often lack evidence, citations, and controls that make their answers trustworthy.

## Key Decisions

- The system will answer business questions using retrieved filing evidence.
- Every generated answer should include citations or state when evidence is insufficient.
- The MVP will prioritize Q&A and year-over-year risk comparison.

## Assumptions

- Users value faster filing analysis but still need source evidence.
- Recruiters will evaluate both the product demo and the engineering structure.

## Risks

- Unsupported answers would reduce trust.
- A broad feature set could weaken the demo if core citation quality is poor.

## Impact On Later Stages

Requirements and tests must include evidence grounding, citation correctness, and refusal behavior when retrieval is weak.
