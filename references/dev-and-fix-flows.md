# Development And Fix Flows

Use this reference for diagnosis, implementation, and repair.

## 1. Diagnose Before Editing

Perform safe read-only work without a change confirmation gate:

```text
读取目标和现有约束
-> 检查相关代码、日志和配置
-> 尽可能复现
-> 定位根因或实现点
-> 判断 routine change / guarded change
```

Root-cause findings must map to concrete evidence such as a file, function, route, field, configuration, request/response, data condition, log, or reproduction result. If evidence is incomplete, label the conclusion as `推断` and closure as `未验证`.

## 2. Routine Change

For a concrete, reversible, low-risk change explicitly requested by the user:

1. State the single target.
2. State the expected affected area or files.
3. State the verification plan.
4. Implement the smallest complete change.
5. Run proportionate targeted checks, then broader checks when useful.
6. Report modified files, verification results, and remaining risks.

Do not request duplicate confirmation after the user has already authorized the change.

## 3. Guarded Change

For a high-risk, ambiguous, destructive, production-sensitive, or scope-expanding change:

1. Diagnose as far as possible safely.
2. Produce the guarded-change gate from [project-startup.md](project-startup.md).
3. Include only applicable chain-contract items.
4. Identify migration, rollback, data, third-party, and production effects.
5. Ask for the exact missing decision or authorization.
6. Edit only after the blocking decision is resolved.

## 4. Feature And Logic Fixes

For functional failures, inspect logs and reproduce when practical. Do not guess when the request, response, configuration, or data condition is essential to the diagnosis.

For business-logic differences, establish the intended rule from the user or source document, compare it with the implementation, and synchronize affected documentation when the behavior changes.

Treat authentication, permissions, payments, money, orders, sensitive state flows, destructive data operations, and production incidents as guarded changes.

## 5. Scope Control

- Fix only the requested target and directly required supporting changes.
- Record unrelated findings; do not silently expand the batch.
- If an additional change is necessary for correctness, explain why it is part of the same closed loop.
- Protect verified behavior outside the target.

## 6. Acceptance Material

Report proportionately:

- Modified file paths and why they changed.
- Commands or checks actually executed and their results.
- Covered normal, boundary, exception, permission, idempotency, or concurrency scenarios when applicable.
- Unverified assumptions and remaining risks.
- Follow-up issues outside the current batch.

Use a task-trace file for guarded, cross-layer, multi-file, release-sensitive, or explicitly traceable work. A tiny routine change does not require a permanent trace artifact unless the project rules require one.
