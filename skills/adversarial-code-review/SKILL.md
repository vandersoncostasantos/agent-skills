---
name: adversarial-code-review
description: "Low-cost adversarial attack pass (2 read-only critics, owner verifies) on a critical diff. Use only when explicitly asked (adversarial review, red team, attack this code) or before opening a PR whose diff changes authentication/authorization, tenant isolation (RLS, tenant context), encryption or PII/PHI handling, money (billing, payments, payouts, invoices), database migrations, concurrency (workers, queues, locks, idempotency, retries), or external provider writes (webhooks, third-party API mutations). Do not use for docs, config, tests-only, styling/UI-only, renames, or small low-risk diffs. Complements the repository's primary review gate; never replaces it."
---

# Adversarial Code Review

A cheap, bounded attack pass for diffs where a missed bug costs real money,
leaks sensitive data, crosses tenants or corrupts external provider state. Two
read-only critics try to break the change; the owner (you) verifies every
finding against the real code before anything is reported.

## Fit and relation to other review skills

- **Not the PR gate.** The repository's primary CI/review gate still runs first.
  This skill is a focused risk pass on top of it for critical diffs.
- **No duplicate coverage.** If another independent security/correctness review
  already covered the same head, do not run this. Prefer a broader multi-angle
  review when you need performance, contracts or test coverage beyond security
  and correctness.
- Explicit user request always runs, even outside the critical surfaces.

## Step 1 — Classify risk (decide before spending anything)

Run only if the request is explicit **or** the diff touches at least one
critical surface:

| Surface | Examples |
| --- | --- |
| Auth | staff / portal / admin guards, tokens, session handling |
| Tenant isolation | tenant context wrappers, RLS policies, tenant headers, cross-tenant queries |
| Sensitive data | encryption / hash lookup, national IDs, PHI/PII fields, tokens, logs with PII |
| Money | billing, invoices, payments, payouts, ledger balances |
| Schema | migrations, backfills, data-repair scripts |
| Concurrency | background workers, locks, retries, idempotency, outbox/sync loops |
| Provider writes | external provider writes, webhooks, and third-party mutations |

Otherwise stop and say why (one line). Trivial diffs (< ~20 lines of logic on a
critical surface) use `--light`.

## Step 2 — Scope

1. Committed branch diff against the PR base:
   `git diff --stat <base>...HEAD` then `git diff <base>...HEAD -- <paths>`,
   using `origin/main` (or the repository's PR base branch, fetched first).
2. Files the user named, if any.
3. Dirty work (`git diff`, `git diff --cached`) only when the patch is not
   committed yet.

Exclude lockfiles, generated types and snapshots. Never load the whole codebase.

Write a 3–5 line **intent packet**: what should change, what must stay the same,
and the critical surfaces touched. If you inferred intent, say so.

## Step 3 — Mechanical checks first

Reuse results already produced for the same head in this session; do not rerun.
Otherwise run the project's lint, typecheck and tests for the changed files,
keeping full logs out of context.

Blocking failures end the skill: report them; critics on broken code waste spend.

## Step 4 — Two critics, in parallel, read-only

Spawn exactly two fresh leaf agents with the same scope and intent packet.

- Claude Code: `Agent` with `model: "sonnet"`, foreground, both calls in one
  message. For `--security` or money/tenant/auth diffs inherit the session model.
- Codex: `spawn_agent` with a lower reasoning effort; wait for both.
- Other runtimes: the cheapest capable model available.

Shared rules for both prompts (paste verbatim):

> You are a read-only reviewer. Do not edit, stage, commit, run migrations or
> call external services. You may read changed files and their direct callers
> and callees to confirm an attack. Report only problems you can tie to a
> concrete input, state or sequence. No praise, no style, no rewrites, no
> output, at most 8 lines, nothing else. Never quote sensitive user data, credentials or tokens.
> Output, at most 8 lines, nothing else:
> `[Critical|Major|Minor] path:line — defect — failure scenario (input/state → wrong result)`
> If nothing survives, output `NONE`.

**Critic A — Attacker (security / trust boundaries).** Break the change: auth or
authorization bypass, cross-tenant read/write, RLS bypass, missing or null
tenant context, plaintext PII/PHI in storage, logs or responses, injection,
unsafe defaults, trusting provider or client input, secrets exposure.

**Critic B — Breaker (correctness / failure paths).** Make it fail or return
wrong results: boundaries, null/empty, timezone and date edges, duplicate or
reordered events, retries and partial failure, races between workers or
requests, non-idempotent writes, swallowed errors, money rounding, migration
on existing rows.

`--light`: one critic carrying both briefs, still max 8 lines.
`--security`: both critics take the Attacker brief, split by surface
(A: auth + tenant, B: data + provider inputs).

## Step 5 — Owner verifies (this replaces a separate judge)

Treat critic output as leads. For each one:

1. Read the real code path and adjacent files; check the failure scenario
   actually happens (types, guards, DB constraints, callers).
2. Drop duplicates, speculative edges, intended behavior and anything already
   handled elsewhere.
3. Keep only Critical/Major unless the user asked for everything.

Report:

```
Adversarial review — base <sha> / head <sha> — critics: <models> — checks: <summary>
Confirmed:
- [Critical|Major] path:line — defect — failure scenario — evidence (what you read)
Rejected: <n> (one-line reason each, only if asked or if a Critical was rejected)
Verdict: Must fix before merge | Fix recommended | Ship with notes
```

## Step 6 — Stop

- One round. No re-run for a cleaner result. A critic timeout is missing
  evidence, not a pass: say so.
- Read-only by default. If the task already authorizes fixes (e.g. preparing a
  PR), fix confirmed blockers under the project's TDD rules, rerun affected
  checks and review only the correction plus its interactions.
- When a PR exists or is about to be opened, record base/head, method, verdict
  and each finding's disposition in the PR's review evidence section.

## Cost rules (never violate)

- At most 2 critics, no separate judge, no nested reviewers.
- Diff-first scope; adjacent reads only to confirm an attack.
- Strict 8-line output per critic.
- Skip non-critical diffs; skip when equivalent coverage exists for the head.
