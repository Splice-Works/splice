# MEMLOOP1 — LTL1 under-use measure (W4)

**Plan:** `~/hub/grok/plans/memory-loop-self-improvement-plan-draft.md` (**MEMLOOP1**)  
**Pairs with:** `MEMLOOP1_RETRIEVE.md` (retrieve contract) · `INCIDENT_LESSONS.md` § **Task-load** (**LTL1** ritual) · meta **v4.17**  
**Q5 A:** under-use reduced via **measure + orch receipt duty** — **not** PreToolUse flood · **not** claim of infinite compliance

## Stance (explicit)

| Do | Do **not** |
|----|------------|
| Orch / executor **must** emit receipts on **execution** boundaries | Hooks that force retrieve on every tool call |
| **Measure** silence vs emit (sample N builds / dogfood logs) | Claim **100%** culture or perpetual compliance |
| Optional append-only dogfood log | Formal mandatory ledger that greases Goodhart |
| Sample **missing silence** (anti-Goodhart) | Optimize raw retrieve% alone (empty fires for green) |

**Under-use reduced** = duty is hard + gaps are **visible** when sampled — not “hooks force every tool.”

---

## Orch receipt (one place — required lines)

On every **execution / build / work-order** boundary, **before write tools**, emit **both** lines in the same turn (chat, work-order footer, or pack header):

```text
memloop: event=execution ranking=<keyword|keyword+embed> receipt=<cite|no-hit|skip justified …>
lessons: cite <lesson-id>[, …]
# or
lessons: no-hit (checked)
micro: cite <tool>/<error_class>/<fix_class>[, …]
# or
micro: no-hit (checked)
```

| Line | Required when | Fail mode |
|------|---------------|-----------|
| **`memloop:`** | execution · policy_meta · discuss_plan (see RETRIEVE) | Silence = incomplete |
| **`lessons:`** | **execution** only (LTL1 D8) | Silence = under-use; not optional culture |
| **`micro:`** | **execution** + **discuss_plan** (Q15 / W8) | Silence = cheap-miss unused; pack may already have the line |

**Skip justified** only with why (coalesce / out-of-scope / operator).  
**Silence ≠ checked.** Full event table + coalesce: `MEMLOOP1_RETRIEVE.md`.

### How to produce the lines

```bash
python3.12 ~/hub/grok/scripts/memory_plane_query.py \
  --event execution --plan-id <ID or omit> \
  --query "task_class:build <goal keywords>" \
  --format-pack --max-chars 3000
# Pack header includes memloop:; agent still must emit lessons: cite|no-hit
```

MCP: `memory_plane__memory_plane_query` with `event=execution`.

---

## Measure (thin)

### A — Optional append-only dogfood log

**Path (default):** `~/hub/grok/tmp/memloop-ltl1-receipts.jsonl`  
**When:** dogfood sessions / operator wants a trail — **optional**, not every production turn.

Append one JSON object per execution boundary (agent or operator):

```json
{"ts":"2026-08-11T12:00:00Z","session":"…","plan_id":"MEMLOOP1","wave":"W4","boundary":"execution","memloop_receipt":"cite","lessons_receipt":"cite","lesson_ids":["lesson-…"],"note":"optional"}
```

| Field | Values |
|-------|--------|
| `memloop_receipt` | `cite` · `no-hit` · `skip justified` · **`missing`** (silence observed) |
| `lessons_receipt` | `cite` · `no-hit` · **`missing`** |
| `lesson_ids` | list when cite; else `[]` |

Helper (optional):

```bash
python3.12 ~/hub/grok/scripts/memloop_ltl1_sample.py append \
  --plan-id MEMLOOP1 --wave W4 \
  --memloop-receipt cite --lessons-receipt cite \
  --lesson-ids lesson-20260703-rea1-build-skip-audit
```

### B — Sample under-use (anti-Goodhart)

**Goal:** detect **silence** (missing receipts), not maximize empty retrieves.

| Method | How | Pass signal |
|--------|-----|-------------|
| **Manual N builds** | After N execution waves, skim chat/WO for both lines | Fraction with `lessons:` present; note misses |
| **Grep dogfood / tmp** | Script scans paths for `memloop:` + `lessons:` | Report emit vs weak files |
| **JSONL rates** | `memloop_ltl1_sample.py report` on receipt log | `missing` count >0 → coach orch duty |

```bash
# Sample recent dogfood + optional log
python3.12 ~/hub/grok/scripts/memloop_ltl1_sample.py sample \
  --paths ~/hub/grok/tmp --glob '*memloop*' --glob '*ltl1*' --n 20

python3.12 ~/hub/grok/scripts/memloop_ltl1_sample.py report
```

**Do not** grade “green” on retrieve count alone. Prefer: fewer repeat INC classes after a lesson exists (Q7 C) + sampled miss rate falling.

### C — What “under-use fixed” means here (W4)

| Claim | Status |
|-------|--------|
| Receipt contract + **must** orch duty documented | **Yes** (this runbook + skill) |
| Measure path (log + sample script) exists | **Yes** |
| Infinite / 100% compliance guaranteed | **No** — never claim |
| W5 dashboard / richer metrics | **Built** — `MEMLOOP1_METRICS.md` · `memloop_metrics.py` |

---

## Agent / orch ritual (execution)

1. Classify **execution** boundary (build · WO · delegate · execute this).  
2. Coalesce if already checked this turn → **skip justified** once (still show line).  
3. Else one MP1 call (`event=execution`) → load pack (rank 7).  
4. **Must** emit **`memloop:`** + **`lessons:`** + **`micro:`** (cite\|no-hit) before write tools.  
5. Optional: `append` to dogfood JSONL when dogfooding.  
6. On wave close: if operator samples under-use, treat `missing` as incomplete outer loop (own → learn).

---

## Smokes

| ID | Check |
|----|--------|
| S1 | This runbook: required lines + measure + anti-Goodhart + no 100% claim + no PreToolUse |
| S2 | RETRIEVE / CAPTURE / INCIDENT_LESSONS point here for W4 measure |
| S3 | plan-draft skill W4 measure pointer + receipt duty |
| S4 | `memloop_ltl1_sample.py` sample/report dry-run exits 0 |
| S5 | plan W4 Built · PLAN_INDEX next W5 |

```bash
python3.12 ~/hub/grok/scripts/memloop-w4-smokes.py
```

## Related

- `MEMLOOP1_RETRIEVE.md` — full event taxonomy + coalesce  
- `INCIDENT_LESSONS.md` § Task-load — LTL1 ritual SoT  
- `AOR1_OPERATING_RHYTHM.md` — orch anti-pattern silence  
- `DELEGATE_TASK_FLOW.md` · `HERDR_DELEGATE_LIFECYCLE.md`  
- plan-draft skill § MP1 / LTL1 / MEMLOOP1  
- **`MEMLOOP1_METRICS.md`** (**W5**) — loop-health dashboard (`memloop_metrics.py`); anti-Goodhart Q7 C
