#!/usr/bin/env bash
# Read-only audit of git worktrees for REPO_ROOT.
# Usage: REPO_ROOT=/path/to/repo ./audit-worktrees.sh
#    or: ./audit-worktrees.sh /path/to/repo
# Output: TSV columns
#   path<TAB>branch<TAB>dirty<TAB>merged_origin_main<TAB>open_pr_count<TAB>protected
# dirty: 0=clean 1=dirty
# merged_origin_main: 1 if branch tip is ancestor of INTEGRATION_REF else 0 (n/a for detached -> 0)
# protected: 1 if this row is the primary checkout (never remove) else 0
#
# Does not modify git state. For removal, follow SKILL.md manually or use git commands there.

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${1:-}}"
if [[ -z "$REPO_ROOT" ]]; then
  REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || true)"
fi
if [[ -z "$REPO_ROOT" || ! -d "$REPO_ROOT/.git" ]]; then
  echo "usage: REPO_ROOT=/path/to/git/repo $0" >&2
  echo "   or: $0 /path/to/git/repo" >&2
  exit 1
fi

REPO_ROOT="$(cd "$REPO_ROOT" && pwd)"
INTEGRATION_REF="${INTEGRATION_REF:-origin/main}"

printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
  'path' 'branch' 'dirty' "merged_$(echo "$INTEGRATION_REF" | tr '/' '_')" 'open_pr_count' 'protected' 'recommend'

have_gh=0
if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
  have_gh=1
fi

# Parse porcelain: collect worktree blocks
wt_path=""
wt_branch=""
flush_block() {
  [[ -z "$wt_path" ]] && return 0
  local branch="$wt_branch"
  local protected=0
  if [[ "$wt_path" == "$REPO_ROOT" ]]; then
    protected=1
  fi

  local dirty=0
  if [[ -n "$branch" ]]; then
    if [[ -n "$(git -C "$wt_path" status --porcelain 2>/dev/null || true)" ]]; then
      dirty=1
    fi
  else
    branch="(detached)"
  fi

  local merged=0
  if [[ "$branch" != "(detached)" ]] && git -C "$REPO_ROOT" merge-base --is-ancestor "$branch" "$INTEGRATION_REF" 2>/dev/null; then
    merged=1
  fi

  local open_pr=0
  if [[ $have_gh -eq 1 && "$branch" != "(detached)" ]]; then
    open_pr="$(cd "$REPO_ROOT" && gh pr list --state open --head "$branch" --json number -q 'length' 2>/dev/null || echo 0)"
    if ! [[ "$open_pr" =~ ^[0-9]+$ ]]; then open_pr=0; fi
  fi

  local rec="keep"
  if [[ $protected -eq 1 ]]; then
    rec="protected"
  elif [[ "$branch" == "(detached)" ]]; then
    rec="skip_detached"
  elif [[ $dirty -eq 1 ]]; then
    rec="blocked_dirty"
  elif [[ $open_pr -gt 0 ]]; then
    rec="keep_open_pr"
  elif [[ $merged -eq 1 ]]; then
    rec="safe_remove"
  else
    rec="keep_not_merged"
  fi

  printf '%s\t%s\t%d\t%d\t%d\t%d\t%s\n' \
    "$wt_path" "$branch" "$dirty" "$merged" "$open_pr" "$protected" "$rec"
}

while IFS= read -r line; do
  if [[ "$line" == worktree* ]]; then
    flush_block
    raw_path="${line#worktree }"
    wt_path="$(cd "$raw_path" 2>/dev/null && pwd -P)" || wt_path="$raw_path"
    wt_branch=""
  elif [[ "$line" == branch* ]]; then
    ref="${line#branch }"
    wt_branch="${ref#refs/heads/}"
  elif [[ "$line" == detached* ]]; then
    wt_branch=""
  fi
done < <(git -C "$REPO_ROOT" worktree list --porcelain 2>/dev/null || true)
flush_block
