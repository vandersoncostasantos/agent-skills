---
name: maintainability-audit
description: "Audit a codebase or diff for maintainability risks such as oversized modules, long functions, deep nesting, high decision density, generic names, excessive local fan-out, and import cycles. Produces evidence-backed refactoring candidates without enforcing arbitrary file-size rules."
argument-hint: "[paths...] [mode:audit|plan|implement] [changed-only] [base:<git-ref>]"
---

# Maintainability Audit

Find code that is becoming expensive to understand or change, then distinguish real architectural problems from harmless size. This skill combines a deterministic, dependency-free scanner with architectural judgment.

The goal is not to make every file small. The goal is to improve **locality**, **naming**, **change safety**, and **clear ownership** while avoiding speculative abstractions.

## Modes

Parse these tokens from the arguments:

- `mode:audit` — default. Measure, inspect, and report. Do not edit code.
- `mode:plan` — produce an ordered refactoring plan with safety checks and bounded steps. Do not edit code.
- `mode:implement` — apply one explicitly selected, behavior-preserving refactor and verify it.
- `changed-only` — analyze the branch/local diff instead of the whole requested scope.
- `base:<git-ref>` — comparison base for `changed-only`; default `origin/main`.

Paths that are not mode tokens are the audit scope. Default to the repository root.

If the user asks only to "audit", "find spaghetti code", "find large files", or "assess maintainability", use `mode:audit`. Never interpret an audit request as authorization for a broad rewrite.

## Non-Negotiable Rules

1. **Metrics are signals, not violations.** A 900-line cohesive parser can be healthier than twelve pass-through files.
2. **Never split by line count alone.** Before extracting, identify distinct responsibilities, different change reasons, or a stable seam.
3. **Prefer repository vocabulary.** Read the closest `AGENTS.md`, `CONTEXT.md`, ADRs, contributing docs, and nearby naming conventions.
4. **Preserve behavior.** Refactoring must not silently change public contracts, error handling, ordering, persistence semantics, or side effects.
5. **Avoid speculative architecture.** Do not add interfaces, factories, repositories, strategies, or wrappers unless at least two real variants or callers justify the seam.
6. **Do not optimize generated code.** Generated clients, migrations, fixtures, snapshots, vendored code, and minified assets are exempt by default. Treat human-maintained declarative schema source as context-sensitive; never split it mechanically.
7. **Do not mass-rename.** Rename only when the new term is more precise and call sites/tests make the intent clear.
8. **Do not hide coupling.** Moving imports behind a pass-through module does not solve a cycle or ownership problem.
9. **Keep scope bounded.** In implementation mode, complete one refactoring candidate at a time.
10. **Report uncertainty.** Heuristic parsing can produce false positives; label them instead of overstating certainty.

## Tool

The bundled scanner requires Python 3.9 or newer and no third-party packages.

Use the bundled auditor first (from the skill directory or via its path):

```bash
python3 scripts/maintainability_audit.py --root <repo-root>
```

When the skill is installed inside a repository under `.agents/skills/`:

```bash
python3 .agents/skills/maintainability-audit/scripts/maintainability_audit.py --root .
```

Audit selected paths:

```bash
python3 <skill>/scripts/maintainability_audit.py \
  --root . \
  apps/api/src packages/domain/src
```

Audit only changed files:

```bash
python3 <skill>/scripts/maintainability_audit.py \
  --root . \
  --changed-only \
  --base origin/main
```

Generate a Markdown artifact:

```bash
python3 <skill>/scripts/maintainability_audit.py \
  --root . \
  --format markdown \
  --output /tmp/maintainability-audit.md
```

CI/advisory gate for high-severity findings:

```bash
python3 <skill>/scripts/maintainability_audit.py \
  --root . \
  --changed-only \
  --fail-on high
```

Default execution is non-blocking even when findings exist. `--fail-on` is opt-in because thresholds must not become blind architecture policy.

Run the skill's tests after changing the auditor:

```bash
python3 -m unittest discover \
  -s tests \
  -v
```

## What the Scanner Measures

The scanner currently supports common Python, JavaScript/TypeScript, JVM, Go, Rust, C-family, Ruby, PHP, Swift, Vue, and Svelte source extensions.

It reports:

- code-line count, excluding blank lines and obvious comments;
- long functions/methods;
- maximum function nesting;
- branch-density proxy from conditionals, loops, cases, catches, and boolean operators;
- exact generic module/function names such as `utils`, `helper`, or `manager`;
- local relative-import fan-out;
- local relative-import cycles for JavaScript/TypeScript and Python;
- convergence of multiple signals in the same module.

Read [references/heuristics.md](./references/heuristics.md) before changing thresholds or treating a finding as actionable.

## Workflow

### 1. Establish scope and intent

Determine:

