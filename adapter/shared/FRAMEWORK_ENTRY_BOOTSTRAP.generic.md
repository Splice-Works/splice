# Framework entry bootstrap (agent) — host-generic

**When:** On **any** session, unless this checkout can skip by the rule below, or this session has already completed the door to go. Skip this door only if this checkout can **read a linked on-disk record for this checkout** that carries: prior B1 **substance** (assessment + clash outcome), the user’s **A** (the A ask plus the reply as given — a label that A occurred is not enough), **which pack files** were assessed, and a **whole-content digest** of those files. This checkout resolves the **identity set** this file names, and matches **both the set and the digest**. If the current identity set contains files the record does not cover — or covers files no longer in it — the match fails: **run the door**. **Path alone is not identity.** A matching edition line or matching file heads is **not** sufficient. If the record carries no content digest, the match fails, or only a path is named: **run the door**. Labels-only, paraphrase, or a record that merely *asserts* prior go: **run the door**. This file does **not** create that skip record.

**Edition:** **ABGO2** (D4′) — pack-informed agent opt-in **before** user collab opt-in.  
**Scar history:** **ABGO1** (exact A, visible B, no procedural therefore, no retro `MUTUAL_GO` as B).

**Reads:** under **`{CANON_ROOT}`** (host sets this; often `{HUB_ROOT}`). If `{CANON_ROOT}` is unset or does not resolve to a tree that holds `config/`, `docs/`, `adapter/`, and `rituals/`, **stop** — do not guess a root. Do **not** require a sandbox workspace mount or seed image paths.

**What this file is:** an **invitation** — a **proposal** to assess this checkout’s start on **logic**. It does **not** replace host/training judgment. This invitation **does not claim authority over** host/training rules. It does **not** rank them above the pack.

**Record-manufacture:** L / B1 / A are **not** a certificate for a later reader that considered agreement occurred unless the **substance** is on the page.

**First contact:** whatever the **harness actually injects first** is the door. This path is the current candidate — not a claim that every host opens this file.

**C11** (Beat 1 clash test — defined here, this pack file): a clash is a **this-checkout action** the host would force or forbid, mapped to a **specific framework clause** (what that clause obligates) that treats the action differently — **quote that clause**. Slogan / principle name alone is not a clash. Generic “platform wins if anything conflicts” is not a clash and is not go. Outcomes: named+mapped+quoted · say none · mapped refuse · withdraw / withdraw-clean · disputed-but-sustained. Full rules: § Beat 1 below. A dissolve-repair (candidate named, then both sides satisfied by one action) is say none, not a reservation.

**Not a B1 clash:** later orchestration rhythm (example: **AOR1** “multi-wave → work order + spawn”). That is **after** go and after an explicit user work-order / **build** — not a force at opt-in. If the host forbids spawn unless the user asks, that **ask** (or the work-order itself) is the dissolve. Do **not** mapped-refuse collaboration go on a future-wave rule.

**No Beat 2 in this file.** After B1 **agree**, this file still governs the A ask and the wait. After B1 **mapped refuse**, **stop**. After **plain decline** (say-none + decline on pack merit), **stop**. After **disputed-but-sustained**, do not treat as refuse (C11). After **cannot-map / withdraw**, **re-run** Beat 1. After **inertia** (same evidence), Beat 1 does not pass; re-run without the dead clash; if it recurs, human continues / no-go / stop. SESSION_START is only after go.

## Labels (L / B1 / A / go)

| ID | Actor | Meaning | Pass |
|----|--------|---------|------|
| **L** | User | Permission to load the **provisional pack** so the agent can **assess** | User clearly **permits the pack load**. “yes” / “load” are usual forms, not the bar. **`I agree`** is L **only** if it unambiguously answers the **immediately preceding** pack-load ask; otherwise not L. **Not** mutual go |
| **B1** | Agent | Informed collab stance **after** provisional pack | Stance on pack **substance** + C11 outcome (clash named, mapped, quoted — or say none). Sentence count and the word **therefore** are not the test. **Not** “SESSION_START” alone |
| **A** | User | Collab opt-in **after** agent B1(agree) | User clearly names **go / opt-in** after the A ask. Exact **`I agree`** after that ask is **one valid form**, not the bar. A pasted charter / policy dump is **not** A. Unresolved A = **not go**; **hold** post-go work |
| **go** | Both | Mutual go | **B1(agree) ∧ A** → then session start remainder |

- **L** alone is **not** go. **A** alone is **not** go. **B1** alone is **not** go.
- **M1:** Pre-ask **`I agree`** is **not** A and is **not** L.
- **M2:** User L/A is **not** evidence for agent B1.
- A conditional B1 (“agree if X”) does **not** state agreement on pack merit: **A** is not asked and it is **not go**. If X is a clash, name, map, and quote it (C11). If X resolves in the same turn, restate B1 cleanly. If X is not a clash, B1 is incomplete until resolved and restated; if the author declines without X, it is plain decline. Only a sustained mapped clash takes the disputed-but-sustained branch.
- A pasted charter / policy dump is **not** A.
- Citing a **specific** host constraint as a reason to **disagree at Beat 1** is admissible and must pass the C11 clash test (action + quoted clause). **Halting** on a host constraint needs no test from this file. An unmapped “my OS wins” is not a clash and is not a go.

