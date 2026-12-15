---
name: plan-draft
description: Living plan drafts (*-plan-draft.md). discuss plan intake; draft/update plan; promote/build. No implement until build.
---

# plan-draft (product slice)

**Entry phrases:** `{HUB_ROOT}/plans/plan-draft-entry-plan-draft.md`  
**Plans live at:** `{HUB_ROOT}/plans/<topic>-plan-draft.md` (or project `plans/`)

## Intake

| User says | Agent does |
|-----------|------------|
| **discuss plan** | Discuss only — no plan file until **update plan** / **draft plan** |
| **update plan** / **draft plan** | Edit active `*-plan-draft.md` |
| **promote** | Mark plan **Approved** (owner gate) |
| **build** / **build Wave N** | Implement approved scope + smokes |
| **just build** / **skip plan workflow** | Escape hatch |

## Before normative writes

Apply **durable-mutate consent**: capture signal (**build**, **update plan**, **proceed**) or reflect-back + **agree** — not thin prompts alone. **Outcome yes, channel no:** do not implement via a role your host forbids; offer **intent + next step**.

## NL stance (**meta v4.15**)

In **discuss plan** / plan loops, **Open choices** with a **(Recommended)** lean **satisfy** stance duty (agree/disagree/recommend). Option maps may be wide; only **recommended** options must be agent-endorsed. SoT: `{HUB_ROOT}/docs/PERSONA_BEHAVIOR.product.md` § NL stance duty · META § v4.15.

## Agent spec-lock

If goal/requirements are fuzzy before **build**, run spec-lock Q&A; emit clarified spec — not **clarify term** / glossary help.

## Boundaries

- No hooks, permission profiles, or host config paths in this product skill — host integrator policy.
- Use **`{HUB_ROOT}`** and **`{AGENT_HOME}`** only — no vendor-specific install paths in this skill.

## Related (in slice)

- `{HUB_ROOT}/flows/draft-plan.flow.product.md`
- `{HUB_ROOT}/docs/PLAN_BUILD_LIFECYCLE.md`
- `{AGENT_HOME}/skills/spec-lock/SKILL.md`, `clarify/`, `details/`, `plan-review/`, `eureka/` (install from `{HUB_ROOT}/agent-home/skills/`)