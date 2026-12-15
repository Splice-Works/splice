---
name: clarify
description: Term help — meaning and short examples. User /clarify. Not /details, not spec-lock.
---

# clarify (product slice)

**What does X mean** in the current context. **`/details`** adjusts depth of the last answer — not glossary.

## Triggers

- **`/clarify`** or **`/clarify &lt;phrase&gt;`**
- NL: “what does X mean”, “clarify this **term**”

## Behavior

1. Short definition + **1–2** examples; **≤10 lines** unless user asks deep dive.
2. Default **no tools**; narrow read only if term is workspace-specific.
3. Branch gloss is **non-binding** for plan md / **build** until user confirms capture.

## Boundaries

| Use clarify | Use instead |
|-------------|-------------|
| Term meaning | **spec-lock** for fuzzy plan goal |
| More prose on last reply | **details** |
| New topic research | host **explore** if installed |

## Related

- `{AGENT_HOME}/skills/details/SKILL.md`
- `{AGENT_HOME}/skills/plan-draft/SKILL.md`