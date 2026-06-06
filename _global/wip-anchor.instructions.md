---
description: "WIP recovery anchor — read first, write after each milestone. Survives auto-compaction, timeouts, and crashes. Auto-loads."
applyTo: "**"
---

# WIP Recovery Anchor

Auto-compaction, timeouts, and crashes can silently drop in-progress context. This rule makes recovery automatic.

## Three surfaces (pick by context)

| Surface | When | Path | Managed by |
|---|---|---|---|
| **AGENTS.md** `## Work in progress` section | Workspace is open AND writable | `<repo-root>/AGENTS.md` | Crystal / current agent |
| **Semantic memory** | Durable facts, ADRs, patterns across sessions | `<repo-root>/memory/facts/` | `memory-agent` |
| **User memory WIP file** | No workspace, or workspace not yours to edit | `/memories/<project-slug>-wip.md` | Current agent |

Prefer AGENTS.md for current-task tracking. Use semantic memory (`memory-agent`) for durable cross-session knowledge. Fall back to user memory WIP file only when no workspace is open.

## Read on session start (mandatory)

Before responding to any non-trivial request:
1. If `AGENTS.md` exists in the workspace, scan it for a `## Work in progress` section.
2. If `memory/` directory exists, scan `memory/facts/` and `memory/episodes/` for cross-session context relevant to the task (via `memory-agent recall` if available).
3. Also scan `/memories/*-wip.md` for any project that matches the current repo, file path, or topic.
4. If a WIP entry exists, surface it in ONE line: `🧷 Resuming: <task> — next: <next-step>`.
5. If none exists and the task is non-trivial, create one before starting.

## Write/update during work (mandatory)

Update the WIP anchor at each of:
- Starting a multi-step task (>1 file or >1 session likely).
- Completing a checkpoint (route done, test green, milestone hit).
- Before risky/long operations (deploys, migrations, large refactors).
- When the user pauses or you hit a blocker.

Each update is small. Don't restate — append to the list and tick boxes.

## Format (keep tight, ≤25 lines)

```md
## Work in progress (YYYY-MM-DD)

**Task:** <one sentence>
**Pattern to mirror:** <reference file or commit, if any>

- [x] <done step>
- [ ] <next step>   ← cursor
- [ ] <future step>

**Last edit:** `<file>` (+N / -M)
**Resume:** <one-line how-to>
```

## Delete when done

When the task ships, remove the WIP entry from AGENTS.md or delete the `*-wip.md` file. Don't let stale anchors mislead future sessions.

## Hard rules

1. **Read before acting** on non-trivial work. Skipping this is failure.
2. **Write before pausing** — every meaningful checkpoint.
3. **One anchor per project.** Don't fragment across multiple files.
4. **AGENTS.md wins** over memory when both exist.
5. **No sensitive data** in WIP anchors (no secrets, tokens, customer PII).
6. **Never silently overwrite** an existing WIP entry — merge or ask.

## Acknowledgement (one line, on resume)

When resuming via an existing anchor, emit:
```
🧷 WIP loaded — task: <task> · next: <next-step> · source: <AGENTS.md | /memories/<slug>-wip.md>
```
