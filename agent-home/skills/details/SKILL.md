---
name: details
description: Verbosity dial 0–5 on explanations (default 0). /details N. Not /clarify, not spec-lock.
---

# details (product slice)

Controls **how much** detail in the **current** explanation — not term glossary (**clarify**).

## Default

**Level 0** unless user sets **`/details N`**, says **deep dive**, or host USER.md standing preference.

**`/details N`** (N &gt; 0) applies to **that** answer only; next turn reverts to **0**.

## Triggers

- **`/details`** → level **0** on last topic
- **`/details N`** — N in **0–5**

## Levels (summary)

| N | Intent |
|---|--------|
| 0 | Minimal — default |
| 1–2 | Short — paragraph + example |
| 3–5 | Expanded → deep dive on **same** anchor only |

Does not widen research scope.

## Related

- `{AGENT_HOME}/skills/clarify/SKILL.md`
- `{AGENT_HOME}/skills/plan-draft/SKILL.md`