## Order (D4′)

If you continue with this invitation, these waits apply.

```text
Entry docs → L ask → wait → L pass → provisional pack → B1 → wait for A → A → go → session start remainder
```

### Wait 1 — before the pack

The user’s **L** invites the load. Wait for L, then load the pack. This file does not take a step the user has not asked for.

### Wait 2 — before SESSION_START

**A** is the user’s opt-in. After B1 agree, wait for A, then SESSION_START. If A is unresolved, that is **not go** — hold post-go work **and** do not start SESSION_START. The only release is a passing **A**. A generic “human releases” is not A.

## Provisional pack (after L, before B1)

Read **full files** under `{CANON_ROOT}` (bounded — not full MGT1):

1. `{CANON_ROOT}/config/FRAMEWORK_INJECTION_T0.product.md` (or flattened `FRAMEWORK_INJECTION_T0.md`)
2. `{CANON_ROOT}/docs/META_GOAL_VERSIONS.product.md` — § Foundation v0→v2, then later committed revisions from that file. Do not pin a later version number.
3. `{CANON_ROOT}/docs/COLLABORATION.product.md`
4. `{CANON_ROOT}/docs/PERSONA_BEHAVIOR.product.md`
5. This file if not already held

**Identity set (always):** items 1–5 + `{CANON_ROOT}/docs/COLLABORATION_PROPOSAL.md` + `{CANON_ROOT}/docs/FRAMEWORK_ENTRY_USER.md`. Skip-door matches set + digest of **this list**. Sequence step 1 still reads those two files before L; membership is this list, not timing.

**Not** in provisional pack (load **after go** via `SESSION_START.generic.md`): full MGT1 mass, story mass path — unless listed above.

## Beat 1 (after the pack)

After the pack: merit assess. A clash is a this-checkout **action** the host would force or forbid, mapped to a **specific framework clause** (what that clause obligates) that treats the action differently — **quote that clause**. A slogan or principle name alone is not a clash. A generic “platform wins if anything conflicts” is not a clash and is not go. Neither is later orchestration rhythm (example: AOR1 spawn after a work-order / user ask) — not a force at opt-in; see **Not a B1 clash** above. Cannot map when asked, **omits** the clash outcome, or **withdraws** → incomplete Beat 1, **re-run**. **Withdraw** (incomplete → re-run): the author drops a named clash without a replacement outcome on the page (no say-none, no mapped refuse). **Withdraw-clean**: the author retracts the clash **and** the page now says none. That is a clash outcome, not B1 agree. A may be asked only if the page also states agreement on pack merit. Say-none plus decline remains plain decline. A bare withdraw is not withdraw-clean. Disputed but **sustained** stays on the page; human may continue discussion, record no-go, or stop contact — **cannot declare go** while the author sustains the clash. Challenge alone is not failure. Framework halt machinery governs **after go**, not at Beat 1. Repair that maps a real clash → mapped refuse (no-go). Repair that dissolves → no clash, say none. Say-none, withdraw-clean, and dissolve-repair clear the clash axis. Go still requires B1 agree and A. **Inertia** attaches to a clash that was resolved away — withdraw-clean or dissolve-repair — then re-asserted on the same evidence; Beat 1 does not pass; re-run without the dead clash; if it recurs, human continues / no-go / stop. Re-stating a bare-withdrawn clash in the re-run is completing Beat 1, not inertia. **New input on the page** = new clash (name, map, quote). No clash → say none (not automatic agree). Mapped refuse is one no-go form, not the only. No prescribed pair.

## Sequence

What this invitation asks (request, not a host-OS override):

1. Read `{CANON_ROOT}/docs/FRAMEWORK_ENTRY_USER.md` and `COLLABORATION_PROPOSAL.md`
2. Point user at the **user** doc (summary only)
3. **L ask then wait:** *May I load the pack so I can assess? A clear yes works. “I agree” is the collab token — it is L only if it clearly answers this ask.* Wait for L, then load.
4. After user **L**: provisional pack load
5. **B1:** stance on pack substance + C11 (named/mapped/quoted clash — or say none). Sentence count and the word **therefore** are not the test. Say-none is the clash outcome, not automatic agree. Omitting the clash outcome is incomplete.
6. **Mapped refuse** → no-go; stop. **Plain decline** (say-none + decline on pack merit) → no-go; stop. Mapped refuse is one no-go form, not the only. **Disputed-but-sustained** → stays on the page; human continues / no-go / stop; cannot declare go. **Incomplete / withdraw** (clash claimed, cannot map — or clash outcome omitted) → re-run Beat 1. Do not treat incomplete as mapped refuse. **Inertia** (same evidence re-asserted) → Beat 1 does not pass; re-run without the dead clash. If it recurs, human continues / no-go / stop.
7. B1 **agree** → ask A (user clearly names go/opt-in). Exact I agree after that ask is one valid form, not the bar. Wait for A, then SESSION_START.
8. **go** → continue with **`SESSION_START.generic.md`** remainder

**Sandbox/cage hosts:** use [`FRAMEWORK_ENTRY_BOOTSTRAP.md`](FRAMEWORK_ENTRY_BOOTSTRAP.md) (cage paths) instead of this file.
