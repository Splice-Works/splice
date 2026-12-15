---
name: spec-lock
description: Agent-only Q&A when goal/requirements are fuzzy. Produces clarified spec for plan-draft or build. Not user /clarify. No tools until spec block emitted.
---

# spec-lock (product slice)

Turn **fuzzy user** language into a **testable** requirement block for **plan-draft** or **build**.

**Not** term help — use **clarify** skill. **Not** **`/details`** (verbosity).

## When to run

- After **update plan** / **draft plan** (or before **build**) if **Goal** is not testable.
- User: “lock the spec”, “requirements unclear”.

**Do not run** for “what does X mean” → **clarify** only.

## Session rules

1. **No tools** until the final Markdown spec block — chat and focused questions only.
2. **1–3 questions** per turn.
3. Score draft **N/10**; at **10**, emit template; ask **confirm** / **refine: &lt;field&gt;**.
4. **refine** → gap-only passes, not full restart.

## Output template

```markdown
## Clarified prompt spec

**Prompt rating:** 10/10

### Goal
…

### Context
…

### Constraints
…

### Deliverables
…

### Done-when
…

### Out of scope
…

### Open questions
- … (or _None_)
```

## After confirm

If an active `*-plan-draft.md` exists and user asks: merge **Goal** + **`## Clarified prompt spec`**; changelog line.

## Related (in slice)

- `{AGENT_HOME}/skills/plan-draft/SKILL.md`
- `{AGENT_HOME}/skills/clarify/SKILL.md`
- `{HUB_ROOT}/docs/PLAN_BUILD_LIFECYCLE.md`