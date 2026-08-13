# Integrated Workflow

## 1. Choose The Smallest Sufficient Flow

Classify the request by work type and risk. Do not force a full project lifecycle onto a focused task.

| Flow | Use when | Default action |
| --- | --- | --- |
| Light | Discussion or document generation | Work from supplied material; inspect code only when evidence is required |
| Read-only | Existing-project understanding or diagnosis without edits | State the useful read scope, inspect, and report evidence-backed findings |
| Routine change | Concrete, reversible, low-risk edit explicitly requested by the user | State scope and plan, edit, and verify without duplicate confirmation |
| Guarded change | Material ambiguity, high-risk domain, destructive action, production impact, or scope expansion | Establish a change gate and obtain the missing decision before editing |

Ask a clarifying question only when the answer would materially change the output or make an edit unsafe. Safe read-only inspection is allowed when it can resolve the ambiguity.

## 2. Discovery And PRD Baseline

For an unclear product idea, ask one useful question at a time and summarize confirmed answers. Create formal artifacts only after the user confirms the requirement summary.

Use this order for an end-to-end design:

```text
需求访谈
-> 需求摘要确认
-> PRD v0.1 基线
-> 页面、闭环、接口、技术与数据库设计
-> 同步设计反馈到 PRD
-> 质量评审
-> 合规与可追溯评审
-> 定稿
```

For a secondary-development request, inspect the existing project when project evidence is needed. Do not require the user to explain facts that can be established safely from README, manifests, routes, schemas, or representative code.

## 3. Draft, Review, And Finalize

For full-chain work:

1. Create the confirmed PRD baseline.
2. Create only the dependent artifacts required by scope.
3. Run document-quality review and fix objective problems.
4. Run compliance and traceability review.
5. Ask the user only about unresolved business decisions, missing external facts, or risk acceptance.
6. Finalize stable files after blocking issues are resolved or explicitly accepted.

For a single artifact, perform one focused self-check and deliver only that artifact.

## 4. Development And Fix Workflow

Diagnosis is read-only and may proceed before an edit gate. Inspect logs, reproduce when practical, and locate the root cause with evidence.

Before a routine edit, state:

- The current target.
- The expected affected area or files.
- The verification plan.

Before a guarded edit, additionally state:

- Allowed and forbidden scope.
- Applicable frontend/backend/data chain contract.
- Migration, rollback, production, or third-party concerns.
- The exact user decision or missing input that blocks safe editing.

Do not require irrelevant chain-contract fields. Mark an item `不涉及` only when the complete guarded-change record needs to show it was considered.

## 5. Delivery Standardization

Keep artifact types separate:

- Pure business: user-visible behavior, roles, rules, flows, and acceptance only.
- Hybrid: business requirements plus controlled non-functional and technical acceptance content.
- Technical design/review: implementation decisions, risks, operations, and traceability.
- Task trace: use for guarded, cross-layer, multi-file, release-sensitive, or explicitly traceable changes; keep routine task tracing proportional.

## 6. Compliance Loop

For compliance-only requests:

1. Identify the document type and available baseline.
2. Check mode violations, missing structure, unsupported claims, testability, and traceability.
3. Report exact locations and actionable remediation.
4. Do not rewrite the source document unless remediation is requested.
