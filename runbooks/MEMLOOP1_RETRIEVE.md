# MEMLOOP1 — Event retrieve contract (W1–W2)

**Plan:** `~/hub/grok/plans/memory-loop-self-improvement-plan-draft.md` (**MEMLOOP1**)  
**Facade:** **MP1** — `MEMORY_PLANE_QUERY.md` · `scripts/memory_plane_query.py` · MCP `event`  
**Outer loop:** meta **v4.17** (mistake → own → learn → better). No teach-to-test; no landfill inject.  
**Capture (W3):** `MEMLOOP1_CAPTURE.md` — store \| park \| ephemeral + right-tier routing.  
**LTL1 measure (W4):** `MEMLOOP1_LTL1.md` — orch receipt standard + sample under-use (not 100% claim · not PreToolUse).  
**Metrics (W5):** `MEMLOOP1_METRICS.md` — loop-health dashboard (`memloop_metrics.py`); anti-Goodhart Q7 C.

## Product shape

| Layer | Role |
|-------|------|
| **Always-on** | Outer loop + pin gates + this retrieve **client contract** (TOC, not library) |
| **On material event** | Classify → **MP1** multi-leg query → top-K meaning slices under char budget |
| **Bodies** | Stay on disk until a hit; do not bulk-paste LESSONS / META at SessionStart |

**TOC alone is insufficient.** Events must return **meaning** (lesson / REC1 ops / later meta-policy), not only paths.

---

## Event taxonomy (v1)

| Event class | CLI `--event` | Retrieve for | SessionStart bulk? |
|-------------|----------------|--------------|--------------------|
| **SessionStart** | `session_start` | Thin spine only (INJ1 T0·T1·T2·TD) | **No** lessons body inject |
| **Execution / build wave** | `execution` | LTL1 lessons + plan Decisions + REC1 if ops + **W8 MICRO1 cheap-miss** | — |
| **Policy / meta touch** | `policy_meta` | Meta/policy anchors + related lessons (W1: lessons+REC1; meta one-liners **later leg**) | — |
| **Discuss / plan / any flow** | `discuss_plan` | Process + active plan + relevant lessons + **W8 MICRO1 cheap-miss** | — |
| **Failure / forgot / deny** | `failure` | Related lesson + Critical pointer (via query) | — |
| **Explicit `/recall`** | `recall` | Operator keywords → MP1 pack | — |

**Not v1:** every tool keystroke without a class (loop / flood risk).

### Coalesce (required)

Fire retrieve **at most once per turn or per flow invocation** for discuss/plan/flow events. **Never** re-query on every bash / tool keystroke (no PreToolUse flood).

| Situation | Receipt |
|-----------|---------|
| First material boundary this turn/flow | Run MP1 → **cite** or **no-hit** |
| Same class already checked this turn/flow | **Do not** re-query → emit **skip justified** once |
| SessionStart | Always thin — **no** new bulk inject in `memory-bootstrap.sh` |

Example skip line:

```text
memloop: event=discuss_plan receipt=skip justified (coalesce: already retrieved this flow)
```

#### Coalesce tracking (W2 — doc, not state file)

| Mechanism | Rule |
|-----------|------|
| **Default** | Orchestrator / main agent **tracks once per turn** (mental flag: last material event class + receipt already emitted). Prefer this over disk. |
| **Optional env** | `MEMLOOP_LAST_EVENT=<class>` — session/shell hint only if useful; **do not** invent durable state files or hooks that rewrite it every tool call. |
| **NOT** | SessionStart bulk lessons; PreToolUse retrieve on every bash; double-paste pack into chat |

#### W2 coalesce checklist (hooks + agents)

- [ ] Material event classified (`execution` · `policy_meta` · `discuss_plan` · …)
- [ ] If same class already retrieved this turn/flow → **skip justified** (no second MP1 call)
- [ ] Else one MP1 call with `--event` / MCP `event` → emit **memloop:** receipt
- [ ] Execution also emits **lessons:** cite \| no-hit
- [ ] Execution + discuss_plan also emit **micro:** cite \| no-hit (or pack already has it)
- [ ] No retrieve on bare tool spam / `/index` alone / SessionStart body inject

---

## Retrieve receipt contract

Every material boundary that **requires** retrieve ends with **exactly one** receipt shape (chat or work-order footer). **Silence ≠ checked** — missing receipt = incomplete duty.

