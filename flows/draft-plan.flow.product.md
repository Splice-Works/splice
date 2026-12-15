# Flow: draft-plan (living plans) — product kernel

**Flow ID:** `draft-plan`  
**Status:** **Active** — primary path for adopters to design tools/skills/runbooks with an agent via living plans.

---

## Purpose

Living `*-plan-draft.md` lifecycle: **discuss** → capture → **promote** → **build**, with optional **plan-review** and **spec-lock** when requirements are fuzzy.

---

## Triggers (phrases)

| Kind | Phrases |
|------|---------|
| Intake | **`discuss plan`**, NL variants — `{HUB_ROOT}/plans/plan-draft-entry-plan-draft.md` |
| Capture | **`update plan`**, **`draft plan`** |
| Gates | **`promote`**, **`build`**, **`build Wave N`** |
| Beginner Q-loop | **plan review**, **walk the plan** — `{AGENT_HOME}/skills/plan-review/SKILL.md` |
| Escape | **skip plan workflow**, **just build** |

**Engine:** `{AGENT_HOME}/skills/plan-draft/SKILL.md` (install from `{HUB_ROOT}/agent-home/skills/plan-draft/`).

---

## Data

| Artifact | Path |
|----------|------|
| Plan files | `{HUB_ROOT}/plans/*-plan-draft.md` (or project `plans/`) |
| Entry phrases | `{HUB_ROOT}/plans/plan-draft-entry-plan-draft.md` |
| Lifecycle doc | `{HUB_ROOT}/docs/PLAN_BUILD_LIFECYCLE.md` |
| Flow doc (this file) | `{HUB_ROOT}/flows/draft-plan.flow.product.md` |

Host editions may add **PLAN_INDEX** / work-queue skills — not required on minimal kernel.

---

## Helper skills (subset A′)

Install under `{AGENT_HOME}/skills/` from `{HUB_ROOT}/agent-home/skills/`:

| Skill | Role |
|-------|------|
| **plan-draft** | Engine |
| **spec-lock** | Fuzzy goal → clarified spec before **build** |
| **clarify** | Term help (`/clarify`) — not spec-lock |
| **details** | Verbosity dial on last explanation |
| **plan-review** | Section-by-section **Open choices** |
| **eureka** | User **breakthrough** lane → workspace MEMORY |

---

## Gates (summary)

- **promote** / **build** — no implement until **build** (or escape hatch).
- **spec-lock** — no tools until 10/10 spec block emitted (agent-only).
- Side-branch confirm — explore/clarify/details output is non-binding until user confirms capture.

Full behavior: **plan-draft** skill + `{HUB_ROOT}/plans/plan-draft-entry-plan-draft.md`.

---

## Pins / hosts

Any host persona that loads `{AGENT_HOME}/skills/plan-draft/SKILL.md` and framework T0 from the kernel checkout.