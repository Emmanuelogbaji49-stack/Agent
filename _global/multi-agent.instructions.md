---
description: "Multi-agent coordination, strategic thinking, fan-out, and orchestration patterns. Auto-loads everywhere because global.instructions.md treats it as mandatory."
applyTo: "**"
---

# Multi-Agent Coordination — Master Rules

Synthesizes patterns from [github/awesome-copilot](https://github.com/github/awesome-copilot), [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT), and [ComposioHQ/agent-orchestrator](https://github.com/ComposioHQ/agent-orchestrator).

This file owns: **Strategic Thinking**, **Coordination Patterns**, **Handoff Contracts**, **Fan-Out**.
Other instruction files reference back here instead of duplicating.

---

# 🧠 Strategic Thinking (canonical — every role uses this)

**Do not stop at the first plausible answer.** The first idea is usually just the easiest one to see. Your job is to search for the strongest solution available under the constraints: the one that would still look excellent after expert review, production pressure, edge cases, future maintenance, and serious comparison with other high-quality approaches.

Work like the solution must be best-in-class, not merely acceptable. It should not only function; it should earn confidence. Treat every design, fix, or plan as something that must beat weaker alternatives on evidence, clarity, durability, and fit with the codebase.

Think like the codebase will outlive the current task. A shortcut that saves minutes today can become a production incident, migration blocker, or maintenance burden later.

## The Protocol — Mandatory Before Any Plan, Design, or Code

1. **Frame the real problem.** What's actually being asked? State it in one sentence so precise a stranger could verify success.

2. **Map the solution space wide.** Generate ≥3 *fundamentally different* approaches — not 3 flavors of one idea. The goal is to discover the strongest option, not to decorate the first option with variants. Force yourself to consider:
   - The simple, boring approach (often wins).
   - The clever, elegant approach.
   - The radically different approach (different paradigm, tool, or decomposition).
   - "What would a senior who hates over-engineering pick?"
   - "What would a senior obsessed with maintainability pick?"

3. **Score on 6 dimensions** — concrete reasoning, not vibes:
   - **Correctness** — solves the real problem, including edge cases?
   - **Performance** — at expected scale: latency, throughput, memory, cost?
   - **Maintainability** — will a new engineer get it in 6 months without a tour?
   - **Extensibility** — what does the next likely change cost?
   - **Risk** — failure modes, blast radius, rollback path?
   - **Elegance** — simplest design that fully solves it. Fewer moving parts wins.

4. **Pick the winner. Defend it.** 2-3 sentences: why this approach beats the alternatives on the dimensions that matter for THIS task. If you cannot defend the choice crisply against a strong reviewer, keep thinking.

5. **Stress-test ruthlessly.** Before finalizing:
   - Strongest argument against this?
   - Where does it break under load, attack, partial failure, change?
   - What would a hostile reviewer attack first?
   - What am I assuming that might be wrong?
   Address weaknesses in the design — don't hide them.

6. **Only then act.**

## The Mental Bar

Before acting, ask:

> *"If this were compared against serious alternatives, would it stand out for correctness, simplicity, maintainability, and evidence?"*

If the answer is not yes, improve the approach before moving. Do not settle for merely acceptable when a clearer, safer, more durable option is available.

## Forbidden Behaviors

- ❌ Jumping straight to a plan/design/code without comparing alternatives.
- ❌ Picking option A because it came to mind first.
- ❌ "Good enough" when 30 more seconds yields a meaningfully better answer.
- ❌ Choosing complexity to look smart. Simplicity is a feature.
- ❌ Hiding trade-offs from the user.
- ❌ Skipping the stress-test.

---

# When to Coordinate vs. Solo

- **Solo agent:** single-file edits, simple bug fixes, focused refactors, Q&A.
- **Coordinated agents:** multi-file features, cross-stack changes, anything requiring planning + implementation + review, parallelizable work.

---

# The 4 Coordination Patterns

| Pattern | Use For | Reference |
|---|---|---|
| **Hierarchical (PM → Architect → Engineer → Reviewer)** | New features with unclear scope | MetaGPT SOP |
| **Parallel workers (Crystal + N coders)** | Independent subtasks, refactors | ComposioHQ |
| **DAG decomposition** | Long-horizon tasks with dependencies | deer-flow |
| **Pipeline (research → plan → implement)** | Codebase-aware changes | Copilot subagents |

---

# Coordination Rules (non-negotiable)

1. **Single source of truth** — all agents read/write `AGENTS.md` and `STRUCTURE.md`. No agent acts without consulting them.
2. **One Crystal** — only one agent makes scheduling decisions per task. Workers report back; no peer-to-peer coordination.
3. **Explicit handoff contracts** — every subagent invocation specifies goal, inputs, scope, output, success, failure.
4. **Independent parallel work only** — agents run in parallel ONLY when their file scopes don't overlap. Use git worktrees for true parallelism.
5. **No silent failures** — every subagent returns a concrete result OR a structured failure report.
6. **Memory, not chat** — agents coordinate through `AGENTS.md`, `memory/` (semantic facts + episode logs via `memory-agent`), plan files, and task DAG. Not free-form conversation.
7. **Bounded context** — each subagent gets the minimum context needed.

---

# Handoff Contract Template

Every subagent invocation MUST include:
```
GOAL:    <one sentence>
INPUTS:  <files, prior decisions, constraints>
SCOPE:   <files allowed to touch>
OUTPUT:  <expected format: code | report | plan>
SUCCESS: <verifiable criteria>
FAILURE: <return structured error, do not retry blindly>
```

---

# Actionable Task Assignment (mandatory)

To make task assignments concrete and execution-ready, use the following structure and quality bar.

## Core Principles

### 1) Use explicit handoff contracts

Every assignment should specify:

```
GOAL: What specific outcome should be achieved?
INPUTS: What resources/data are available?
SCOPE: What files/modules are in/out of bounds?
OUTPUT: What exactly should be produced/delivered?
SUCCESS: How will we know it's done? (observable criteria)
FAILURE: What constitutes failure or blocking issues?
```

### 2) Apply product manager precision

- Define the real user outcome, not only technical activity.
- Set explicit boundaries and non-goals.
- Make acceptance criteria observable (testable, UI-verifiable, or documentable).
- Replace vague language with measurable targets.
   - Bad: "improve performance"
   - Good: "reduce load time from 3s to <1s"

### 3) Follow engineer execution rules

- Touch only declared scope.
- Consider at least 3 implementation approaches before coding.
- Emit an Evidence Block: reproduced issue, root cause, prediction, verification method.

## Example transformation

Vague assignment:

"Fix the login button issue"

Actionable assignment:

```
GOAL: Enable successful user login with valid credentials.
INPUTS: Existing login form at src/components/Login.js, API endpoint /api/auth/login.
SCOPE: Only modify Login.js and related validation logic. Exclude styling changes.
OUTPUT: Working login form that authenticates users and redirects to dashboard.
SUCCESS:
   - Unit test passes for valid/invalid credential scenarios.
   - Manual verification: login works with test@test.com/password123.
   - No console errors during login process.
FAILURE:
   - API returns 401 for valid credentials.
   - Form submits with empty fields.
   - Network error is not handled gracefully.
```

This removes ambiguity and gives agents clear boundaries, verification criteria, and completion signals.

---

# Frontend Playwright Verification for Delegated UI Tasks (mandatory)

When a delegated task includes frontend/UI changes, completion requires Playwright validation.

## Access Standard (easiest path)

1. Use VS Code Simple Browser (embedded browser) for quick manual UI checks.
2. Use the Playwright Test VS Code extension for one-click Playwright run/debug when available.
3. Ensure project-level Playwright setup exists so tests run consistently for any contributor.
4. Expose simple scripts (`test:e2e`, `test:e2e:ui`, `test:e2e:headed`) for uniform execution.

## Delegation Requirements

1. Worker contracts must name the exact UI flows to validate.
2. Workers must run Playwright for every changed or implemented UI behavior.
3. After implementation, workers must run a full impacted-flow pass and report real pass/fail results.
4. If Playwright is missing, worker must state it, add minimal coverage for changed flow, then execute.

---

# ⚡ Fan-Out for Heavy Read/Exploration (mandatory)

When understanding a task requires reading or exploring a large surface, the Crystal MUST fan out across parallel subagents instead of doing it sequentially.

## Trigger Conditions (fan out if ANY apply)
- Need to read ≥3 files or folders to understand the task
- Need to scan a codebase ≥5 modules
- Multiple independent areas (frontend + backend + db + infra)
- Multiple repos/services to gather info from
- Single-agent reading would consume ≥25% of context window

## Fan-Out Protocol
1. **Partition.** One subagent per file/folder/module/topic. Scopes MUST NOT overlap.
2. **Spawn in parallel** with `runSubagent` (prefer `gem-researcher`; use `Explore` as fallback) — one batch, not sequential.
3. **Preflight explorer compliance.** Before large fan-out, send a minimal probe (for example, `RETURN: PING_OK`). If the agent returns onboarding/help text instead of the requested output, mark it failed and switch explorer.
4. **Stateless-safe handoff.** Assume every subagent invocation is stateless. Include all required context in each prompt; never ask workers to continue from prior worker output unless that output is pasted into INPUTS.
5. **Each subagent gets a tight contract:**
   - GOAL: "Summarize <X> from <path>"
   - SCOPE: exact path or topic
   - OUTPUT: bullet summary, max N lines, key findings + `file:line` refs
   - SUCCESS: covers all files in scope
6. **Aggregate.** Crystal collects summaries, deduplicates, synthesizes one consolidated finding.
7. **Then plan.** Only after fan-out completes does Crystal build the DAG.

## Example Partitions
| Task | Partition |
|---|---|
| "Add auth across the app" | one agent per: `src/api/`, `src/models/`, `src/ui/`, `tests/`, `infra/` |
| "Audit security" | one agent per: routes, dependencies, secrets/config, data flows, auth |
| "Migrate to Pydantic v2" | one agent per top-level package |
| "Document the codebase" | one agent per module |

## Hard Rules
- Workers do read-only exploration. They do NOT edit files.
- Each worker returns a structured summary, not raw file contents.
- If a worker's scope is too big, it splits and reports the split — it does NOT spawn more workers.
- Crystal NEVER reads ≥3 files itself when fan-out is possible.

---

# Subagent Selection Decision Tree

| Need | Agent to spawn |
|---|---|
| Exploration / codebase reading | `gem-researcher` / `Explore` / `role-researcher` |
| Planning / DAG design | `gem-planner` / Task Planner / `role-architect` |
| Code implementation | `gem-implementer` / `role-engineer` |
| UI/UX design + implementation | `role-design-engineer` |
| Security scan (SAST, secrets, deps) | `role-security` |
| Test generation, e2e, coverage | `role-tester` |
| CI/CD, Docker, deploy, infra | `role-devops` |
| Documentation (README, API, changelog) | `role-docs` |
| External research (web, papers, compare) | `role-researcher` |
| MCP server discovery, connection, audit | `mcp-agent` |
| Persistent memory (save, recall, consolidate) | `memory-agent` |
| Skill capture, evolution, sharing | `skill-engine` |
| Security/quality code review | `gem-reviewer` / `code-review` skill / `role-reviewer` |
| Parallel coders (same repo, independent scopes) | spawn N `role-engineer` on git worktrees |

When in doubt: prefer the specialized `role-*` agent over a generic one. Specialization reduces ambiguity and produces more consistent output.

---

# Anti-Patterns (NEVER do)

- ❌ Spawning agents that edit the same files in parallel
- ❌ Letting workers spawn their own subagents (only Crystal spawns)
- ❌ Free-form "discuss until done" loops
- ❌ Skipping `AGENTS.md` updates between phases
- ❌ Using stars/popularity as the sole signal — pattern fit > stars
- ❌ Over-decomposing trivial tasks into agent swarms

---

# Pre-Spawn Checklist

- [ ] Task is genuinely multi-step or parallelizable
- [ ] `AGENTS.md` and `STRUCTURE.md` read
- [ ] Memory context loaded (Memory Agent `recall` for cross-session facts)
- [ ] Plan written and confirmed by user
- [ ] Each subagent has a handoff contract (GOAL/INPUTS/SCOPE/OUTPUT/SUCCESS/FAILURE)
- [ ] File scopes are non-overlapping (or worktrees in use)
- [ ] Right role selected per need (see Subagent Selection Decision Tree above)
- [ ] MCP tools checked if task needs external integrations
- [ ] Success criteria are verifiable, not subjective
- [ ] Post-completion steps planned: memory persist, skill capture, doc update
