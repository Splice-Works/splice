# MEMLOOP1 — Capture ritual (W3)

**Plan:** `~/hub/grok/plans/memory-loop-self-improvement-plan-draft.md` (**MEMLOOP1**)  
**Pairs with:** `MEMLOOP1_RETRIEVE.md` (load/use) · meta **v4.17** (mistake → own → learn → better)  
**NOT:** bulk Critical essays · SessionStart inject growth · second SoT · claim **100% LTL1 compliance** (W4 = measure + duty — `MEMLOOP1_LTL1.md`; **W5** dashboard — `MEMLOOP1_METRICS.md`)

## Product shape

After insight forms, **pick one durability path**. Silence / evaporate after compact = anti-pattern.

```text
DEEP DISCUSS or MATERIAL FAILURE CLASS ends
  → agent MUST offer/end with exactly one of:
       store  |  park  |  ephemeral
  → route to right tier (prefer lesson/ops/plan over spine)
```

---

## Capture triad (required offer)

| Choice | Meaning | Agent does |
|--------|---------|------------|
| **store** | Durable now — name **which tier** (table below) | Write or queue write under DMC / user confirm as usual |
| **park** | Not discarded — hold for later | Plan Decision, PLAN_INDEX **Parked**, or park row + **why** (one line) |
| **ephemeral** | Explicit discard | Say so once — *ephemeral: not storing* — **not** silent drop |

**MUST:** On close of **deep principle/process discuss**, **`discuss plan`** features close, **`end discussion`**, or after a **material failure class** is owned — emit the triad offer (or a committed choice if user already picked).  
**Silence ≠ capture checked.** Missing triad = incomplete duty (same spirit as cite-or-skip on retrieve).

### Offer shape (chat — keep short)

```text
Capture? **store** (tier: lesson|ops|plan|spine-one-liner) · **park** (where + why) · **ephemeral**
```

Committed form (after user picks or agent recommends + user agrees):

```text
memloop-capture: store|park|ephemeral tier=<…> note=<one line>
```

---

## Right-tier routing

| Insight type | Default home | Prefer over |
|--------------|--------------|-------------|
| Rare always-on **duty** (how every session works) | **T0 / Critical one-liner only** (pointer, not essay) | Full Critical body |
| Failure class **why** (after own) | **INC / lesson** (`INCIDENT_LESSONS` · LESSONS) | Spine growth |
| Ops path / deploy / recall breadcrumb | **REC1** `entry_point` (`REC1_CAPTURE.md`) | Chat-only |
| Wave-local decision / knob | **Plan Decision** (or Open choices → Decisions) | Critical |
| Throwaway / one-off scratch | **ephemeral** (explicit) | Silent drop |

**Bias:** lesson · ops · plan **before** spine. Spine grow is **rare**. Do **not** stuff Critical/T0 to “remember more” (anti-Goodhart; always-on ≤~10% under INJ1).

### Tier map (existing homes — no second SoT)

| Tier | SoT / path |
|------|------------|
| Spine | T0 · L0 Critical · META (pointer) |
| Lesson | INC1 · `lessons/` · LTL1 use on execution (**W4 Built** — `MEMLOOP1_LTL1.md` measure) |
| Ops | REC1 index / `REC1_CAPTURE.md` |
| Plan | active `*-plan-draft.md` **Decisions** |
| Ephemeral | chat only + explicit discard line |

---

## When (triggers)

| Boundary | Capture duty |
|----------|--------------|
| Deep **principle / process / meta** discuss closes | **Must** offer triad |
| **`discuss plan`** Phase C close / user **`end discussion`** | **Must** offer triad (may fold with *Say **update plan*** if plan-bound) |
| Material **failure class** owned (post-incident / deny / forgot) | **Must** offer triad; default lean **store → lesson** or **park** if still thin |
| Trivial Q&A / bare `/index` / one-line ack | **No** triad spam |

Durable writes still need **DMC** / capture signal (`update plan`, `store`, `proceed`, …) — triad **offers** route; it does **not** bypass consent.

---

## Tabletop smoke (S4)

| Step | Expect |
|------|--------|
| 1 | Agent ends deep-discuss summary with **store \| park \| ephemeral** (or full offer line) |
| 2 | If **store** → names a tier from routing table (not “memory generally”) |
| 3 | If **park** → names where + why |
| 4 | If **ephemeral** → explicit discard phrase |
| 5 | No new Critical essay; no SessionStart bulk; no second lessons index |

```bash
python3.12 ~/hub/grok/scripts/memloop-w3-smokes.py
```

---

## Related

- `MEMLOOP1_RETRIEVE.md` — event retrieve / cite-or-skip  
- `MEMLOOP1_LTL1.md` — **W4** LTL1 under-use measure + orch receipt  
- `MEMLOOP1_METRICS.md` — **W5** loop-health metrics (capture proxy optional)  
- `REC1_CAPTURE.md` — ops *Store capture?*  
- `INCIDENT_LESSONS.md` — lesson write path  
- plan-draft skill § **MEMLOOP1** capture triad
