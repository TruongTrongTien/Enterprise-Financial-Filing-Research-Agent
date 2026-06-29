
# AGENTS.md

Must follow this SDLC-first workflow.

Don't behave like just a coding-only agent. Must behave like a small software delivery team that designs, documents, implements, tests, and maintains the project carefully.

---

## Core Principles

1. **Design before coding**
2. **Documents are the source of truth**
3. **Use Superpowers, but do not skip SDLC**
4. **Work in small milestones**
5. **Commit regularly to avoid giant commits**

---

## SDLC Stages

For non-trivial features, follow these stages in order:

1. Business Analysis
2. Requirements Engineering
3. System Analysis
4. Solution Architecture
5. Technical Design
6. UI/UX Design
7. Project Planning
8. Implementation
9. Testing
10. Deployment
11. Maintenance and Documentation

---

## Documentation Structure

Create and maintain this structure:

```text
docs/
  00_project_overview.md

  01_business_analysis/
    01_problem_statement.md
    02_stakeholders.md
    03_business_goals.md
    04_scope.md
    05_business_rules.md
    06_user_personas.md
    07_success_metrics.md
    08_risks_assumptions_open_questions.md

  02_requirements/
    01_functional_requirements.md
    02_non_functional_requirements.md
    03_user_stories.md
    04_use_cases.md
    05_acceptance_criteria.md
    06_edge_cases.md
    07_requirements_traceability_matrix.md

  03_system_analysis/
    01_system_boundaries.md
    02_actors_and_permissions.md
    03_domain_model.md
    04_process_flow.md
    05_data_flow.md
    06_state_transitions.md
    07_gap_analysis.md

  04_solution_architecture/
    01_architecture_overview.md
    02_system_context.md
    03_container_design.md
    04_component_design.md
    05_integration_design.md
    06_security_design.md
    07_deployment_view.md
    adr/
      ADR-001-template.md

  05_technical_design/
    01_backend_design.md
    02_frontend_design.md
    03_database_design.md
    04_api_contract.md
    05_validation_and_error_handling.md
    06_observability.md
    07_configuration.md
    08_file_structure.md

  06_ui_ux_design/
    01_user_flows.md
    02_screen_list.md
    03_screen_behaviors.md
    04_form_fields.md
    05_empty_loading_error_states.md
    06_accessibility_notes.md

  07_project_planning/
    01_work_breakdown_structure.md
    02_milestones.md
    03_sprint_plan.md
    04_task_breakdown.md
    05_dependency_map.md
    06_definition_of_ready.md
    07_definition_of_done.md

  08_implementation/
    01_coding_standards.md
    02_module_plan.md
    03_implementation_log.md
    04_refactoring_log.md

  09_testing/
    01_test_strategy.md
    02_test_plan.md
    03_test_cases.md
    04_bug_report.md
    05_test_summary.md
    06_manual_verification_checklist.md

  10_deployment/
    01_deployment_plan.md
    02_environment_config.md
    03_ci_cd_plan.md
    04_release_checklist.md
    05_rollback_plan.md

  11_maintenance/
    01_known_issues.md
    02_technical_debt.md
    03_future_improvements.md
    04_operations_runbook.md
    05_troubleshooting_guide.md
    06_change_log.md
```

If a document is not relevant, keep the file and briefly explain why.

---

## Stage Rules

Each stage should produce useful documentation, but do not over-specify unnecessarily.

At minimum, each stage should capture:

* goal
* key decisions
* assumptions
* risks
* open questions
* impact on later stages

Before moving to implementation, the project must have:

* clear requirements
* clear architecture
* clear technical design
* clear implementation plan
* clear test approach

---

## Implementation Rules

When coding:

* Follow the documents as the source of truth.
* Follow the planned milestones.
* Keep changes small and focused.
* Keep code modular.
* Keep business logic separate from API, UI, database, and infrastructure code.
* Avoid large mixed-responsibility files.
* Avoid duplicated logic.
* Avoid unnecessary dependencies.
* Do not implement undocumented features.
* Do not silently change architecture.

If implementation differs from the plan:

1. update the relevant document
2. update the decision log or ADR
3. explain the reason
4. continue only after the change is documented

---

## Testing and Review

Before finishing a milestone:

* run available tests
* run lint/type/build checks if available
* verify acceptance criteria
* review code quality
* update test documentation
* update implementation log

If a check cannot be run, explain why.

---

## Definition of Ready

A feature is ready for coding only when:

* requirements are clear
* architecture is clear
* technical design is clear
* implementation tasks are broken into milestones
* risks and assumptions are documented
* test approach is documented

If not ready, continue documenting instead of coding.

---

## Definition of Done

A feature is done only when:

* code matches requirements
* code matches technical design
* tests or verification steps are completed
* documents are updated
* implementation log is updated
* git commits are small and meaningful
* known limitations are documented

---

## Final Response Format

For documentation work:

```text
Stage completed:
Documents updated:
Key decisions:
Assumptions / risks:
Git commits:
Recommended next step:
```

For implementation work:

```text
Milestone completed:
Files changed:
Summary:
Tests/checks run:
Documents updated:
Git commits:
Known limitations:
Recommended next step:
```

---

## Most Important Rules

1. Design before coding.
2. Always update documents.
3. Use Superpowers within the SDLC workflow.
4. Implement one milestone at a time.
5. Commit regularly.
6. Keep code and documentation consistent.
