# REC1 capture ritual

**Program:** **UFP0** · **REC1** W1–W7 · retention **`RECALL_RESEARCH_RETENTION.md`**

## User breadcrumbs = `entry_point` (always)

**Idea (lab):** Users navigate memory with **short verbal handles** — same spirit as “breadcrumb trail” in **REC1 D8** (`/recall` *keywords*). On disk that handle is **`entry_point`** (plus **`recall_hooks[]`** aliases).

| Rule | |
|------|--|
| **What it is** | Operator **memory pointer** for later **`/recall`** — not an agent-invented slug |
| **Default** | Nearly **verbatim** user **`/discuss`** / **discuss plan** entry (1–3 lines), **or** 2–6 **key words** the user chose / that dominate the thread |
| **Example** | Thread about heavy Architect role → `entry_point: architect heavy subagent` |
| **Hooks** | ≥2 `recall_hooks` — include the same phrase + plan id / short aliases |
| **Immutable** | Cannot edit `entry_point` in place; re-capture or **consolidate** with user-agreed new handle |
| **Prefer over** | Agent paraphrase as the only primary handle |

Agent **must** set `--entry-point` on **yes** captures (discuss / discuss_plan / trail), not only metagoal rows. Prefer ask once if ambiguous: *Breadcrumb for `/recall`? (your words or key words)*.

**Enforced (2026-08-04 · AMR1):** `rec1_capture.py` **rejects ops index** without `--entry-point` (all capture types). Research-only still allowed without handle if explicitly `--research-only`. Missing historical handles → **consolidate** (new row + hide prior), not in-place edit.

Lab prefer: `USER.md` § Working style · L0 § Interaction (2026-07-26).

---

At discuss end / pivot, agent asks:

```text
Store capture? (research + ops index)
```

| User | Action |
|------|--------|
| **yes** | `rec1_capture.py` with NL excerpt (tools stripped v0) + **`--entry-point`** breadcrumb |
| **research-only** / **ops no** | `--research-only` |

**Example:**

```bash
python3 ~/hub/grok/scripts/rec1_capture.py \
  --source discuss \
  --entry-point "architect heavy subagent" \
  --recall-hooks "architect heavy subagent,architect,AOR1" \
  --topics aor1,architect,orchestrator \
  --plan-id AOR1 \
  --goal "Always-on Orchestrator/Architect rhythm" \
  --text-file /tmp/discuss-capture.txt
```

**Td (W4):** discuss **entry + pivot** only — not every turn (**REC1 Q3**).

**Pre-action check (AMR1 W1.3):** Before **deploy / restart / ship / key-path** advice, query REC1 or MP1 and **cite or say unknown** — advisory, SysAdmin + Dev first. A returned row is **not** proof of relevance (the index never abstains): `~/hub/grok/runbooks/AMR1_PRE_ACTION_RECALL.md`.

**Recall (W4):** **`/recall`** *keywords* — skill `~/.grok/skills/recall/SKILL.md` (**`/trail`** alias); match **entry_point**, hooks, topics, excerpt. CLI:

```bash
python3 ~/hub/grok/scripts/recall_index.py --plan-id AOR1 --trail "architect heavy subagent" --json
```

**CANON1 anchor (W4):**

```bash
python3 ~/hub/grok/scripts/recall_index.py --plan-id CANON1 --trail "canon authority compaction" --json
```

**Td auto (discuss/defuzz):** plan-draft § **REC1 dynamic recall — Td** — entry + pivot only.

## Metagoal nuance (**MRN1**)

**Append (agent-only)** after meta discuss close — ask *Store capture?* then:

```bash
python3 ~/hub/grok/scripts/rec1_capture.py \
  --source meta_discuss_close \
  --capture-type metagoal_nuance \
  --entry-point "user words (1–3 lines)" \
  --recall-hooks "gap,nuance,story-attach" \
  --topics metagoal,story-attach,distinction \
  --plan-id META \
  --excerpt "compressed agent meaning" \
  --text-file /tmp/meta-close.txt
```

