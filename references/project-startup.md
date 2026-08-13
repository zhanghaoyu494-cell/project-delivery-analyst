# Project Startup And Risk Gates

Use this reference to select the smallest safe workflow.

## 1. Classification

Classify only the dimensions that affect execution:

| Dimension | Values |
| --- | --- |
| Work type | Discussion/document, read-only analysis, routine change, guarded change |
| Project context | New project, existing project, document-only, diagnosis/fix |
| Risk | Low, medium, high, critical |

Do not ask the user to classify the task when the request and repository evidence already make it clear.

## 2. Flow Rules

### Light

- Use for discussion and requested artifacts.
- Do not scan code unless project evidence is required.
- Put missing human decisions under closure state `待确认`.

### Read-Only

- Use for existing-project understanding, architecture analysis, reusable-resource analysis, logs, and diagnosis without edits.
- State the useful read scope before a broad scan.
- Inspect only material files, starting with README, manifests, routes, schemas, configs, and representative implementation.
- Do not modify files.

### Routine Change

Use when all are true:

- The user explicitly asked for the edit or fix.
- The target behavior is concrete.
- The change is local, reversible, and does not materially expand scope.
- It does not touch a guarded domain or require an irreversible operation.

State a concise target, affected area, and verification plan, then proceed. Do not ask for duplicate confirmation.

### Guarded Change

Use when any are true:

- Authentication, authorization, payments, money, orders, sensitive status flows, secrets, privacy, or security controls are involved.
- A destructive data operation, schema migration, production incident, irreversible action, or external side effect is involved.
- Requirements conflict, business behavior is materially ambiguous, or scope must expand.
- Required third-party contracts, migration rules, production configuration, or human-only decisions are missing.
- The user explicitly asks for a plan or review before editing.

Perform safe diagnosis first when useful. Before editing, present the gate and request only the decision that is actually needed.

## 3. Guarded Change Gate

```markdown
【受控变更门禁】
当前目标：
允许范围：
禁止范围：
核心验收标准：
计划影响文件：
迁移/回滚/外部影响：
需要用户决定：
非本批次问题：仅登记，不插入当前批次
```

For read-only analysis, replace modification scope with read scope and state that no files will be modified.

## 4. Applicable Chain Contract

Include only applicable items for the feature:

- Frontend entry and action.
- Frontend API method.
- Backend route and authorization.
- Request and response contract.
- Business service and state transition.
- Database, migration, transaction, idempotency, or concurrency impact.
- Third-party API and failure handling.
- Affected-file list and verification path.

## 5. Evidence And Closure

Keep two dimensions separate in material findings, plans, and acceptance records.

Evidence source:

- `用户已确认`: supplied or explicitly confirmed by the user.
- `文档证据`: found in requirements, README, work orders, API docs, or project documentation.
- `代码证据`: found in code, routes, DTOs, schemas, migrations, or configuration.
- `运行证据`: established through builds, tests, commands, logs, reproduction, or interface responses.
- `推断`: reasoned but not directly established.

Closure state:

- `已闭环`: the required decision, implementation, and proportionate verification are complete.
- `待确认`: a human decision or external fact is still required.
- `未验证`: a claim, implementation, or environment has not been verified.
- `阻塞`: progress cannot continue safely because required access, material, or authority is unavailable.

## 6. Stop Conditions

Pause before the risky action—not before safe inspection—when:

- A human business decision materially changes behavior.
- Third-party contracts, signing rules, credentials, or production configuration are required and unavailable.
- A destructive data or schema operation lacks an approved migration, backup, or rollback path.
- The requested edit would alter verified high-risk logic outside the stated target.
- Scope expansion is necessary to complete the task.
- The next action is irreversible or creates an external side effect not already authorized.
