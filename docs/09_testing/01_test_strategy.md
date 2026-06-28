# Test Strategy

## Goal

Define how the MVP will be verified.

## Strategy

- Unit tests for chunking, metadata parsing, citation formatting, and comparison result shaping.
- API tests for filing listing, Q&A, and risk comparison.
- Provider-client tests with mocked Azure OpenAI-compatible responses.
- Golden question review for answer faithfulness and citation quality.
- Manual demo checklist for end-to-end readiness.

## Key Decisions

- Automated tests and manual evidence review are both required.

## Assumptions

- Live provider tests may be optional or gated by environment variables.

## Risks

- Mocked tests cannot fully verify answer quality.

## Impact On Later Stages

Testing plan should separate deterministic logic tests from model-dependent checks.
