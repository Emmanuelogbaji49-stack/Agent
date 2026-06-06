# Multi-Agent Coordination Kit

Production-grade coordination for Copilot. Synthesized from MetaGPT, ComposioHQ, awesome-copilot, deer-flow.

## Installation (already done)

All files are installed in `~/.config/opencode/` — globally available in **every** workspace:

| File | Purpose |
|------|---------|
| `crystal.prompt.md` | Orchestrator — `/crystal` or `#crystal.prompt.md` |
| `full-audit.prompt.md` | Full project audit across 12+ lanes — `/full-audit` |
| `role-pm.prompt.md` | PRD generation |
| `role-architect.prompt.md` | Technical design (no code) |
| `role-engineer.prompt.md` | Scoped implementation + tests |
| `role-design-engineer.prompt.md` | Senior design+implementation mode |
| `role-reviewer.prompt.md` | Read-only audit (OWASP + quality) |
| `role-security.prompt.md` | Security & safety: SAST, secret scanning, dependency audit |
| `role-tester.prompt.md` | Testing & QA: test generation, e2e, visual regression |
| `role-devops.prompt.md` | DevOps & infra: CI/CD, Docker, deploy, secrets |
| `role-docs.prompt.md` | Documentation: README, API docs, changelogs |
| `role-researcher.prompt.md` | Research: web, codebase, papers |
| `mcp-agent.prompt.md` | MCP broker: discover/connect/serve |
| `memory-agent.prompt.md` | Persistent memory: cross-session facts, episodes |
| `skill-engine.prompt.md` | Self-improvement: skill capture, evolution, sharing |
| `parallel-coding.prompt.md` | Git-worktrees parallel pattern |
| `3d-design.prompt.md` | 3D design workflow |
| `3d-scroll-tooling.prompt.md` | Research slash for 3D/scroll tooling |
| `project-checklist.prompt.md` | Pre-submit project checklist |
| `azurecosmosdb-datamodeling.prompt.md` | Azure Cosmos DB data modeling |
| `global.instructions.md` | Core rules: Resume Protocol, Verification, Pre-Submit Checklist |
| `multi-agent.instructions.md` | Master rules: Strategic Thinking, coordination, fan-out |
| `wip-anchor.instructions.md` | WIP recovery anchor — survives auto-compaction and crashes |
| `python.instructions.md` | Python conventions (strict typing, pytest, async) |
| `design-stack-2026.instructions.md` | Canonical UI/design stack 2026 |
| `design-quality-2026.instructions.md` | Design quality canon |
| `design-content-2026.instructions.md` | Content & UX writing canon |
| `awesome_design.instructions.md` | UI/UX design patterns |
| `open-source-3d-motion-stack.instructions.md` | 3D/scroll/motion tooling stack |
| `3d-scroll-tooling.instructions.md` | 3D/WebGL/scroll tooling selection |
| `agent_skills.instructions.md` | Agent engineering patterns |
| `tiny_tracer.instructions.md` | API tracing / binary analysis |

## How to Use

### Quick start

```
/crystal Add OAuth login to the FastAPI app
```

Crystal will:

1. Load memory context (Memory Agent `recall`)
2. Read instructions → `AGENTS.md` → `STRUCTURE.md`
3. Enhance prompt + confirm with you
4. Research GitHub for proven patterns (≥3 references, or delegate to Researcher Agent)
5. Fan out for codebase exploration if reading ≥3 files
6. Apply Strategic Thinking (≥3 approaches, 6 dimensions)
7. Build DAG with full role set → confirm with you
   — PM, Architect, Security, MCP, Engineer(s), Tester, DevOps, Reviewer, Docs, Memory, Skill Engine
8. Integrate, run tests/lint/type-check, security scans, e2e
9. Persist episode (Memory Agent), capture skills (Skill Engine)
10. Run the pre-submit checklist before declaring done

### Manual role invocation

Reference any role directly when you only need that phase:

```
#role-architect.prompt.md Design caching for src/api/users.py
```

### New agents (v2)

| Slash | Agent | What it does |
|---|---|---|
| `/mcp` | MCP Agent | Discovers, connects, and brokers MCP servers/tools. `discover`, `connect`, `serve`, `bridge`, `audit` |
| `/memory` | Memory Agent | Persistent cross-session memory. `save`, `recall`, `forget`, `consolidate` |
| `/skill` | Skill Engine | Self-improvement loop: captures, evolves, and shares reusable skills. `capture`, `evolve`, `search`, `share` |
| `/security` | Security Agent | SAST (Semgrep), secret scanning (Gitleaks), dependency audit (Trivy). `scan`, `audit-deps`, `secrets`, `sast`, `policy` |
| `/test` | Tester Agent | Test generation, e2e (Playwright), visual regression. `generate`, `run`, `coverage`, `e2e`, `visual` |
| `/devops` | DevOps Agent | CI/CD, Docker, deploy, secrets, logging. `init`, `ci`, `docker`, `deploy`, `plan` |
| `/docs` | Docs Agent | README, API docs, changelogs, architecture docs. `generate`, `readme`, `api`, `changelog`, `audit` |
| `/research` | Research Agent | Web/codebase/paper research with structured synthesis. `web`, `codebase`, `papers`, `compare` |

### Full project audit

Use the full-audit prompt when you want one controlled audit run across repository mapping, static analysis, PR-style review, autonomous diagnosis, issue repair planning, local fix loops, large-change planning, runtime error diagnosis, and AI-specific risk scanning.

```
#full-audit.prompt.md /full-audit .
```

### Parallel coding

Crystal picks `parallel-coding.prompt.md` automatically when ≥2 independent file scopes exist.

## Source Patterns

| Pattern                                  | Source                                                                            |
| ---------------------------------------- | --------------------------------------------------------------------------------- |
| SOP roles (PM/Arch/Eng/Reviewer)         | [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT)           |
| Git-worktree parallel coders             | [ComposioHQ/agent-orchestrator](https://github.com/ComposioHQ/agent-orchestrator) |
| `.instructions.md` + `.prompt.md` format | [github/awesome-copilot](https://github.com/github/awesome-copilot)               |
| Subagent + skills + handoff contracts    | [bytedance/deer-flow](https://github.com/bytedance/deer-flow)                     |

## Design Principles

1. **Single source of truth** — every concept has one canonical home. No duplication across files.
2. **One Crystal per task** — no peer-to-peer coordination.
3. **Memory over chat** — coordination via `AGENTS.md` and structured artifacts.
4. **Bounded scope** — every spawn has precise SCOPE and SUCCESS criteria.
5. **Read first, edit second** — every agent reads instructions + project docs before acting.
6. **Fail loud** — workers return structured failures, never improvise.
7. **Strategic thinking always** — ≥3 approaches, 6 dimensions, best-in-class under serious comparison.
