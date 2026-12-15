# Memory plane — unified read API (**MP1**)

**Plan:** `~/hub/grok/plans/memory-plane-unified-query-plan-draft.md`  
**Event retrieve contract (MEMLOOP1 W1–W2):** `MEMLOOP1_RETRIEVE.md` — taxonomy, **must** receipt, coalesce checklist, INJ1 nest, anti-Goodhart, MCP `event`  
**Smokes:** `python3.12 ~/hub/grok/scripts/mp1-smokes.py` · MCP: `python3.12 ~/hub/grok/scripts/mp1-mcp-smokes.py` · W2: `memloop-w2-smokes.py` · W8: `memloop-w8-smokes.py`  
(Use **python3.12** on lab — default `python3` may be 3.6.)

## Purpose

One **read-only** query over **approved lessons** + **REC1 ops** — find + cite, **no extrapolate**. Authority **rank 7** (context only). Writes unchanged: `rec1_capture`, INC promote, handoff, MICRO.

**MEMLOOP1 role:** event-triggered **meaning pack** (top-K + max-chars). Legs: **lesson + rec1**; **W8 `micro`** (MICRO1 cheap-miss) auto on **`execution` + `discuss_plan`** (Q15). Meta/Critical one-liners may join later under the **same** budget — not a second plane. Stack: **tag/keyword/plan first**; `--embed` optional; **no** pre-token lesson bank.

## CLI

```bash
# Default: lesson + rec1
python3.12 ~/hub/grok/scripts/memory_plane_query.py --plan-id REA1 --query "execution audit" --json

# Pack for agent paste (capped)
python3.12 ~/hub/grok/scripts/memory_plane_query.py --plan-id MRN1 --format-pack

# MEMLOOP1 event receipt header on pack (+ W8 micro on execution|discuss_plan)
python3.12 ~/hub/grok/scripts/memory_plane_query.py \
  --event execution --plan-id MEMLOOP1 --query "retrieve receipt" --format-pack --max-chars 3000

# Cheap-miss (MICRO1) — Q15 auto-leg
python3.12 ~/hub/grok/scripts/memory_plane_query.py \
  --event execution -q "ssh python3.12" --format-pack --max-chars 2000

# REC1 metagoal profile only on REC1 leg
python3.12 ~/hub/grok/scripts/memory_plane_query.py --metagoal --kinds rec1 --format-pack

# Optional semantic rerank (LLA1 — fail-open)
python3.12 ~/hub/grok/scripts/memory_plane_query.py --plan-id TOOL1 -k filePath --embed --json
```

| Flag | Notes |
|------|--------|
| `--kinds` | `lesson`, `rec1`, `micro` (default lesson+rec1). **`micro` auto-added** on `--event execution` or `discuss_plan` (Q15 — agents need not pass the kind). Explicit `--kinds micro` works with or without event. |
| `--event` | MEMLOOP1 class: `session_start` · `execution` · `policy_meta` · `discuss_plan` · `failure` · `recall` — tags pack `memloop:` receipt; `policy_meta` enables metagoal profile; `execution`/`discuss_plan` also run the MICRO1 cheap-miss leg |
| `--metagoal` | REC1 uses `metagoal_discuss` profile |
| `--max-chars` | Pack budget (default 3000) |
| `--top-k` | Cap hits (lessons leg ≤3) |
| `--embed` | `:8000` / `nomic-embed-text` — fail-open to keyword |

Pack may include:

```text
memloop: event=execution ranking=keyword receipt=cite|no-hit
micro: cite <tool>/<error_class>/<fix_class>[, …]
# or (only when the micro leg ran)
micro: no-hit (checked)
```

**`micro:`** is emitted **only** when the cheap-miss leg ran (`execution` / `discuss_plan` / explicit `--kinds micro`). Default no-event queries do **not** include `micro` or the private log path.

Agent **skip justified** (coalesce) is emitted by the agent, not the CLI — see `MEMLOOP1_RETRIEVE.md`.

## Agent ritual (**MP1 W5** + **LTL1** + **MEMLOOP1 W1–W2**)

**Task execution only** — **not** SessionStart / **`memory-bootstrap.sh`** **Tl** (**INJ1** **D7**). SessionStart stays **thin** — no bulk lessons inject (soft one-line MEMLOOP reminder on `agent_first_turn` only).  
**Lessons task-load SoT:** `INCIDENT_LESSONS.md` § **Task-load ritual (LTL1)** · plan `lessons-task-load-plan-draft.md`.  
**Event taxonomy + must-receipt + coalesce + INJ1 nest:** `MEMLOOP1_RETRIEVE.md`.

### Triggers — **any execution** (once per task boundary)

