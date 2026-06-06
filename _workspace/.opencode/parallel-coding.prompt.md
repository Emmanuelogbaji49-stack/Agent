---
agent: "agent"
description: "Spawn N coding agents in parallel using git worktrees. ComposioHQ-style."
---

# Parallel Coding — Git Worktrees Pattern

Adapted from [ComposioHQ/agent-orchestrator](https://github.com/ComposioHQ/agent-orchestrator). Use when multiple independent code changes can be made simultaneously to the same repo.

## Parallel Execution Mindset

Parallel coding is not a speed trick; it is a risk-management pattern. Use it only when the decomposition makes each worker independent, verifiable, and easy to integrate. The best parallel plan reduces elapsed time without increasing merge risk, hidden coupling, or review confusion.

If independence is unclear, choose sequential execution. A slower clean integration beats a fast pile of conflicting branches.

## When to Use
- ≥2 independent tasks (no shared file edits)
- Tasks are large enough that serial execution would be slow
- You have tests that can verify each task independently

## When NOT to Use
- Tasks share files → use sequential execution
- Codebase < ~5 files → overhead exceeds benefit
- No test suite → you cannot verify parallel results

## Setup (Crystal runs once)

```pwsh
# From repo root
$baseBranch = git rev-parse --abbrev-ref HEAD
$tasks = @("T3a-api", "T3b-ui", "T3c-db")

foreach ($task in $tasks) {
    git worktree add "../wt-$task" -b "agent/$task"
}
```

## Per-Worker Handoff Contract

```
GOAL:     <one sentence>
WORKTREE: ../wt-T3a-api
BRANCH:   agent/T3a-api
SCOPE:    src/api/**, tests/api/**
OUTPUT:   commits on the branch + structured report
SUCCESS:  pytest tests/api/ passes; ruff clean; pyright clean
FAILURE:  return STATUS=blocked with reason; do not push
```

## Worker Protocol (each agent)
1. `cd` into your worktree.
2. Read your scope files only.
3. Implement + test (follow `role-engineer.prompt.md`).
4. Run: `pytest <your-tests>`, `ruff check .`, `pyright`.
5. Commit on your branch. Do NOT push.
6. Return structured report to Crystal.

## Merge Protocol (Crystal runs after all workers report)

```pwsh
git checkout $baseBranch
foreach ($task in $tasks) {
    git merge --no-ff "agent/$task"
    if ($LASTEXITCODE -ne 0) { Write-Host "CONFLICT in $task — STOP"; break }
}
# Run full test suite on integrated result
pytest
```

## Cleanup

```pwsh
foreach ($task in $tasks) {
    git worktree remove "../wt-$task"
    git branch -D "agent/$task"   # only after merge succeeds
}
```

## Failure Modes & Mitigations

| Failure | Mitigation |
|---|---|
| Worker touches out-of-scope file | Reviewer catches; Crystal re-spawns with stricter scope |
| Two workers' merges conflict | Crystal resolves manually OR re-plans with non-overlapping scope |
| Worker pushes accidentally | Pre-flight: ensure branches do not match push protection rules |
| Tests pass per-branch but fail integrated | Add integration test layer; run on merged result, not per-worker |

## Hard Rules
- Workers NEVER push. Only the Crystal integrates.
- Workers NEVER touch files outside their declared scope.
- One worker = one branch = one worktree. No sharing.
- All workers run the same lint/type/test gates before reporting done.
