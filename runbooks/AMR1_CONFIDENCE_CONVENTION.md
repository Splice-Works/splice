# AMR1 confidence / evidence convention (new Critical rows)

**Plan:** `~/hub/grok/plans/agent-memory-readpath-plan-draft.md` (**AMR1** W1.4)
**Status:** Built 2026-08-04 · **convention** — applied at capture time by whoever writes the row
**Scope:** **New** `~/MEMORY.md` L0 / project L1 § Critical rows only
**Related:** `AMR1_PRE_ACTION_RECALL.md` · `REC1_CAPTURE.md` · meta **v4.12** epistemic discipline · eval `~/projects/agent-memory-research/notes/2026-08-04-amr1-w1-thin-eval.md`

---

## Why

Meta **v4.12** already requires labelling: state **unknown**, or a **labelled hypothesis**, rather than unlabelled partial certainty about mechanics. That discipline currently lives in agent habit and is re-derived every session. This convention puts it **on disk**, where a row keeps its own epistemic status after the session that wrote it is gone.

Second reason, from `TOKEN_ECONOMY_LAB.md`: L0 is read `full ≤3k else critical-only`. `~/MEMORY.md` is ~35.6k, so **every session** reads it truncated. With no metadata, what survives truncation is decided by **file position** — i.e. append order. `importance:` gives that decision something better to sort on.

---

## Fields

Appended to a Critical entry's field block, alongside `Scope:` / `Source:`.

### `confidence:` — how the fact is known (required on new rows)

| Value | Means | Test |
|---|---|---|
| **`evidence`** | Observed directly — a smoke that ran, a file read, an operator statement, a tool output | Could you name the command, file, or turn that produced it? |
| **`inference`** | Derived from evidence, but the conclusion itself was not observed | Sound reasoning, unverified conclusion |
| **`hypothesis`** | Plausible, untested, recorded so it is not re-derived from scratch | Would need a smoke to confirm |

Default when writing a `/breakthrough` row: **`evidence`**. If you cannot name what produced the fact, it is not `evidence`.

### `importance:` — truncation survival (optional)

| Value | Means |
|---|---|
| **`high`** | Must survive `critical-only` truncation. Safety gates, ops paths with blast radius, canon pointers |
| **`normal`** | Default; omit the field |

Not a quality score. The only question: *if the file is cut, does losing this row cause a wrong action?*

---

## Shape

```markdown
### 2026-08-04 — <short title>

- **Fact:** <what is true>
- **Why it matters:** <consequence if unknown>
- **Scope:** global | <pin/project>
- **confidence:** evidence
- **importance:** high
- **Source:** `<path or capture_id>`
```

Lowercase keys, to read as metadata rather than prose alongside the existing bold-prose fields.

---

## Abstention default

Paired with the convention, at **read** time:

> If a fact is not in memory, say **unknown** and name where you would look — do not reconstruct it and present the reconstruction as recall.

**This stays a judgment convention. It is deliberately not a threshold.** Eval **F5** measured MP1 top-1 scores on questions the corpus cannot answer (9.00–14.47) against true hits (3.00–6.47): the populations are **inverted**, so a score floor would suppress correct rows and admit noise. Any future mechanised abstention is blocked on a calibrated relevance signal (**W2.1**), not on the current score.

---

## Retro-tagging: the NOT, and the one exception

**NOT** a bulk pass over existing Critical rows. AMR1 constraint, synthesis **D3**: retro-tagging ~25 historical rows is exactly the busywork that erodes curation discipline.

**The one exception — opportunistic tagging.** When the operator is *already editing a row by hand* (e.g. applying a hunk from `tmp/amr1-w1-hygiene-propose-diff.md`), adding `confidence:` costs nothing extra. The propose-diff suggests tags **only** for rows it already proposes touching.

This closes the gap raised in the W1 peer vote: new-rows-only cannot fix position-based truncation while history stays untagged, and a bulk pass is forbidden — so coverage grows through hands already on the file. Slow, gated, and it never becomes a migration.

---

## Done-when (tabletop)

| Check | Expect |
|---|---|
| T1 | A new Critical row written after 2026-08-04 carries `confidence:` |
| T2 | A row whose fact was not directly observed is `inference` or `hypothesis`, not `evidence` |
| T3 | No commit bulk-adds these fields to pre-2026-08-04 rows |
| T4 | An agent lacking a memory answer says `unknown` + where to look, rather than reconstructing |

---

## NOTs

- **NOT** an auto-write path. `/breakthrough` + confirm / DMC **v4.8** gates are unchanged; this only shapes a row the gates already approved.
- **NOT** retro-bulk-tagging (see exception above — human hands, already editing).
- **NOT** a score threshold for abstention (eval F5).
- **NOT** a new vocabulary for REC1 rows — REC1 has its own verdicts (`hit`/`miss`/`inconclusive`). This is L0/L1 only.
