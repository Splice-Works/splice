# Flow: incident-lessons (kernel)

**Flow ID:** `incident-lessons`  
**Status:** **Active** — kernel plane with **draft-plan** and **e2e**.  
**Plans:** incident lifecycle (**INC1**) · lessons on the job (**LTL1**) · memory loop (**MEMLOOP1**)  
**Product:** `docs/SELF_IMPROVEMENT_INC_LL.md` · `inc1/` (empty indexes + templates)

**One-liner:** Report → audit → **root cause** → mitigate → close → **approved lesson**. Query only **approved** rows. Execution must emit a `lessons:` receipt.

---

## Purpose

The **self-improvement** path for a real miss — not a third memory drawer.

```text
incident  →  RCA  →  lesson candidate  →  approved lesson  →  lessons-query / LTL1
```

**Not this flow:** memory loop retrieve (that is **MEMLOOP1** duty on events). **e2e** (generic cycle). Lab gap ledger (**OPT1**).

---

## Triggers

| Kind | Phrases |
|------|---------|
| Primary | **`incident`** · **`root cause`** · **`lessons learned`** · **`promote INC`** |
| Pair | **`lessons:`** receipt on **build** / execution |

---

## Engine (pointer)

1. Open or fill `inc1/templates/INCIDENT_TEMPLATE.md` (or lcand if thin/mechanical).
2. RCA + mitigation in the incident file. **Promote** only when the operator says so.
3. Approved row → `inc1/audit/LESSONS_INDEX.md`.
4. Query: `scripts/lessons-query.py --index inc1/audit/LESSONS_INDEX.md`.
5. On execution: memory loop (**MEMLOOP1**) + `lessons: cite|no-hit`.

**Ship FAIL** → lcand or INC — not silent MEMORY dump.

---

## Data

| Artifact | In lessons-query? |
|----------|-------------------|
| Incident (open) | No |
| Lesson candidate | No until approved |
| Approved lesson | Yes |
| Policy gap | No — not this lane |
