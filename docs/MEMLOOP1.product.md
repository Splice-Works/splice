# Memory loop (**MEMLOOP1**) — kernel

**Plan:** framework ship (**FCP1**) **D40** (was add-on **D33** / **W15**).  
**Runbooks:** `runbooks/MEMLOOP1_RETRIEVE.md` · `MEMLOOP1_CAPTURE.md` · `MEMLOOP1_LTL1.md`  
**Pair:** lessons on the job (**LTL1**) + incident → RCA → lessons (**INC1**) empty lane.

**One-liner:** On material events, retrieve **once** and emit cite / no-hit / skip. On deep close, offer **store | park | ephemeral**. Missing tools → skip justified — do not invent retrieve.

**Not in kernel:** tape/ops **graphs** (`tmp/memloop1-w6-*`, hub-ops extract) — lab first-slice, not SoT. Eureka / breakthrough stay the **lock** lane.

---

## When

| Event | Must emit |
|-------|-----------|
| **build** / implement / ship | `memloop:` + `lessons:` cite \| no-hit |
| Policy / META | `memloop:` cite \| no-hit \| skip |
| **discuss plan** | `memloop:` (coalesce OK) |
| Deep discuss / owned miss | Capture triad |

---

## Related

- `docs/SELF_IMPROVEMENT_INC_LL.md` · `inc1/` · flow `incident-lessons`  
- `scripts/memory_plane_query.py` · `scripts/lessons-query.py`
