# Self-improvement (INC-LL)

**Runbook:** `{HUB}/runbooks/INCIDENT_LESSONS.md`  
**Product tree (empty at ship):** [`../inc1/README.md`](../inc1/README.md)

## v1 product

- **INC1 lane in** — templates, empty indexes, `lessons-query` (keyword only).
- **LLA1 out** — no embed requirement at ship.

## Three artifacts

| Type | Goes to lessons-query? |
|------|------------------------|
| OPT1 gap | No — gap ledger |
| Lesson candidate | No until approved |
| INC → approved lesson | Yes |

## Query

```bash
python3 {HUB}/scripts/lessons-query.py \
  --index {HUB}/product/inc1/audit/LESSONS_INDEX.md
```

## Ship FAIL

Any ship-verify FAIL → lcand or INC — not silent MEMORY dump.