### Outer one-liner (MEMLOOP1)

```text
memloop: event=<class> ranking=<keyword|keyword+embed> receipt=cite|no-hit|skip justified […]
```

| `receipt=` | Meaning |
|------------|---------|
| **cite** | Used one or more pack ids (lesson and/or rec1) |
| **no-hit** | Queried; no relevant approved hit after judgment |
| **skip justified** | Coalesce, out-of-scope tier-0, or operator-approved skip — **must** name why |

### Lessons line (LTL1 D8 — still required on **execution**)

```text
lessons: cite <lesson-id>[, …]
# or
lessons: no-hit (checked)
```

**Canonical pair (execution):** both lines together — full measure + sampling SoT → **`MEMLOOP1_LTL1.md` (W4 Built)**.

### Cheap-miss line (MICRO1 · **MEMLOOP1 W8**)

On **`execution`** and **`discuss_plan`** (Q15 — not SessionStart, not policy_meta):

```text
micro: cite <tool>/<error_class>/<fix_class>[, …]
# or
micro: no-hit (checked)
```

Plane auto-runs the **`micro`** leg from `audit/micro-hits.jsonl` (live jsonl; no second index). Rank **7**. Top-K **3** unique signatures. Same pack `max-chars`. Explicit `--kinds micro` opt-in without event. **Do not** dump the log on empty query. **Hypothesis** (witness remembers cheap misses → self-reflection) is **not** confirmed by this wave.

### Cite-or-skip duty (W1 · **harder in W2** · **measured W4**)

| Boundary | Duty | Must emit |
|----------|------|-----------|
| **Execution / build / work order** | MP1 query **before write tools** (`--event execution` or MCP `event=execution`) | **`memloop:`** + **`lessons:`** + **`micro:`** cite\|no-hit — **required**, not optional culture |
| **Policy / meta touch** (META, Critical, permission profiles, T0 spine, MGAP) | MP1 **before** durable write (`event=policy_meta`; metagoal default) | **`memloop:`** cite\|no-hit\|skip justified |
| **Discuss / plan / any flow invocation** | Coalesce **once** per turn/flow; still query or skip | **`memloop:`** cite\|no-hit\|skip justified + **`micro:`** cite\|no-hit when a plane call ran |
| **SessionStart** | Thin spine only — **no** lesson bulk | Soft one-line reminder only (below); full plane receipt **not** required |

**MUST:** On the three material classes above, the agent **must** emit a receipt line in the same turn (chat, work-order footer, or pack header). **Skip without justified text is a fail.**

**W6 re-walk (discuss_plan / execution):** also emit **`memloop-rewalk:`** on settle / forgot-principle / **build** — run or cite `memloop1-tape-extract.py rewalk --event discuss_plan|forgot` (`MEMLOOP1_W6_TAPE.md`). Live graphs: `indexes/memloop1/` (`MEMLOOP1_GRAPHS.md`). Graph missing → **skip justified**; do **not** block **build**; **no** MEMORY write.

**W4 measure:** under-use reduced via **measure + orch duty** (`MEMLOOP1_LTL1.md`) — sample silence / optional dogfood JSONL. **Not** infinite compliance; **not** PreToolUse every tool.

---

## MP1 facade (event query)

```bash
# Default legs: lesson + rec1 · tag/keyword/plan first · pack capped
python3.12 ~/hub/grok/scripts/memory_plane_query.py \
  --event execution \
  --plan-id MEMLOOP1 \
  --query "task_class:build retrieve receipt" \
  --format-pack --max-chars 3000

# Optional embed rerank (LLA1 — fail-open to keyword)
python3.12 ~/hub/grok/scripts/memory_plane_query.py \
  --event policy_meta --metagoal \
  --query "outer loop v4.17 always-on budget" \
  --embed --json
```

| Knob | W1 default |
|------|------------|
| **Kinds** | `lesson,rec1` (minimum); **`micro` auto** on `execution` \| `discuss_plan` |
| **top-K** | Plane default (lessons leg ≤3; **micro ≤3** unique signatures); pack not unbounded |
| **max-chars** | **3000** pack budget |
| **Rank** | Keyword/tag/plan **first**; `--embed` optional |
| **Pre-token bank** | **None** — out of scope |

