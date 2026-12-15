# Meta goal — product context (discussion capture)

**Companion to:** `META_GOAL_VERSIONS.md` (committed revision text).  
**Not:** a separate “meta goal tree” product — tree/plug-in mechanics stay **lab plan-only** until you choose otherwise.

---

## What **staging vs canonical** lanes are for

| Lane | Role |
|------|------|
| **Staging product** | **Learn / prove** — lean smokes, optional runnable sandbox play |
| **Canonical kernel** | **High-precision ship** of normative spine — operator PR from tagged staging |
| **Lab burn-in** | Private instance burn-in — not required for kernel readers |

**Verify rule:** Full monorepo smokes **FAIL** on a lean tree is **not** proof the product is broken — use the **edition-aware** gate. High-precision theater on a lean/staging tree is the wrong climate.

---

## Publication stance (operator 2026-07-07)

- Ship **clear plaintext** — not DRM or “correct usage only” lock-in.
- **Our job:** strong, logical **core** meta + policy pointers in the slice.
- **Not our job:** prevent all forks, misreads, or broken downstream trees.
- **Return to origin:** after a big mistake, operators may come back to **this repo’s** canon docs and cold audit pattern — we maintain **origin**; we do not remote-recall plaintext.

---

## Product phasing (operator 2026-07-07)

- **Now:** Staging-shaped slice is **good enough** for real workflows (incl. prod laptop WSL) so **HP** can follow safely.
- **Not rushed:** Full lab framework monorepo, pin matrix, plug-in branch registry on customer disk.
- **Canonical repo:** User-made specialization branches **do not** live in **our** upstream repo — mechanism later; custody is operator/instance.

---

## Agent read order (generic)

Follow host session start (`SESSION_START.generic.md` / kernel entry). Spine order:

1. T0 injection  
2. `META_GOAL_VERSIONS` — **Foundation v0→v2 first**, then extensions through **v4.19**  
3. `COLLABORATION` · `PERSONA_BEHAVIOR`  
4. `FRAMEWORK_STORY` — agent *why* after spine  
5. This file — lanes + stance  

**This checkout:** same order under `{CANON_ROOT}`. Sandbox mounts are an adapter concern, not this spine.