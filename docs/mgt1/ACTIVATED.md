# MGT1 package — **ACTIVATED** (MGT1-KA W6)

| Field | Value |
|-------|--------|
| **status** | **activated** on private staging kernel/parent |
| **version** | `mgt1-kernel-candidate-2026-07-20` (**L2 active / promoted 2026-07-21**) |
| **operator** | `proceed activate` 2026-07-20 |
| **pre-activate kernel pin** | `ce30ce020b6de11eeb83d13edb2e05eee283e29b` |
| **pre-activate staging pin** | `1d29be9dbd66a5ad19e499c27cbff8e0d9cf2627` |
| **activated kernel pin (tip)** | `08521e6bb2a956a820310b31f2a24d6540bb728c` |
| **activated staging pin (tip)** | `18d33ed9136f986913dfee8b9b891f73fd33297b` |
| **first W6 content commit** | kernel `2f2662f…` (ACTIVATED.md introduced) |

## Meaning

1. After mutual **go**, SESSION_START **must** load MGT1 tree/seed/v0/**L2 (active)**/thin connectives (bootstrap wire **in force**).  
2. L2 is **`active` (promoted 2026-07-21)** and bootstrap-loaded after go. **2026-07-20/21 refine history:** min-core + climate MO + break-glass → `mo.high_precision` + INC; bar-raise; hold form; criterion fidelity; epistemic completeness at halt; token-as-criterion / mini-debate-skip = fail; stake **channel** (SCARS: contract-artifact). **Next big wave:** tree commitment-channel reframe (**MGT1-TR**).  
3. Story full/scars on demand; no STORY_BY_NODE.  
4. Dual-SoT: META chronology > Tree > v0 > L2 > Story.  
5. **Not** public/`splice.git` promote. **Not** hub META_GOAL_TREE promote.  
6. **Do not re-seed** collab design cages — new sessions/cages pull activated staging.

## Canary (W6)

- Structural: `fcp1-smokes-kernel` PASS at activation time (see `W6_ACTIVATION_REPORT.md`).  
- Fresh-cage runtime canary: optional post-activate operator exercise (new cages only).

## Rollback triggers (armed)

| Trigger | Action |
|---------|--------|
| Load-order regression / wrong pre-go load | Re-pin kernel to pre-activate SHA; restore W5_ROLLBACK / pre-w5 adapters if needed |
| Content corruption | W1 restore + W2 freeze + re-export; or off-host hub DR |
| Bad activate decision | Re-pin to `ce30ce0` / `1d29be9` (pre-W6 publish SHAs once recorded) |
| Need pre-MGT1 kernel | `5509e8e` content-only or earlier |

See `docs/mgt1/POINTERS.md` and `ACTIVATED.md` (this file). Former “dormant” state superseded.
