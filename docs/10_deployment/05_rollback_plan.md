# Rollback Plan

## Goal

Define rollback thinking for the MVP.

## MVP Rollback

For local development, rollback means returning to the previous git commit and rebuilding containers.

## Future Rollback

For hosted deployment, rollback should include application image rollback, database migration strategy, and environment configuration recovery.

## Key Decisions

- Git history is the rollback mechanism for the local MVP.

## Assumptions

- Commits remain small and meaningful.

## Risks

- Large mixed commits make rollback difficult.

## Impact On Later Stages

Commit discipline is required throughout implementation.