**JSON fields of note:** `event`, `ranking_method`, `receipt` (`cite` \| `no-hit`), `hits`, `pack_text`, `pack_chars`, `max_chars`.

### Meta / Critical one-liners (not W1 code)

A future **meta** kind (or Critical index leg) may join the same pack under the same top-K + max-chars budget. Until then: agents may **manually** cite META/L0 Critical after a policy_meta event when the plane returns no-hit, and still emit the memloop receipt. Do **not** invent a second SoT or SessionStart landfill.

**Grok MCP:** `memory_plane__memory_plane_query` — same budget rules; pass **`event`** (W2 schema: `execution` · `policy_meta` · `discuss_plan` · `session_start` · `failure` · `recall`). CLI always supports `--event`.

---

## W2 triggers (harder, no flood)

### Skill / duty (primary)

| Source | Strengthening |
|--------|----------------|
| **plan-draft** skill § MP1/MEMLOOP1 | Execution · policy_meta · discuss_plan **must** emit receipt; silence = incomplete |
| **Delegate / work order** | Turn-1 plane + receipt before heavy tools (`DELEGATE_TASK_FLOW.md`) |
| **Subagent one-liner** | same § in plan-draft subagent block |

### Soft SessionStart note only (optional hook)

**Allowed:** one line on `agent_first_turn` (`~/.grok/hooks/bin/session-bootstrap.sh`) — reminder of material events + coalesce.  
**W2 ship:** skill + runbook duty is primary; soft bootstrap line is **operator-optional** if hooks tree is editable (lab may mount hooks RO).  
**Forbidden:** SessionStart lesson bulk; PreToolUse retrieve on every bash; hooks that re-query plane each tool call.

**Snippet (if editing bootstrap first_turn list):**

```text
MEMLOOP1: on build/execution, policy/meta, or discuss-plan — emit memloop receipt (coalesce once/turn; not every tool). Runbook MEMLOOP1_RETRIEVE.md.
```

### NOT flood

- No PreToolUse / every-tool-call retrieve  
- No second SoT / second lessons index  
- No claim **100% / infinite LTL1 compliance** — W4 = measure + duty (`MEMLOOP1_LTL1.md`)

---

## INJ1 nest (always-on ≤ ~10%)

Always-on MEMLOOP1 spine (**outer loop + gates + retrieve client contract**) **nests under / subtracts from** existing **INJ1** tiers **T0 · T1 · T2 · TD** — **not** a parallel inject plane.

| Rule | Detail |
|------|--------|
| **Cap** | ~**10% of context window as max** (order-of-magnitude ceiling; **not** a fill target; non-growing) |
| **Owner of the meter** | **INJ1** SessionStart pack builder (`memory-bootstrap.sh` → `injection_pack` metrics) — operators and agents **do not** add a second always-on budget beside T0–TD |
| **Event packs** | Count against **per-retrieve** `max-chars`, not the always-on 10% spine |

Do **not** grow T0/Critical essays to “remember more.” Prefer event → MP1 meaning slices.

---

## Retrieval stack (growing corpus)

```text
query (event)
  → keyword/tag/plan structural candidates   [default]
  → optional embed rerank                    [LLA1 fail-open]
  → top-K + max-chars pack
  → receipt: cite | no-hit | skip justified
```

Overlap: **top-K + hard char budget**; prefer **failure_class / supersede** (AMR1 propose-only sleep) — not “inject all related.”

**AMR1** remains cherry-pick / readpath quality research — **not** a second SoT; no Mem0/Letta/Tencent stack.

---

## Anti-Goodhart metrics (Q7 C)

Success is **not** raw retrieve% alone.

| Signal | Why |
|--------|-----|
| Fewer “forgot principle / policy” after compact | Outcome |
| Retrieve-before-event rate on execution + policy/meta | Process |
| **Fewer repeat INC / failure classes** after a lesson exists | Quality of use |
| **Sampled miss audit** (should-have-hit vs no-hit) | Catches silent under-use |

**W1:** document only. **W4:** sample under-use + optional receipt log (`MEMLOOP1_LTL1.md` · `memloop_ltl1_sample.py`). **W5:** aggregate dashboard `MEMLOOP1_METRICS.md` · `memloop_metrics.py`. Do not optimize agents to fire empty retrieves for green metrics.

---

## Agent ritual (W1–W2 skill pointer)

