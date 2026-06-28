# CI/CD Plan

## Goal

Define future CI/CD direction.

## MVP Status

CI/CD is not required for the first local demo, but the codebase should be structured so CI can run tests later.

## Future CI Checks

- Backend unit tests.
- Backend API tests.
- Frontend lint and build.
- Docker Compose smoke test.
- Documentation link or structure check.

## Key Decisions

- CI/CD is a later milestone after the local app works.

## Assumptions

- GitHub Actions is a likely CI provider.

## Risks

- Deferring CI means local verification must be disciplined.

## Impact On Later Stages

Project planning should add CI after core workflows are stable.
