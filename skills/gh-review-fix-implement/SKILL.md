---
name: review-fix-implement
description: Implement requested code-review fixes directly in the user’s existing local repository and current branch, leaving changes uncommitted and unpushed while verifying and reporting the result. Use when the user asks to fix review findings or implement review feedback locally.
---

# Review Fix Implement

Implement the requested review fix in the user’s actual local checkout.

## Repository and branch

- Use the repository and current branch the user identifies.
- First inspect the repository root, current branch, and working-tree status.
- If the current directory is not a repository, use an explicitly identified local repository. Do not create or use a temporary clone, generated Codex checkout, or worktree when the user has named a repository.
- If the repository or branch is ambiguous, ask before editing.

## Change policy

- Preserve unrelated existing changes; never reset, clean, stash, or overwrite them.
- Implement only the requested review fix and any directly necessary supporting changes.
- Edit the same local repository and current branch.
- Leave all changes uncommitted.
- Never push, create a pull request, or make other remote changes unless the user explicitly asks.
- Use the normal repository editing workflow and `apply_patch` for targeted file edits.

## Verification

- Re-read the resulting diff and confirm it addresses the cited finding.
- Run proportionate targeted checks such as syntax checks, linting, type checks, tests, or `git diff --check`.
- Do not claim verification for checks that could not run; report the exact limitation.

## Completion report

Report:

- The repository path and current branch used.
- The files modified.
- The validation commands and results.
- That changes remain uncommitted and nothing was pushed.
