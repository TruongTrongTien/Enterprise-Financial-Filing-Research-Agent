# File Structure

## Goal

Define the intended repository layout.

## Planned Structure

```text
backend/
  app/
    api/
    core/
    services/
    repositories/
    providers/
    schemas/
  tests/
frontend/
  app/
  components/
  lib/
docs/
docker-compose.yml
README.md
```

## Key Decisions

- Backend and frontend are separate top-level workspaces.
- Docs remain part of the repository and are updated with implementation changes.

## Assumptions

- The exact framework scaffolding may add supporting files.

## Risks

- Generated files can obscure the intended boundaries.

## Impact On Later Stages

Implementation planning should create scaffolding in small commits.
