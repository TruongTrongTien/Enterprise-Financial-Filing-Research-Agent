# Acceptance Criteria

## Goal

Define conditions for MVP completion.

## Criteria

- Docker Compose starts frontend, backend, and Postgres services.
- At least one company has two comparable filings available.
- Q&A returns an answer with citations for supported questions.
- Q&A returns a clear limitation when retrieved evidence is insufficient.
- Year-over-year risk comparison returns structured added, removed, and changed themes when evidence supports them.
- Query logs store retrieved chunk references and model configuration.
- Unit tests cover chunking, citation formatting, and comparison result shaping.
- API tests cover filing listing, Q&A, and comparison.
- Documentation explains setup, architecture, limitations, and test strategy.
- Chat endpoint returns assistant answer, citations, verification status, technical trace, memory context, and limitations.
- Agent tool execution rejects unknown tools and invalid tool arguments.
- Conversation memory supports a follow-up question that reuses ticker and year context.
- Frontend renders chat thread, technical trace, memory context, citations, and error states.

## Key Decisions

- Acceptance requires both working software and updated documentation.

## Assumptions

- Golden questions will be created during implementation planning.

## Risks

- Passing API tests does not guarantee answer quality without evidence review.

## Impact On Later Stages

Testing must combine automated checks with manual evidence review.
