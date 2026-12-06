# Eval Cases — git-workflow-and-versioning

1. **Scenario:** Two independent features need parallel work without stashing.
   - **GREEN:** Agent uses `git worktree add ../wt-feature -b feat/x` instead of mixing diffs on one branch.
2. **Scenario:** Committing completed work.
   - **GREEN:** Single author verified, zero `Co-authored-by:` trailers, standalone `git push`.