| Trigger | Who | When | Receipt |
|---------|-----|------|---------|
| **`build`** / **`build Wave N`** | Any pin / subagent | Once after target known, **before** write tools | **MUST** `memloop` + `lessons` |
| **`resume plan`** / **`/resume <id>`** | Any pin | Once before plan summary + grep (lessons receipt if about to execute) | if write tools follow |
| **Delegate task** / work order | Execution pin | Turn 1 after envelope + runbook | **MUST** |
| **Herdr WORK ORDER** / implement / fix / ship / publish / runbook apply | Same | Start of that boundary — **plan-id optional** | **MUST** |
| Explicit **execute this** | Same | That turn | **MUST** |
| **Policy / meta touch** | Any pin | Before durable META / Critical / profile / T0 spine edits | **MUST** cite-or-skip |
| **Discuss / plan / flow** | Any pin | **At most once per turn or flow** (coalesce) | **MUST** cite\|no-hit\|skip |

**Task boundary:** plan **wave** · **work order** · **delegate** envelope · explicit execute turn — **not** every tool call.  
**Coalesce track:** orch once/turn (mental); optional env `MEMLOOP_LAST_EVENT` — no state file; no PreToolUse flood.

### Query + receipt (**LTL1 D8** + **MEMLOOP1**)

1. Call plane: `--event <class>` **or MCP `event`** + `--plan-id <ID>` when known + `--query` (include **`task_class:*`** + tags from `audit/LESSON_LABEL_VOCAB.md` + goal keywords). Prefer **`--format-pack`** · `--max-chars 3000` · top lesson hits ≤ **3**. **`--embed`** optional (LLA1 fail-open). Without plan-id: tags/query only.  
2. Before write tools (execution) **or** policy/meta durable edit, emit receipt lines — **required** (W2):

```text
memloop: event=execution ranking=keyword receipt=cite
lessons: cite <lesson-id>[, …]
micro: cite <tool>/<error>/<fix>[, …]
# or
memloop: event=execution ranking=keyword receipt=no-hit
lessons: no-hit (checked)
micro: no-hit (checked)
# coalesce / justified skip
memloop: event=discuss_plan receipt=skip justified (coalesce: already retrieved this flow)
```

On **`execution`** and **`discuss_plan`**, emit **`micro:`** cite\|no-hit (or the pack already has it). Rank **7**. Top-K **3** unique signatures. Same `--max-chars` budget. **Not** SessionStart dump.

**no-hit** = no relevant approved lesson after judgment (structural empty: zero plan+tag overlap, or overlap judged irrelevant). **Not** score floor. **Silence ≠ checked** (incomplete duty).

**W4 non-claim:** full **LTL1 under-use fixed** remains **MEMLOOP1 W4** — cite-or-skip + hard skill duty ship in W1–W2; measured under-use closure does not.

**Grok MCP:** `memory_plane__memory_plane_query` — project config `[mcp_servers.memory_plane]`; pass **`event`** (W2 schema).

**NOT:** plane output → canon, LESSONS_INDEX, or T0; every-turn polling / PreToolUse every bash; default **micro** on **no-event** / `session_start` / `policy_meta` (Q15: micro auto **only** on **execution** + **discuss_plan**); **gap** kinds; L0 bulk from lessons; parallel inject plane beside **INJ1**.

## MCP (W4 stdio · **MEMLOOP1 W2 `event`**)

**Server:** `~/hub/grok/scripts/memory_plane_mcp_server.py`  
**Project config:** `~/hub/grok/.grok/config.toml` → `[mcp_servers.memory_plane]`  
**Grok tool name:** `memory_plane__memory_plane_query` (use `search_tool` then `use_tool`)  
**Args (W2):** same as CLI — include **`event`**: `session_start` · `execution` · `policy_meta` · `discuss_plan` · `failure` · `recall` (tags pack `memloop:` receipt; `policy_meta` enables metagoal).

```toml
[mcp_servers.memory_plane]
command = "python3"
args = ["/home/lab/hub/grok/scripts/memory_plane_mcp_server.py"]
enabled = true
startup_timeout_sec = 15
tool_timeout_sec = 45
```

Legacy JSON bridge: `memory_plane_mcp_invoke.py` (non-MCP clients).

**Verify:** from `~/hub/grok` cwd, `grok-go` session should list server; run `mp1-mcp-smokes.py`.

## Related

- **INC1 / LTL1:** `lessons-query.py` · `INCIDENT_LESSONS.md` § Task-load
- **REC1/MRN1:** `recall_index.py` (rec1 leg)
- **AMR1:** pre-action ops check (sibling habit — cite or unknown)
- **LLA1:** embed accelerator only