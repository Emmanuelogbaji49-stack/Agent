---
agent: "agent"
description: "Scaffold a stage-gated PROJECT_CHECKLIST.md and matching .github/ISSUE_TEMPLATE/ files for web & mobile projects."
---

# /project-checklist — Scaffold the Project Lifecycle Files

You are asked to drop a reusable project-lifecycle checklist into the **current workspace**.

## Behavior

1. If no workspace is open, stop and say so. Do not invent a path.
2. If `PROJECT_CHECKLIST.md` or any `.github/ISSUE_TEMPLATE/` files would be overwritten, list them and ask before proceeding.
3. Otherwise, create the files below exactly as written. Do not paraphrase, reformat, or "improve" them.
4. After writing, report the file list and a one-line next step.

## Files to create

Use the workspace root as base. Create parent directories as needed.

---

### `PROJECT_CHECKLIST.md`

````markdown
# Project Lifecycle Checklist

Stage-gated checklist for web & mobile projects. **Don't advance past a stage until its gate is met.**

| Stage | Gate to advance |
|---|---|
| 0 — Discover | Problem statement in one sentence; primary user named |
| 1 — Shape | 1-page pitch; appetite set; risky unknowns listed |
| 2 — Design & Architect | ADRs merged; threat model exists; CI deploys to staging |
| 3 — Build | Core happy path runs end-to-end on staging |
| 4 — Harden | All critical/high security & a11y findings fixed; perf budget met; release dry-run passed |
| 5 — Ship | Error/crash/success metrics green for 72h post-launch |
| 6 — Operate | Ongoing — weekly/monthly/quarterly cadences in place |
| 7 — Wind-down | Users migrated/notified; data archived; repo archived |

---

## Stage 0 — Discover *(1–5 days)*

- [ ] Problem statement: *"<user> can't <do X> because <Y>, and today they cope by <Z>."*
- [ ] Primary persona named (a person, not a segment)
- [ ] One success metric chosen (activation %, retention, time-to-value, etc.)
- [ ] 3 explicit non-goals
- [ ] 3 competitors scanned — what they do well, what they miss

**Reference:** Shape Up — "Shaping" chapter.

---

## Stage 1 — Shape *(3–10 days)*

- [ ] Appetite set (2 weeks / 6 weeks / quarter — *not* an estimate)
- [ ] Low-fi solution sketch (whiteboard/Figma)
- [ ] Rabbit holes & no-gos listed
- [ ] Tech spikes for unknowns (≤1 day each): auth, payments, offline sync, on-device ML, etc.

**Reference:** Shape Up + microsoft/code-with-engineering-playbook "Design Reviews".

---

## Stage 2 — Design & Architect *(3–10 days, parallel tracks)*

### Product / UX
- [ ] 3–5 critical user flows in hi-fi
- [ ] Empty / loading / error states for every screen
- [ ] Mobile: iOS HIG / Material 3 compliance pass
- [ ] WCAG 2.2 AA baseline (contrast, focus, motion-reduced, screen-reader labels)

### Tech
- [ ] ADRs merged for: stack, data store, hosting, auth
- [ ] Data model + API contract (OpenAPI / GraphQL schema / tRPC types)
- [ ] Threat model (STRIDE pass)
- [ ] Web: framework + rendering mode (SSR/SSG/SPA) + CDN strategy
- [ ] Mobile: native vs. RN / Flutter / Expo — logged as ADR

### Ops
- [ ] Environments: dev / staging / prod
- [ ] Secrets strategy (vault/manager — never `.env` in git)
- [ ] CI/CD as code from day 1
- [ ] Observability plan: logs, metrics, error tracking, uptime

**References:** donnemartin/system-design-primer for trade-offs.

---

## Stage 3 — Build

