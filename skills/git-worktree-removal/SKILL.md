---
name: git-worktree-removal
description: "Safely remove merged or stale git worktrees and fully merged local branches."
---

# Git worktree removal (safe cleanup)

## Overview

Remove **linked** git worktrees whose branches are already integrated into the default base (usually `origin/main`) and are not tied to an **open** pull request—without touching the primary repository checkout or trees with local changes.

**Announce at start:** "I'm using the git-worktree-removal skill to audit and clean worktrees safely."

Optional helper (read-only audit): run `scripts/audit-worktrees.sh` from this skill directory with `REPO_ROOT` set to the repository root (see script header).

## Preconditions

- Shell at or under the target repository (or `cd` to repo root first).
- `git` available.
- For open-PR detection: `gh` authenticated (`gh auth status`) and repo is a GitHub clone; if `gh` is missing, skip open-PR checks and **do not remove** worktrees unless the user explicitly confirms without PR data.

## Configuration (defaults)

| Variable | Default | Meaning |
|----------|---------|---------|
| Remote | `origin` | Used for `git fetch` and remote-tracking refs |
| Integration branch | `origin/main` | Ancestor check: branch tip merged into this ref |
| Open PR remote | inferred by `gh` | `gh pr list` uses repo from `origin` URL |

If the repo uses `master` or another default, substitute after verifying: `git symbolic-ref refs/remotes/origin/HEAD` or ask the user.

## Procedure (execute in order)

### 1. Resolve repository root

```bash
git rev-parse --show-toplevel
```

If this fails, stop: not a git worktree.

Set `REPO_ROOT` to that path. Run all subsequent `git` commands with `-C "$REPO_ROOT"` unless you `cd` there once.

### 2. Refresh remote-tracking branches

```bash
git -C "$REPO_ROOT" fetch origin --prune
```

If the user names a different remote, use it consistently below.

### 3. Enumerate worktrees

```bash
git -C "$REPO_ROOT" worktree list -v
```

Build a table: **path**, **HEAD (short)**, **branch** (or `detached` if no branch in brackets).

### 4. Identify the protected worktree (never remove)

From `REPO_ROOT`:

```bash
git -C "$REPO_ROOT" rev-parse --git-dir
```

For a normal non-bare repo this is usually `.git` relative to `REPO_ROOT`. The **primary checkout** is the worktree whose path is `REPO_ROOT` (the directory containing that git dir). **Never** run `git worktree remove` on that path.

Also **skip** (unless the user explicitly opts in): detached HEAD worktrees where the branch name cannot be determined reliably.

### 5. Classify each non-primary worktree

For each other row with a **branch name** (not detached):

1. **Dirty working tree**

   ```bash
   git -C "<worktree-path>" status --porcelain
   ```

   If output is non-empty: mark **blocked — dirty**; do not remove.

2. **Merged into integration branch**

   ```bash
   git -C "$REPO_ROOT" merge-base --is-ancestor "<branch>" origin/main
   ```

   Exit code `0` means the branch tip is an ancestor of `origin/main` (fully merged into that ref). Exit non-zero: mark **keep — not merged** (unless user overrides base ref).

3. **Open pull request** (when `gh` works inside `REPO_ROOT`)

   ```bash
   gh pr list --state open --head "<branch>" --json number,title
   ```

   If the JSON array is non-empty: mark **keep — open PR** (unless user explicitly requests removal anyway).

4. **Remote branch note** (informational only)

   ```bash
   git -C "$REPO_ROOT" ls-remote --heads origin "<branch>"
   ```

   Do **not** delete remote branches unless the user explicitly asks (e.g. `git push origin --delete "<branch>"`).

**Removal candidate:** merged (step 2) **and** clean (step 1) **and** (no open PR from step 3 **or** user waived PR check).

### 6. Remove worktrees and delete local branches (candidates only)

Order matters: remove the worktree first, then delete the branch from the main checkout.

```bash
git -C "$REPO_ROOT" worktree remove "<worktree-path>"
```

Use `--force` only if the user explicitly approves (e.g. locked generated files); default is **without** `--force`.

After removal, if the branch is safe to drop:

```bash
git -C "$REPO_ROOT" branch -d "<branch>"
```

Use `-D` only on explicit user request (unmerged or force delete).

### 7. Housekeeping

```bash
git -C "$REPO_ROOT" worktree prune -v
```

Optionally remove **empty** directories under `.worktrees/` (or `worktrees/`) that are not registered worktrees—only when `rmdir` would succeed on an empty dir; do not delete non-empty trees.

### 8. Report

Deliver a markdown table:

| Path | Branch | Action | Reason |
|------|--------|--------|--------|
| ... | ... | Kept / Removed / Blocked | dirty / open PR #N / not merged / merged + clean |

List any `origin/<branch>` still present for removed merged work, and remind the user remote deletion is optional.

## Red flags

**Never:**

- Remove the primary `REPO_ROOT` worktree.
- Remove a worktree with a non-empty `git status --porcelain` without user override.
- Assume a branch is abandoned when an open PR exists (unless user confirms).
- Symlink or install skills into `~/.cursor/skills-cursor/` (Cursor reserved).

**Always:**

- `fetch --prune` before merge checks.
- Prefer `gh` for open PR signal when available.
- Remove worktree before `git branch -d`.

## Installation (symlinks)

To expose the skill to local coding agents, symlink `skills/git-worktree-removal` from your clone into each tool's skills folder (`~/.cursor/skills/`, `~/.codex/skills/`, `~/.claude/skills/`, `~/.config/opencode/skills/`):

```bash
mkdir -p "<tool-skills-dir>" && ln -sfn "/path/to/agent-skills/skills/git-worktree-removal" "<tool-skills-dir>/git-worktree-removal"
```

## Scope note

This skill covers safe **teardown** of linked worktrees only; creation and directory conventions live in each repository's own worktree workflow.
