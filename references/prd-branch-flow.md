# PRD Branch Flow

Use this reference for 0-1 and secondary-development product planning.

## 1. Shared Rules

- Ask only questions whose answers materially affect scope, behavior, risk, or acceptance.
- Ask one key question per turn when requirements are genuinely unclear; batch obvious confirmations when that reduces unnecessary turns.
- Summarize confirmed requirements before creating the first formal PRD baseline.
- Record missing human decisions as closure state `待确认`; label unsupported reasoning as evidence `推断`.
- Do not invent competitors, project facts, metrics, APIs, schemas, or implementation constraints.

## 2. 0-1 Project

Establish, in order:

1. Problem and target users.
2. Roles and user journeys.
3. MVP and explicit exclusions.
4. Acceptance outcomes and important exception cases.
5. Non-functional or regulatory constraints supported by business need.
6. Existing constraints and optional reference products.

Then use this flow:

```text
需求摘要确认
-> PRD v0.1 基线
-> 页面与交互设计
-> 前后端闭环与接口边界
-> 技术方案与数据库设计
-> 将设计反馈同步回 PRD
-> 评审与定稿
```

Do not require technology choices during product discovery unless the user has constraints or requests technical planning.

## 3. Secondary Development

Use repository evidence instead of interrogating the user about facts that can be inspected safely. Ask the user about business intent, desired differences, exclusions, and acceptance criteria that code cannot establish.

Inspect only the relevant existing project areas to determine:

- Affected end, role, module, feature, and interface.
- Existing components, APIs, tables, services, and utilities that can be reused.
- Current behavior and the requested difference.
- Existing conventions and constraints that affect the design.

Then use this flow:

```text
目标差异确认
-> 现状证据与复用点
-> PRD/变更需求基线
-> 必要的页面、闭环、接口、技术或数据库设计
-> 同步变更影响
-> 评审与定稿
```

Do not force competitor research or a full project portrait when it does not help the requested change.
