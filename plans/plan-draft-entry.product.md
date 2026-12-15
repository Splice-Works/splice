# Plan draft — intake phrases (product)

**Skill:** `{HUB_ROOT}/agent-home/skills/plan-draft/SKILL.md`  
**Lifecycle:** `{HUB_ROOT}/docs/PLAN_BUILD_LIFECYCLE.md`

---

## Core phrases (natural language)

| User says | Agent |
|-----------|--------|
| **discuss plan** | Discuss only — no plan file until **update plan** / **draft plan** |
| **update plan** / **draft plan** | Edit `*-plan-draft.md` under `{HUB_ROOT}/plans/` or project `plans/` |
| **promote** | Owner marks plan **Approved** |
| **build** / **build Wave N** | Implement approved scope |
| **just build** / **skip plan workflow** | Escape hatch |

**discuss** + topic (not **discuss plan**) = clarify topic — not full §2 plan intake unless user redirects to **discuss plan**.

Fuzzy goal before **build** → agent **spec-lock** (Q&A), not vague guessing.

---

## discuss plan (summary)

1. Restate goal in one line.  
2. Open questions — user answers.  
3. No file write until **update plan** / **draft plan**.

---

## Smoke

1. **discuss plan** → no file edit.  
2. **update plan** → file + changelog when goal is clear enough.