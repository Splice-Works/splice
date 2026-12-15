# INC1 product lane (empty at ship)

**Plan:** **FCP1** W2 · **Runbook SoT:** `{HUB}/runbooks/INCIDENT_LESSONS.md`

Product ships **templates + empty indexes** — no lab incident bodies, candidates, or approved lesson rows.

| Path | Role |
|------|------|
| `audit/LESSONS_INDEX.md` | Approved lessons manifest — **empty** at ship |
| `audit/LESSON_CANDIDATES_INDEX.md` | Pending candidates — **empty** at ship |
| `audit/incidents/` | Incident files after operator promote |
| `audit/lesson-candidates/` | Candidate files |
| `templates/` | `INCIDENT_TEMPLATE.md`, `LCAND_TEMPLATE.md` |

**Query (keyword only, v1 product):**

```bash
python3 {HUB}/scripts/lessons-query.py \
  --index {HUB}/product/inc1/audit/LESSONS_INDEX.md \
  --plan-id INC1 -k smoke --json
```

Excerpt paths in index rows are relative to **`product/inc1/`** (derived from index location).

**Smokes:** `python3 {HUB}/scripts/fcp1-smokes.py` (W2 section)