**One-time setup (day 1):**
- [ ] README (per RichardLitt/standard-readme)
- [ ] LICENSE, `.gitignore`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`
- [ ] Branch protection: PR required, ≥1 review, CI green to merge
- [ ] Conventional Commits
- [ ] Pre-commit hooks: lint + format + secret scan (gitleaks/trufflehog)
- [ ] Dependabot / Renovate enabled
- [ ] Test scaffold: unit + ≥1 e2e smoke (Playwright web / Detox or Maestro mobile)

**Per-feature loop:**
- [ ] Issue with acceptance criteria *before* coding
- [ ] Branch → PR → tests → review → merge → auto-deploy to staging
- [ ] Feature flag for anything risky
- [ ] Mobile: TestFlight / Firebase App Distribution build per PR

---

## Stage 4 — Harden *(1–2 weeks pre-launch)*

**Production readiness:**
- [ ] All inputs validated at the boundary
- [ ] No secrets in code, logs, or client bundles
- [ ] Auth & authz tested with hostile inputs
- [ ] Rate limiting on public endpoints
- [ ] Backups configured **and restore tested**
- [ ] DB migrations have rollback plans
- [ ] Health checks / readiness probes
- [ ] Mobile crash-free sessions ≥ 99%

**Performance budget:**
- [ ] Web: LCP < 2.5s · INP < 200ms · CLS < 0.1 (on mid-tier mobile)
- [ ] Mobile: cold start < 2s · 60fps scroll on target device

**A11y audit:** axe + manual keyboard + screen reader on top 5 flows.

**Legal:** privacy policy · ToS · cookie banner (EU) · data-deletion path.

**Mobile store prep:** icons (all sizes) · screenshots (all device classes) · descriptions · age rating · IAP setup · App Store Privacy Nutrition Label / Play Data Safety form.

**Reference:** futurice/ios-good-practices · futurice/android-best-practices.

---

## Stage 5 — Ship

- [ ] Tagged release, signed build
- [ ] Web: staged rollout (5% → 25% → 100%) with auto-rollback on error spike
- [ ] Mobile: phased release via App Store / Play Console
- [ ] On-call rota named for first 72h
- [ ] Rollback procedure documented & rehearsed
- [ ] Release notes / changelog / in-app what's-new

---

## Stage 6 — Operate *(forever)*

- **Weekly:** error triage · dependency PRs · on-call handoff
- **Monthly:** dependency upgrades · backup restore test
- **Quarterly:** threat model refresh · cost review · a11y re-audit · perf budget re-check
- **Per-incident:** blameless postmortem within 5 working days, action items tracked

**Reference:** microsoft/code-with-engineering-playbook — "Observability" & "Retrospectives".

---

## Stage 7 — Wind-down

- [ ] User comms ≥ 90 days before sunset
- [ ] Data export path published
- [ ] Deprecation notice in API responses
- [ ] Final backup archived per retention policy
- [ ] Repo archived (not deleted)
- [ ] Public-when-possible post-mortem
````

---

### `.github/ISSUE_TEMPLATE/config.yml`

```yaml
blank_issues_enabled: true
contact_links:
  - name: Project Checklist
    url: ../../blob/main/PROJECT_CHECKLIST.md
    about: Full stage-by-stage reference
```

---

### `.github/ISSUE_TEMPLATE/00-discover.md`

```markdown
---
name: "Stage 0 — Discover"
about: "Frame the problem before doing anything else."
title: "[Discover] <project name>"
labels: ["stage:discover"]
---

## Problem statement
> _<user> can't <do X> because <Y>, and today they cope by <Z>._

## Primary persona
Name, role, context.

## Success metric (one)
e.g. activation %, retention, time-to-value.

## Non-goals (3)
-
-
-

## Competitive scan (3)
| Competitor | Does well | Misses |
|---|---|---|

## Gate to advance
- [ ] Problem statement is one clear sentence
- [ ] Primary user is a named persona, not a segment
```

---

### `.github/ISSUE_TEMPLATE/01-shape.md`

```markdown
---
name: "Stage 1 — Shape"
about: "Define appetite and surface unknowns."
title: "[Shape] <project name>"
labels: ["stage:shape"]
---

## Appetite
- [ ] 2 weeks
- [ ] 6 weeks
- [ ] Quarter

(Budget, not estimate. If we exceed it, we cut scope.)

## Low-fi solution sketch
Link or paste image.

## Rabbit holes & no-gos
-

## Tech spikes (≤1 day each)
- [ ]
- [ ]

## Gate to advance
- [ ] 1-page pitch exists
- [ ] All spikes resolved or accepted as risk
```

---

### `.github/ISSUE_TEMPLATE/02-design.md`

```markdown
---
name: "Stage 2 — Design & Architect"
about: "Parallel product / tech / ops design."
title: "[Design] <project name>"
labels: ["stage:design"]
---

## Product / UX
- [ ] 3–5 critical user flows in hi-fi
- [ ] Empty / loading / error states for every screen
- [ ] Mobile: iOS HIG / Material 3 compliance
- [ ] WCAG 2.2 AA baseline

## Tech
- [ ] ADRs merged: stack, data store, hosting, auth
- [ ] API contract published (OpenAPI / GraphQL / tRPC)
- [ ] Threat model (STRIDE)
- [ ] Rendering mode / native-vs-cross-platform decision logged

## Ops
- [ ] Environments planned (dev/staging/prod)
- [ ] Secrets vault chosen
- [ ] CI/CD pipeline runs hello-world deploy to staging
- [ ] Observability stack chosen

## Gate to advance
- [ ] All ADRs merged
- [ ] Threat model exists
- [ ] Hello-world deploy to staging passes CI
```

---

### `.github/ISSUE_TEMPLATE/03-build-setup.md`

```markdown
---
name: "Stage 3 — Build setup"
about: "One-time repo and workflow scaffolding."
title: "[Build setup] <project name>"
labels: ["stage:build"]
---

## Repo hygiene
- [ ] README (standard-readme spec)
- [ ] LICENSE
- [ ] `.gitignore`
- [ ] `SECURITY.md`
- [ ] `CODE_OF_CONDUCT.md`
- [ ] `CONTRIBUTING.md`

