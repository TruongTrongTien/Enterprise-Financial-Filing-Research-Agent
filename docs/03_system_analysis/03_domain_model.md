# Domain Model

## Goal

Define core domain entities.

## Entities

| Entity | Description |
| --- | --- |
| Company | Public company identified by ticker and name. |
| Filing | A 10-K or 10-Q document with metadata. |
| FilingSection | Logical filing section such as Risk Factors. |
| DocumentChunk | Searchable text segment with section metadata. |
| Embedding | Vector representation for a chunk. |
| Query | User request for Q&A or comparison. |
| Citation | Reference from an answer to a chunk or section. |
| ComparisonTheme | Risk theme classified across two filings. |
| EvaluationRecord | Quality and performance metadata for a query. |

## Key Decisions

- Chunks and citations are first-class domain concepts.

## Assumptions

- Filing sections can be identified well enough for MVP comparisons.

## Risks

- Poor section detection can weaken comparison accuracy.

## Impact On Later Stages

Database and API contracts should expose citation and section metadata explicitly.
