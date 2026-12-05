# Agent Skills

A small collection of coding-agent engineering workflows I wrote for daily production work — covering UI design craft, adversarial risk review, static maintainability analysis, and safe Git worktree cleanup.

Each skill follows the portable `SKILL.md` format (compatible with Claude Code, OpenAI Codex, OpenCode, Cursor, and other agent harnesses).

## Skills

| Skill | Purpose | Includes |
| :--- | :--- | :--- |
| [`expert-design-decomposition`](./skills/expert-design-decomposition/SKILL.md) | 6-stage UI & UX production pipeline that replaces one-shot "AI slop" with divergent concepts, design contracts, and screenshot-verified visual critique | Reference guides (`anti-slop-guide`, `artifacts-and-rubrics`, `landing-page-conversion`, `ux-and-visual-craft`) |
| [`adversarial-code-review`](./skills/adversarial-code-review/SKILL.md) | Low-cost adversarial attack pass using two read-only critics (Attacker + Breaker) for high-risk diffs touching auth, tenant isolation, PII, money, migrations, or concurrency | Risk classification rubric & strict verification protocol |
| [`maintainability-audit`](./skills/maintainability-audit/SKILL.md) | Evidence-backed maintainability audit combining a zero-dependency Python static analyzer (fan-out, nesting, decision density, JS/TS & Python import cycles) with architectural refactoring guidance | Python CLI (`scripts/maintainability_audit.py`), heuristics doc, unit tests |
| [`git-worktree-removal`](./skills/git-worktree-removal/SKILL.md) | Safe teardown workflow for linked Git worktrees and merged branches, checking dirty status, ancestor merge state, and open PRs before removing anything | Read-only audit script (`scripts/audit-worktrees.sh`) |

## Installation

Clone the repository and copy or symlink the skills you want into your agent's skills directory (for example `~/.claude/skills/`, `~/.codex/skills/`, or `~/.config/opencode/skills/`):

```bash
git clone https://github.com/vandersoncostasantos/agent-skills.git
mkdir -p ~/.claude/skills
for skill in expert-design-decomposition adversarial-code-review maintainability-audit git-worktree-removal; do
  ln -sfn "$PWD/agent-skills/skills/$skill" "$HOME/.claude/skills/$skill"
done
```

## Testing

Run the unit test suite for `maintainability-audit`:

```bash
python3 -m unittest discover -s skills/maintainability-audit/tests -v
```

Validate the worktree audit script syntax:

```bash
bash -n skills/git-worktree-removal/scripts/audit-worktrees.sh
```

## License

MIT — see [LICENSE](LICENSE).
