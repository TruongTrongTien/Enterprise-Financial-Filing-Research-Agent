# Success Metrics

## Goal

Define measurable signals that the MVP is useful and demo-ready.

## Metrics

| Area | Metric |
| --- | --- |
| Retrieval | Relevant chunks appear in top results for golden questions. |
| Citation quality | Citations point to chunks that support the answer. |
| Answer quality | Answers are faithful, complete, and clear for the selected filing. |
| Comparison quality | Added, removed, and changed risk themes are supported by evidence. |
| Performance | Query latency and token usage are logged. |
| Demo readiness | App runs through Docker Compose with documented setup. |

## Key Decisions

- Evaluation will use a small golden test set for the MVP.

## Assumptions

- Manual review is acceptable for early answer quality scoring.

## Risks

- Metrics may be shallow if the test set is too small.

## Impact On Later Stages

Testing docs must define golden questions and expected evidence.
