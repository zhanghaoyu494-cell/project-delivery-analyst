# AI Constraints And Development Guardrails

Use this reference to generate project-specific rules and control code changes.

## 1. Core Guardrails

- Solve the current target; do not repair unrelated findings.
- Diagnose with real project evidence and label unsupported reasoning as `推断`.
- Respect explicit allowed and forbidden scope.
- Do not fabricate third-party fields, SDK behavior, callbacks, signatures, schemas, configuration, or performance numbers.
- Do not present mocks, sample code, temporary configuration, or frontend-only behavior as production-ready.
- Do not hard-code URLs, tokens, credentials, roles, status values, or environment configuration unless an established project rule requires it.
- Verify the real frontend/backend/data closed loop when the change crosses those layers.
- Protect large integer IDs from JavaScript precision loss and preserve text encoding.
- Do not claim completion when required checks were not run; use closure state `未验证`.

## 2. Risk-Driven Confirmation

An explicit request to implement or fix authorizes a concrete, reversible, low-risk change. Do not add a duplicate approval step.

Require a decision before the risky action when the work involves:

- Authentication, authorization, secrets, privacy, payments, money, orders, or sensitive status flows.
- Destructive data operations, schema migrations, production incidents, irreversible changes, or external side effects.
- Conflicting requirements, material ambiguity, or scope expansion.
- Missing third-party contracts, production configuration, migration/rollback rules, or human-only facts.

Safe diagnosis and read-only inspection may continue before that decision.

## 3. Project-Specific Rule Dimensions

Include only dimensions supported by project facts or user confirmation:

- Batch and scope isolation.
- Verified-logic protection.
- Frontend/backend/data-chain verification.
- Database and migration handling.
- Permission, validation, transaction, idempotency, concurrency, and state-flow handling.
- Logs and observability.
- Testing and acceptance.
- Local-development exceptions and release correction.
- Out-of-scope issue registration.

## 4. Security And Logging

- Never log passwords, tokens, session identifiers, signing secrets, private keys, payment data, or full sensitive request/response bodies.
- Minimize and mask personal or business-sensitive identifiers in logs.
- Add logs only where they improve diagnosis, auditability, or state-transition visibility.
- Keep log level and volume appropriate for production.
- Do not expose secrets in examples, task traces, generated documents, test commands, or screenshots.

## 5. Implementation Quality

Consider only what the feature needs:

- Permission and input validation.
- Transaction boundaries and rollback.
- Idempotency, duplicate submission, and concurrency control.
- Error handling and observable failures.
- Pagination, filters, sorting, indexes, cache, batching, rate limits, and capacity.
- Third-party timeouts, retries, compensation, and degradation.
- Tests for the changed behavior.

Explain non-obvious safeguards and business decisions. Do not add boilerplate logs, comments, locks, caches, or abstractions without a concrete need.

## 6. Local Vs Release

Track temporary mocks, switches, relaxed validation, test configuration, extra logs, and hard-coded local values. Before declaring release readiness, either remove them or identify them with closure state `待确认` or `未验证` and an actionable correction.
