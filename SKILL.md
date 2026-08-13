---
name: project-delivery-analyst
description: 面向复杂或高风险项目的可追溯交付分析技能，覆盖需求澄清、PRD、二次开发项目理解、前后端闭环、技术与数据库方案、受控开发/修复、任务追溯和合规检查。当用户明确要求完整交付链路、项目治理、跨层方案、开发门禁、上线检查，或显式调用本 skill 时使用。不要为普通代码解释、明确且局部的低风险修复、简单文档润色或单文件小改动隐式触发。
---

# Project Delivery Analyst

## Operating Contract

1. Classify only what is needed to choose a workflow: document/discussion, read-only analysis, routine change, or guarded change.
2. Match the requested scope. Produce one artifact when the user asks for one artifact; run the full chain only when requested or necessary for a cross-layer deliverable.
3. Do not invent project facts, metrics, APIs, schemas, roles, or workflows. Put missing human decisions under `待确认`.
4. Label material findings and decisions, not every sentence. Keep evidence source and closure state separate:
   - Evidence: `用户已确认`, `文档证据`, `代码证据`, `运行证据`, or `推断`.
   - Closure: `已闭环`, `待确认`, `未验证`, or `阻塞`.
5. Treat an explicit user request to edit or fix as authorization for a concrete, reversible, low-risk change. State the scope and plan, then proceed without asking for duplicate confirmation.
6. Pause before editing only when risk or ambiguity is material: authentication, permissions, payments, destructive data/schema changes, production incidents, secrets, irreversible actions, conflicting requirements, scope expansion, or missing human-only information.
7. Use Mermaid for processes, sequences, states, ER models, and architecture when it improves clarity. Use structured text or a wireframe for UI layouts when Mermaid is a poor fit.
8. For full-chain work, run a document-quality review and then a compliance/traceability review. Fix objective issues directly; ask the user only for unresolved business decisions or accepted risk.
9. Write deliverables to files when the environment allows it. Use `.draft.md` only while human decisions remain unresolved; use stable names for finalized artifacts.
10. Never claim completion without proportionate verification. If tests or required checks were not run, use closure state `未验证`.

## Workflow Router

Read [workflow.md](references/workflow.md) first, then load only the references needed for the current task:

- Classification and risk gate: [project-startup.md](references/project-startup.md)
- Requirements interview: [interview-questions.md](references/interview-questions.md)
- 0-1 or secondary-development PRD flow: [prd-branch-flow.md](references/prd-branch-flow.md)
- Existing-project portrait: [project-understanding.md](references/project-understanding.md)
- Development, diagnosis, or repair: [dev-and-fix-flows.md](references/dev-and-fix-flows.md) and [ai-constraints.md](references/ai-constraints.md)
- Frontend/backend implementation guide: [interface-implementation-guide.md](references/interface-implementation-guide.md)
- Output-mode selection: [output-modes.md](references/output-modes.md) and [doc-gen-rules.md](references/doc-gen-rules.md)
- PRD, diagrams, technical plan, or database design: [prd-template.md](references/prd-template.md), [diagrams-template.md](references/diagrams-template.md), [tech-plan-template.md](references/tech-plan-template.md), or [database-template.md](references/database-template.md)
- Review and compliance: [review-template.md](references/review-template.md) and [compliance-rules.md](references/compliance-rules.md)
- Task trace and release readiness: [task-trace-template.md](references/task-trace-template.md) and [release-checklist.md](references/release-checklist.md)
- Cross-platform adaptation: [cross-platform-adapter.md](references/cross-platform-adapter.md)

## Flow Summary

- **Light**: Discuss or create a requested document. Do not scan code unless the request needs project evidence.
- **Read-only**: State the useful read scope, inspect it, and report evidence-backed findings. Do not modify files.
- **Routine change**: For a concrete, reversible, low-risk edit already requested by the user, announce the target and affected area, inspect, edit, and verify.
- **Guarded change**: For material risk or ambiguity, establish the batch, allowed/forbidden scope, applicable chain contract, affected files, rollback or migration concerns, and the exact decision needed before editing.

Do not expand a batch to repair unrelated findings. Record them separately.

## Standard Artifacts

Create only the artifacts that the task requires:

- `PRD.draft.md` / `PRD.md`
- `diagrams.draft.md` / `diagrams.md`
- `tech-plan.draft.md` / `tech-plan.md`
- `database.draft.md` / `database.md`
- `frontend-layout.md`
- `frontend-backend-closed-loop.md`
- `interface-implementation-guide.md`
- `project-understanding.md`
- `business-requirements.md`
- `hybrid-requirements.md`
- `technical-review.md`
- `project-ai-constraints.md`
- `docs/task-trace/YYYY-MM-DD/task-001-name.md`
- `release-checklist.md`
- `compliance-report.md`
- `review-1.md` and `review-2.md`

## Validation

Run structural validation after changing this skill:

```bash
python scripts/validate_project_delivery.py --skill-root .
```

Run document validation for generated delivery documents:

```bash
python scripts/validate_project_delivery.py --doc path/to/document.md --mode pure-business
python scripts/validate_project_delivery.py --doc path/to/document.md --mode hybrid
python scripts/validate_project_delivery.py --doc path/to/document.md --mode technical
python scripts/validate_project_delivery.py --doc path/to/project-understanding.md --mode project-understanding
python scripts/validate_project_delivery.py --doc path/to/task-trace.md --mode task-trace
```

Treat the script as a deterministic screen, then perform a semantic review.
