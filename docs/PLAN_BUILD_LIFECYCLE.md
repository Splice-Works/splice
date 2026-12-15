# Plan & build lifecycle

**Skill SoT:** `{AGENT_HOME}/skills/plan-draft/SKILL.md`  
**Entry phrases:** `{HUB}/plans/plan-draft-entry-plan-draft.md`

## Flow (v4)

```text
[optional explore] [optional discuss plan] → spec-lock if fuzzy → update plan
  → open choices / plan review → promote → build [Wave N]
```

Escape: **skip plan workflow** · **just build**

## Gates

| Phase | User | Agent |
|-------|------|-------|
| Discuss | `discuss plan` | No plan file until **update plan** |
| Capture | **update plan** / **draft plan** | Edit `*-plan-draft.md` |
| Ship code | **build** / **build Wave N** | Implement + smokes |

## Normative writes (**v4.8** / **SCR1**)

Before editing plans, runbooks, skills, hooks, or config on disk:

- **Capture signal** in the same message (`build`, `update plan`, `proceed`, …) **or** short **reflect-back** + user **agree** / **proceed**.
- **HIGH_IMPACT** scope (policy rewrite, profiles, hooks, L0 Critical): **Planned** block + explicit **proceed** — `build` alone is not enough.
- **Outcome yes, channel no** (**v4.9**): even when the user agrees, the agent must not implement via a pin/persona that policy forbids — offer **intent + next step** (delegate), not a workaround.

SoT: `{AGENT_HOME}/skills/plan-draft/SKILL.md` § DMC · hub policy elaboration (`DURABLE_MUTATE_CONFIRM`, `AUTHORIZATION_FACTORING`) when shipped in your edition.

## Multi-wave rhythm (**AOR1** — pointer)

After **promote** / **build Wave N** on a multi-file plan: orchestrator writes a **work order** and **spawns** an implement child. Not a second lifecycle. See [`AOR1.product.md`](AOR1.product.md).

## Pointers

- Plan intake entry: `plans/plan-draft-entry-plan-draft.md`
- Operating rhythm (orch / WO / spawn): [`AOR1.product.md`](AOR1.product.md)