# Breakthrough — durable memory (product)

**Ritual id:** `breakthrough` · **Triggers:** `/breakthrough`, **breakthrough**, **lock this**, **remember permanently**, **canonical**, **promote to memory**

Promote one **durable fact** to curated memory. **Never** store secret **values** — paths and rules only. **No auto-append** — user confirms target and diff.

**Not for:** style/preferences (**`/prefer`** on Grok); session handoff alone (**save** / portable restore); normative product tree edits without **build** + DMC.

**vs agent eureka:** **User** owns **`/breakthrough`** (user lane). **Agent** trail: `eureka` skill § Agent lane + `TURNING_POINT_RUBRIC.md` (lab). Grok skill: **`eureka`** (ritual id `breakthrough` unchanged).

---

## Default targets (host-generic)

| Choice | Path | When |
|--------|------|------|
| **store host memory** | Host-configured Critical store: prefer **`{AGENT_HOME}/MEMORY.md`** or operator L0/L1 path the integrator sets | Default on **non-cage** hosts |
| **store workspace** | Project / workspace `MEMORY.md` → `## Critical breakthroughs` (path chosen by host) | When the session’s durable workspace is not agent-home |
| **daily note** | Host notes path (e.g. workspace `notes/YYYY-MM-DD.md`) | Lighter capture; not § Critical |
| **skip** | — | Rubric ≤3 or user declines |

**Never** assume a cage path as the kernel default. **Sandbox/cage** durable targets: [`BREAKTHROUGH.pcvh.md`](BREAKTHROUGH.pcvh.md) (filename keeps host id for dual-file split).

---

## Step 1 — Draft fact

One **Fact** (+ optional **Why it matters**, **Scope**, **Source**). Template:

```markdown
### YYYY-MM-DD — one-line title
- **Fact:** …
- **Why it matters:** …
- **Scope:** workspace | operator-promote-later
- **Source:** file path (not chat line only)
```

---

## Step 2 — Rubric (0–2 each, max 12)

**Durability**, **Authority**, **Reuse**, **Loss risk**, **Scope**, **Replacement**.

- **≥6** → recommend store (authority + loss risk weigh most).
- **≤3** → recommend **skip** even if user said “breakthrough” (explain once).

---

## Step 3 — Mini-panel

One line: fact · score · recommend **store workspace** | **daily** | **skip** · why · duplicate with canon/bootstrap?

---

## Step 4 — User choice

Wait for: **store host memory** | **store workspace** | **daily only** | **skip** (wording may match host).

Show proposed **append** (section + bullet). **No write without explicit confirm**.

---

## Step 5 — Append

- Ensure target MEMORY has `## Critical breakthroughs` if missing.
- Append under that section; read file before edit; dedupe if same fact exists.
- **Sandbox/cage hosts:** follow [`BREAKTHROUGH.pcvh.md`](BREAKTHROUGH.pcvh.md) for workspace paths.
- **Grok lab hosts:** after L0/L1 append, run host sync scripts when available.

---

## Auto-offer (1C) — outside this ritual

In any session: at most **once** per candidate when **≥2 signals** and rubric **≥6** — one line: *Consider `/breakthrough` for this fact?* **Never** auto-append.

---

## Related

- `{HUB}/product/docs/PLAN_BUILD_LIFECYCLE.md` — DMC / **build**
- `{HUB}/product/rituals/rituals.json` — ritual row
- Grok skill reference: `{AGENT_HOME}/skills/breakthrough/SKILL.md` (full L0/L1 + sync)