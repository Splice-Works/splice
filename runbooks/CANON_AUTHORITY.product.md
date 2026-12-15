# Canon authority ladder (**CANON1** product)

**Index:** `config/CANON_INDEX.md` · **Tools:** `runbooks/AGENT_TOOL_CANON.md`

---

## Override order (highest wins)

| Rank | Source | Agent may treat as SoT? |
|------|--------|-------------------------|
| 1 | User message **this turn** | Yes |
| 2 | Host **L0** memory § Critical + § Interaction (if integrator provides) | Yes |
| 3 | Host bootstrap at **`{AGENT_HOME}`** (integrator-supplied) | Yes, when present |
| 4 | **`{HUB_ROOT}/runbooks/CANON_AUTHORITY.md`** (this file) + **TOOL1** | Yes |
| 5 | Project memory § Critical (when cwd resolves) | Yes, scoped |
| 6 | Approved **plan** waves marked **built** | Yes for that wave |
| 7 | Session search / recall excerpts | Context only — not canon |
| 8 | Compaction, chat logs, old handoff prose | **No** — history only |

When **7–8** conflict with **1–4**, re-read normative sources — do not echo stale tool names or session archaeology.

---

## Two lanes

| Lane | When | Do |
|------|------|-----|
| **Epistemic** | Live turn | Challenge thin claims when policy supports; offer intent + next step |
| **Institutional** | After work | Record learning with gates — smokes, four-eyes, owner-approved memory |

---

## Smokes (from product checkout)

```bash
python3 scripts/fcp1-smokes.py
```

Run from **`{HUB_ROOT}`** after clone (see product verify / host onboarding docs).