- whole repository, subsystem, named paths, or changed files;
- language/framework conventions;
- whether the user wants an audit, plan, or implementation;
- the behavior that must remain unchanged;
- available tests and validation commands.

Read local instructions before running broad commands.

### 2. Run the deterministic scan

Prefer the smallest useful scope first. For large monorepos:

1. run `--changed-only` for the immediate work;
2. scan high-change or high-risk packages;
3. scan the full repository only when the user wants a baseline.

Capture the exact command and thresholds used.

### 3. Validate findings against the code

For every high-severity finding and every candidate you intend to recommend:

1. open the file and nearby tests;
2. identify its actual responsibility in domain language;
3. inspect callers and dependencies;
4. distinguish orchestration from mixed ownership;
5. check whether size is caused by generated/declarative/repetitive but stable content;
6. confirm whether names are genuinely ambiguous in context;
7. verify import cycles against the real module graph.

Drop findings that are demonstrably harmless. Downgrade uncertain findings rather than padding the report.

### 4. Rank candidates by maintenance cost

Prefer candidates where multiple signals converge:

- large module plus multiple long functions;
- repeated edits for unrelated reasons;
- domain rules mixed with infrastructure or transport concerns;
- circular imports plus unclear ownership;
- high fan-out plus extensive branching;
- generic names that force readers to inspect implementation;
- tests coupled to internals because no stable seam exists.

Do not prioritize a file merely because it is the largest.

### 5. Design the refactor

Use `codebase-design` when deciding module depth, interface size, seam placement, and dependency direction.

Use `domain-modeling` when naming or ownership depends on ambiguous business concepts.

A good candidate has:

- a responsibility that can be named precisely;
- a reason to change distinct from the surrounding code;
- a small interface that hides meaningful behavior;
- dependencies that point in a clear direction;
- tests that can exercise behavior through the interface.

Reject proposals that only move code, add pass-through layers, or create one interface per class.

### 6. Plan safe sequencing

For each selected candidate, state:

1. behavior/invariants to preserve;
2. characterization tests or existing coverage used as proof;
3. extraction/move/rename sequence;
4. callers affected;
5. narrow verification after each step;
6. rollback boundary;
7. expected maintenance benefit.

Prefer a series of independently verifiable steps over one large rewrite.

### 7. Implement only when authorized

In `mode:implement`:

1. select one candidate;
2. establish characterization coverage at the public seam;
3. make the smallest structural move that improves ownership/locality;
4. preserve external behavior and contracts;
5. run focused tests/type checks/lint;
6. run the auditor again on the affected scope;
7. simplify the current diff where warranted while preserving behavior;
8. run your repository's code-review gate before completion.

Do not continue into a second candidate merely because the first completed successfully.

## Interpretation Guidance

### Large files

Ask why the file is large:

- **Cohesive depth:** keep it together unless navigation or change isolation is genuinely poor.
- **Several change reasons:** split by responsibility.
- **Generated/declarative content:** exempt it or move generation/configuration concerns, not arbitrary chunks.
- **Framework convention:** respect the framework unless the convention itself is causing concrete harm.

### Long functions

Prefer:

- guard clauses for exceptional paths;
- named domain decisions;
- separation of pure policy from side effects;
- explicit orchestration steps;
- tables/maps only for real repeated variants.

Avoid chains of tiny private methods that force readers to jump around without hiding complexity.

### Generic names

A name is a problem when it hides ownership or domain intent, not merely because it uses a common suffix. Exact generic names are low-severity prompts for inspection.

### Import cycles

Resolve cycles by clarifying ownership and dependency direction. Common valid fixes include moving a policy to its natural owner, extracting a genuinely shared value/type, or introducing a real seam with multiple adapters. Avoid a new `common` module that becomes another dumping ground.

## Output Format

### Audit mode

Return:

1. **Scope and command** — paths, base ref, exclusions, thresholds.
2. **Summary** — scanned files, exemptions, severity counts.
3. **Validated findings** — severity, path/line, evidence, why it matters, confidence.
4. **Top candidates** — ranked by converging evidence and expected leverage.
5. **False positives/exemptions** — what was deliberately not recommended.
6. **Recommended next step** — one bounded investigation or plan.

### Plan mode

Add:

- target end state;
- step-by-step migration sequence;
- tests and verification per step;
- dependency/order constraints;
- rollback points;
- explicitly rejected alternatives.

### Implement mode

Add:

- exact files changed;
- invariant preserved;
- checks run and results;
- before/after audit evidence;
- review findings accepted, rejected, and fixed;
- remaining risks or follow-up candidates.

## Completion Standard

An audit is complete only when the reported high-priority candidates were inspected in context. A refactor is complete only when behavior is verified, the affected audit signals improved or were consciously accepted, and review reports no unresolved material issue.
