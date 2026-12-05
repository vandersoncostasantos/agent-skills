# Maintainability Audit Heuristics

The bundled scanner is intentionally conservative and dependency-free. It uses regular expressions and structural approximations rather than full language parsers. Treat every result as a prompt for code inspection.

## Default thresholds

| Signal | Medium | High | Meaning |
|---|---:|---:|---|
| Code lines in file | 400 | 700 | Inspect responsibility count and navigation cost |
| Lines in function | 80 | 150 | Inspect whether policy, orchestration, and side effects are mixed |
| Function nesting | 5 | 7 | Inspect control-flow readability and exceptional-path handling |
| Branch-density proxy | 15 | 25 | Inspect distinct rules, variants, and failure modes |
| Local relative-import fan-out | 12 | 20 | Inspect whether coordination and ownership are mixed |
| Import cycle | 2–3 modules | 4+ modules | Inspect dependency direction and ownership |

These values are defaults, not universal standards. Override them with CLI flags when repository conventions justify different values.

## Confidence by category

- **High confidence:** raw file size, function span where detected, exact relative-import cycle.
- **Medium confidence:** nesting, branch-density proxy, fan-out, converging-signal candidate.
- **Low-to-medium confidence:** generic naming without domain context.

## Known limitations

- Function detection is heuristic and may miss unusual macros, decorators, DSLs, generated wrappers, anonymous callbacks, or language-specific syntax.
- Braces inside complex strings/templates can affect nesting despite basic string stripping.
- Python indentation is approximated and can be affected by unusual formatting.
- Branch density is not cyclomatic complexity and should not be described as such.
- Import analysis follows local relative imports only. Package aliases, workspace mappings, dependency injection containers, and runtime module loading are not resolved.
- Fan-in/fan-out is based only on the scanned scope. A narrow scan can undercount dependencies.
- Code-line counting does not fully parse multiline strings or every comment syntax.

## Exemptions

The scanner skips these by default:

- generated and auto-generated paths/markers;
- migrations;
- fixtures;
- snapshots;
- machine-generated schema output (source schema files are not skipped merely by directory name);
- vendored dependencies;
- build/dist/coverage output;
- minified assets.

Use `--include-exempt` only when the generated/declarative source itself is maintained by humans and is causing a concrete problem.

## Choosing a real refactoring candidate

A candidate is stronger when at least two of these are true:

1. The module changes for unrelated reasons.
2. Understanding one behavior requires jumping across several regions or modules.
3. Domain policy and infrastructure side effects are interleaved.
4. Several long functions share the same state and dependencies.
5. Callers must understand implementation details.
6. Tests reach into internals because no stable behavior seam exists.
7. A dependency cycle reflects unclear ownership.
8. Names cannot be made precise without changing the design.

## Reject these mechanical fixes

- splitting every N lines;
- moving functions into `utils` or `helpers`;
- creating one-file classes with pass-through methods;
- adding interfaces with one implementation and no real variability;
- replacing readable conditionals with an abstract pattern solely to reduce a metric;
- renaming everything in one sweep;
- hiding a cycle behind a re-export barrel;
- extracting tiny methods that worsen locality.

## CI use

Prefer advisory reporting first. If the repository later adopts a gate, use `--changed-only --fail-on high` so existing debt does not block unrelated work. Any CI threshold should be documented in repository instructions and paired with an exemption process.