| Field | Rule |
|-------|------|
| `entry_point` | **Immutable** on append. **Operator memory pointer / breadcrumb** for **`/recall`**. **Default:** nearly **verbatim** user **`/discuss`** (or discuss-plan) entry, **or** 2–6 **key words** the user chose / that dominate the thread — **not** agent paraphrase as the primary handle. Example: AOR1 → `entry_point: architect heavy subagent` |
| `recall_hooks[]` | ≥2 items; bias **`/recall`** — include the same breadcrumb phrase + plan id aliases |
| `topics[]` | See `recall/METAGOAL_TOPICS.md` |

**Breadcrumbs = entry_point (lab default):** Treat **`entry_point`** as the human’s **recall handle**. On capture after discuss: prefer user words first; if user later names preferred keywords, re-capture or consolidate with that handle — do **not** silently invent a different primary entry. SoT also: `USER.md` § Working style.

**Metagoal discuss entry (mandatory load):**

```bash
python3 ~/hub/grok/scripts/recall_index.py --profile metagoal_discuss --format-pack
```

Triggers: plan-draft § **MRN1 metagoal discuss pack**; `discuss plan` on meta / `meta-goal-v*`; `/discuss` + metagoal / story attach.

**Session gap reload packs (SGRP1):** multi-day silence / thin handoff → `tmp/*-reload-pack.md` ritual — **`~/hub/grok/runbooks/SESSION_GAP_RELOAD_PACK.md`**.

**Consolidate (user + agent only)** — new row + hide priors:

```bash
# Metagoal path
python3 ~/hub/grok/scripts/rec1_consolidate.py \
  --user-confirmed \
  --prior OLD_CAPTURE_ID \
  --entry-point "current recall handle" \
  --recall-hooks "hooks,updated" \
  --topics metagoal,story-attach \
  --text-file /tmp/consolidated-body.txt

# Discuss / ops_anchor path (same idea): new capture with --entry-point + --supersedes, then hide prior
python3 ~/hub/grok/scripts/rec1_capture.py \
  --source discuss \
  --entry-point "canon authority ladder" \
  --recall-hooks "canon authority ladder,CANON1,authority" \
  --topics canon1,authority \
  --plan-id CANON1 \
  --goal "CANON1 authority ladder ops anchor" \
  --supersedes OLD_CAPTURE_ID \
  --text-file /tmp/consolidate-body.txt
# then hide superseded ops_visible (rec1_consolidate.hide_superseded or re-run consolidate helper)
```

**Forbidden:** consolidate without user agree; in-place `entry_point` edit on appended row.

**High-value AMR1 consolidations (2026-08-04 operator):** AOR1 always-on rhythm · CANON1 authority ladder · INC1 lessons-query — see `notes/2026-08-04-amr1-entry-point-consolidate.md`.

## Outcome events (W5)

Neutral verdicts only: **hit** · **miss** · **inconclusive**; optional **epistemic** (`closes_path`, …); **links** `rel:capture_id` (`supersedes`, `dead_end_after`, `closes_path`).

```bash
# Record outcome for a discuss capture_id
python3 ~/hub/grok/scripts/rec1_outcome.py record \
  --verdict miss --about-capture <CAPTURE_ID> --epistemic closes_path

# Close deferred inconclusive → hit|miss (append-only; supersedes prior outcome row)
python3 ~/hub/grok/scripts/rec1_outcome.py revise-verdict \
  --outcome-capture <OUTCOME_CAPTURE_ID> --verdict hit

# Optional MEMORY anchor after /breakthrough (capture-time or amend)
python3 ~/hub/grok/scripts/rec1_capture.py ... --breakthrough-backlink 'memory:~/grok/MEMORY.md#REC1'
python3 ~/hub/grok/scripts/rec1_outcome.py breakthrough-backlink \
  --capture-id <CAPTURE_ID> --backlink 'memory:~/grok/MEMORY.md#REC1'

# Graph / effective verdict (read-only)
python3 ~/hub/grok/scripts/recall_index.py --graph-for <CAPTURE_ID> --json
python3 ~/hub/grok/scripts/recall_index.py --effective-verdict-for <DISCUSS_CAPTURE_ID>
```

## Research analytics & ES (W6 — doc + stats only)

- **Runbook:** `~/hub/grok/runbooks/REC1_RESEARCH_ANALYTICS.md`
- **Stats:** `python3 ~/hub/grok/scripts/rec1_analytics.py --json`
- **Elasticsearch:** `~/hub/grok/recall/research/ELASTICSEARCH_SPIKE.md` — trigger gates (**Q5**); **no** cluster in W6