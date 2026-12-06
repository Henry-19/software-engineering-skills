---
name: git-workflow-and-versioning
description: >-
  Governs trunk-based git workflows, atomic ~100-line commits, save-point commits,
  git worktrees for parallel tasks, and sole-author hygiene. Use when branching,
  committing, resolving merge conflicts, or isolating parallel worktrees.
license: MIT
---

# Git Workflow & Versioning

## Overview
Keeps repository history clean, bisect-friendly, and conflict-free using atomic commits, trunk-based branches, and isolated `git worktree` checkouts.

## When to Use
- **Use when:** Creating feature/phase branches, committing changes, isolating parallel tasks in worktrees, or preparing a PR.
- **NOT for:** Rewriting shared public history (`git push --force` on `main`).

## Core Process
1. **Isolate Work:** Use a short-lived branch (`feat/...`, `fix/...`, `phase/...`) or `git worktree add` for parallel tasks.
2. **Atomic Commits (~100 Lines):** Stage related changes only; commit at logical save points with clear imperative messages (see `references/eval-cases.md`).
3. **Attribution & Push:** Follow `references/shared/git-policy.md` (sole author, zero `Co-authored-by:`, standalone `git push`).

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Commit 1,500 lines across 20 files in one `wip` commit." | Giant commits break `git bisect` and hide bugs during review. Split into atomic commits. |
| "Chain `git add . && git commit && git push`." | Chained commands break prefix-based auto-approvals; run `git push` standalone. |

## Red Flags

- Force-pushing to `main` or committing `.env` / secrets.
- Appending `Co-authored-by:` or AI signature trailers.

## Verification

- [ ] `git status -s` is clean after commit, `git log -1` shows sole author, and `references/eval-cases.md` checks pass.
