# Coding Standards

## Goal

Set implementation standards before code exists.

## Standards

- Keep route handlers thin.
- Put business and AI workflow logic in services.
- Keep database access in repositories.
- Keep provider-specific API details in provider clients.
- Write tests for core logic before relying on manual demo checks.
- Use clear names for domain concepts such as filing, chunk, citation, and comparison theme.
- Avoid unnecessary dependencies.

## Key Decisions

- Maintainable boundaries are more important than fast one-file prototypes.

## Assumptions

- Formatting and linting tools will be selected during scaffolding.

## Risks

- Generated framework files may need cleanup to match standards.

## Impact On Later Stages

Implementation plan should include lint and formatting choices.
