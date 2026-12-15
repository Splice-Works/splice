---
name: plan-review
description: Beginner plan walk over *-plan-draft.md Open choices. Not code review. May branch clarify/details then resume.
---

# plan-review (product slice)

Section-by-section chat over **`*-plan-draft.md`** **Open choices** — beginner path; power users answer with batch codes (`Q1 3`) in one message.

**Not** bundled code **`/review`**. **Not** **spec-lock** (run before draft if goal fuzzy).

## Triggers

- **plan review**, **walk the plan**, **help me pick options**
- After plan file exists with **Open** Q rows

## Loop

1. Name plan file; list open Q IDs.
2. Per section: show **1–3** open questions + options; user answers; update file (**Answered:**, **Changelog**).
3. User may branch **clarify** / **details** — resume same Q after; branch output not **Decisions** until confirm.
4. Done when Qs answered or “good enough” — offer **promote** / **build**; **no implement** until **build**.

## File rules

| Allowed | Forbidden without **build** |
|---------|----------------------------|
| Edit plan md | Hooks, host config, implementation |

## Related

- `{AGENT_HOME}/skills/plan-draft/SKILL.md`
- `{AGENT_HOME}/skills/clarify/SKILL.md`, `{AGENT_HOME}/skills/details/SKILL.md`
- `{HUB_ROOT}/flows/draft-plan.flow.product.md`