## Workflow
- [ ] Branch protection: PR + ≥1 review + CI green
- [ ] Conventional Commits enforced
- [ ] Pre-commit hooks: lint + format + secret scan
- [ ] Dependabot / Renovate enabled

## Testing
- [ ] Unit test scaffold
- [ ] ≥1 e2e smoke test (Playwright / Detox / Maestro)

## Mobile only
- [ ] TestFlight / Firebase App Distribution wired per PR

## Gate to advance
- [ ] Core happy path runs end-to-end on staging
```

---

### `.github/ISSUE_TEMPLATE/04-harden.md`

```markdown
---
name: "Stage 4 — Harden"
about: "Pre-launch production readiness."
title: "[Harden] <project name>"
labels: ["stage:harden", "priority:high"]
---

## Production readiness
- [ ] All inputs validated at the boundary
- [ ] No secrets in code, logs, or client bundles
- [ ] Auth & authz tested with hostile inputs
- [ ] Rate limiting on public endpoints
- [ ] Backups configured **and restore tested**
- [ ] DB migrations have rollback plans
- [ ] Health checks / readiness probes
- [ ] Mobile crash-free sessions ≥ 99%

## Performance budget
- [ ] Web: LCP < 2.5s · INP < 200ms · CLS < 0.1
- [ ] Mobile: cold start < 2s · 60fps scroll

## Accessibility
- [ ] axe scan clean on top 5 flows
- [ ] Manual keyboard pass
- [ ] Screen reader pass

## Legal
- [ ] Privacy policy
- [ ] Terms of service
- [ ] Cookie banner (EU)
- [ ] Data-deletion path

## Mobile store
- [ ] Icons (all sizes)
- [ ] Screenshots (all device classes)
- [ ] Descriptions, age rating, IAP setup
- [ ] Privacy Nutrition Label / Data Safety form

## Gate to advance
- [ ] All critical/high security & a11y findings fixed
- [ ] Perf budget met
- [ ] Full release dry-run on staging passed
```

---

### `.github/ISSUE_TEMPLATE/05-ship.md`

```markdown
---
name: "Stage 5 — Ship"
about: "Cut the release."
title: "[Ship] v<x.y.z>"
labels: ["stage:ship"]
---

## Release
- [ ] Tagged release, signed build
- [ ] Release notes / changelog / in-app what's-new

## Rollout
- [ ] Web: 5% → 25% → 100% with auto-rollback on error spike
- [ ] Mobile: phased release via App Store / Play Console

## Operational
- [ ] On-call rota named (first 72h)
- [ ] Rollback procedure documented & rehearsed

## Gate to advance
- [ ] Error rate, crash rate, success metric all green for 72h
```

---

### `.github/ISSUE_TEMPLATE/06-operate.md`

```markdown
---
name: "Stage 6 — Operate (cycle)"
about: "Recurring ops cadence — one per cycle."
title: "[Operate] <week of YYYY-MM-DD>"
labels: ["stage:operate"]
---

## Weekly
- [ ] Error triage
- [ ] Dependency PRs reviewed
- [ ] On-call handoff doc updated

## Monthly (if applicable)
- [ ] Dependency upgrades shipped
- [ ] Backup restore test

## Quarterly (if applicable)
- [ ] Threat model refresh
- [ ] Cost review
- [ ] A11y re-audit
- [ ] Perf budget re-check

## Incidents this cycle
- [ ] Postmortems written within 5 working days
- [ ] Action items tracked to closure
```

---

### `.github/ISSUE_TEMPLATE/07-winddown.md`

```markdown
---
name: "Stage 7 — Wind-down"
about: "Sunset the project responsibly."
title: "[Wind-down] <project name>"
labels: ["stage:winddown"]
---

## User comms
- [ ] Sunset announcement ≥ 90 days out
- [ ] Data export path published
- [ ] Deprecation notice in API responses

## Data
- [ ] Final backup archived per retention policy

## Repo
- [ ] Repo archived (not deleted)
- [ ] Public-when-possible post-mortem published

## Gate
- [ ] All users migrated, notified, or out of retention window
```

---

## After scaffolding

Print this summary to the user:

```
✅ Scaffolded:
  PROJECT_CHECKLIST.md
  .github/ISSUE_TEMPLATE/config.yml
  .github/ISSUE_TEMPLATE/00-discover.md
  .github/ISSUE_TEMPLATE/01-shape.md
  .github/ISSUE_TEMPLATE/02-design.md
  .github/ISSUE_TEMPLATE/03-build-setup.md
  .github/ISSUE_TEMPLATE/04-harden.md
  .github/ISSUE_TEMPLATE/05-ship.md
  .github/ISSUE_TEMPLATE/06-operate.md
  .github/ISSUE_TEMPLATE/07-winddown.md

Next step: open Stage 0 — Discover as your first issue on GitHub.
```
