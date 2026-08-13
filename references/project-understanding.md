# Secondary-Development Project Understanding

Use this reference when an existing project must be understood before planning or editing.

## 1. Entry Rule

Do not scan the entire repository by default. State the analysis target and start with the smallest useful evidence set. Safe read-only inspection does not require an extra user confirmation when it is necessary to answer the request.

Ask the user only for business intent, external constraints, or ownership facts that the repository cannot establish.

## 2. Read Scope

Prefer, in order:

- README and project documentation.
- Package/module manifests and configuration examples.
- Router, API definition, DTO/model, and migration/schema files.
- Representative controller/service/repository and frontend entry files.
- Tests and task-specific logs.

Expand the read scope only when evidence from the first pass requires it. Do not modify files during project understanding.

## 3. Project Portrait

Include only sections relevant to the user's goal:

- Business purpose and main workflow.
- Technology stack, runtime, framework, and directory structure.
- Code layering and conventions.
- Existing ends, roles, modules, pages, routes, interfaces, tables, and state flows.
- Entry-to-persistence path for the target feature.
- Existing exception-handling and test style.
- Reusable components, interfaces, utilities, services, and data structures.
- Difference between current behavior and the requested outcome.
- Missing external facts or human decisions.

Attach evidence source and closure state to material findings.

## 4. Handoff

Summarize what is established, what is reusable, which modules/files are likely affected, and what remains uncertain. Continue into planning or implementation when the user's original request already authorizes it and no guarded decision remains; otherwise ask only for the blocking decision.