**SoT detail:** this runbook · `MEMORY_PLANE_QUERY.md` · plan-draft skill § **MEMLOOP1 / MP1**.  
**Capture** (store \| park \| ephemeral) → **`MEMLOOP1_CAPTURE.md`** (**W3 Built**).  
**LTL1 measure** → **`MEMLOOP1_LTL1.md`** (**W4 Built**).  
**Metrics dashboard** → **`MEMLOOP1_METRICS.md`** (**W5 Built**).

1. Classify event (table above).  
2. Coalesce if already checked this turn/flow → **skip justified**.  
3. Else run MP1 (`--event` / MCP `event`, plan-id/tags, `--format-pack`).  
4. **Must** emit **memloop:** receipt (+ **lessons:** on execution; **`micro:`** on execution + discuss_plan when the plane ran).  
5. Use hits; never elevate rank-7 pack over L0/T0/META.  
6. On deep-discuss / failure-class close → capture triad (`MEMLOOP1_CAPTURE.md`).  
7. On **discuss_plan** / **execution** settle or **build** → **`memloop-rewalk:`** (`MEMLOOP1_W6_TAPE.md`); skip justified if graph missing.  
8. Optional dogfood: append receipt row / sample silence (`MEMLOOP1_LTL1.md`).

---

## Smokes (W1–W2)

| ID | Check |
|----|--------|
| S1 | This runbook: taxonomy + receipt + INJ1 nest + coalesce checklist + anti-Goodhart |
| S2 | `memory_plane_query.py --event execution --format-pack` returns pack ≤ max-chars + `memloop:` header |
| S3 | SessionStart / `memory-bootstrap.sh` — **no** bulk lessons inject from MEMLOOP1 |
| S4 | plan-draft skill: **must** emit receipt on execution / policy_meta / discuss_plan |
| S5 (W2) | MCP tools/list schema includes `event`; tools/call with `event=execution` tags pack |
| S6 (W2) | Invalid CLI `--event` rejects with allowed list |
| S4 (W3) | Deep discuss end → store\|park\|ephemeral — `MEMLOOP1_CAPTURE.md` + `memloop-w3-smokes.py` |
| S6 (W4) | LTL1 measure + orch receipt — `MEMLOOP1_LTL1.md` + `memloop-w4-smokes.py` |
| S7 (W5) | Metrics dashboard — `MEMLOOP1_METRICS.md` + `memloop-w5-smokes.py` |
| S8 (W8) | Cheap-miss **use** — `micro` auto on execution+discuss_plan; not default/session_start/policy_meta; `micro:` cite\|no-hit — `memloop-w8-smokes.py` |

```bash
python3.12 ~/hub/grok/scripts/mp1-smokes.py
python3.12 ~/hub/grok/scripts/mp1-mcp-smokes.py
python3.12 ~/hub/grok/scripts/memloop-w2-smokes.py   # W2 thin checks
python3.12 ~/hub/grok/scripts/memloop-w3-smokes.py   # W3 capture docs
python3.12 ~/hub/grok/scripts/memloop-w4-smokes.py   # W4 LTL1 measure
python3.12 ~/hub/grok/scripts/memloop-w5-smokes.py   # W5 metrics dashboard
python3.12 ~/hub/grok/scripts/memloop-w8-smokes.py   # W8 cheap-miss use (Q15)
```

## Related

- `MEMORY_PLANE_QUERY.md` (**MP1**)
- `MEMLOOP1_CAPTURE.md` (**W3** store\|park\|ephemeral)
- `MEMLOOP1_LTL1.md` (**W4** measure + orch receipt)
- `MEMLOOP1_METRICS.md` (**W5** loop-health dashboard · anti-Goodhart)
- `MEMLOOP1_W6_TAPE.md` (**W6** tape graphs + **re-walk duty** — not a museum)
- `MICRO_LESSON_INTAKE.md` (**MICRO1** private log · **W8** retrieve via MP1)
- `INCIDENT_LESSONS.md` § Task-load (**LTL1**)
- `AMR1_PRE_ACTION_RECALL.md` · `REC1_CAPTURE.md`
- `META_GOAL_VERSIONS.md` § **v4.17**
- SessionStart: `~/.grok/hooks/bin/memory-bootstrap.sh` (**INJ1** — thin; no Tl bulk)
- Soft note: `~/.grok/hooks/bin/session-bootstrap.sh` `agent_first_turn` (one line; no bulk)
