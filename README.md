# Splice (kernel)

**Normative framework spine** — meta, collaboration proposal, plan lifecycle, and a small **agent-home** skills subset. This repo is **not** the runnable PCVH sandbox.

**Users — read first:** [`docs/FRAMEWORK_ENTRY_USER.md`](docs/FRAMEWORK_ENTRY_USER.md) (plain-language opt-in). Then [`docs/COLLABORATION_PROPOSAL.md`](docs/COLLABORATION_PROPOSAL.md) when you want the compressed proposal surface.

**Agents:** [`adapter/shared/FRAMEWORK_ENTRY_BOOTSTRAP.generic.md`](adapter/shared/FRAMEWORK_ENTRY_BOOTSTRAP.generic.md) → [`adapter/shared/SESSION_START.generic.md`](adapter/shared/SESSION_START.generic.md) after mutual go. This checkout is the **spine only**. `{CANON_ROOT}` = this repo root.

---

## What this repo is / is not

| In this repo (kernel / spine) | Not here |
|-------------------------------|----------|
| T0, canon, plan-draft + A′ skills under `agent-home/skills/` | Sandbox image, `pcvh-*` scripts, operator Ansible |
| `docs/` meta + **FRAMEWORK_ENTRY_USER** | Test-group install playbook, host step logs |
| `PRODUCT_MANIFEST.json` — `{HUB_ROOT}` / `{AGENT_HOME}` | Full sandbox tree (`container/`) |

Sandbox / test-group **install and verify** live in the **staging** checkout (where this kernel is a submodule). Do not duplicate them here.

**Kernel-only checkout:** clone this repo for the spine; copy `agent-home/skills/` into host `{AGENT_HOME}/skills/`.

---

## Start (Claude Code)

This checkout has no `CLAUDE.md`. Claude Code does **not** load the framework on launch.

From the repo root (positional prompt, or paste the same sentence after `claude` is idle):

```bash
claude --model sonnet "Read adapter/shared/FRAMEWORK_ENTRY_BOOTSTRAP.generic.md and follow it. CANON_ROOT is this repo root."
```

A new folder may ask you to trust the workspace first. After **L** (`yes` / `load`), the agent loads the provisional pack and gives **B1**. Mutual **go** is B1(agree) plus your exact `I agree`.

---

## Key paths

| Path | Role |
|------|------|
| [`LICENSE`](LICENSE) | Apache-2.0 |
| [`AUTHORS.md`](AUTHORS.md) | Copyright / credit |
| [`TRADEMARK.md`](TRADEMARK.md) | **Splice** name |
| [`PRODUCT_MANIFEST.json`](PRODUCT_MANIFEST.json) | FCP / FFP export index |
| [`docs/FRAMEWORK_ENTRY_USER.md`](docs/FRAMEWORK_ENTRY_USER.md) | User go/no-go summary |
| [`rituals/rituals.json`](rituals/rituals.json) | NL ritual catalog (kernel ships this name only) |
| [`flows/draft-plan.flow.product.md`](flows/draft-plan.flow.product.md) | Living-plan lifecycle |
| [`flows/FLOW_INDEX.kernel.md`](flows/FLOW_INDEX.kernel.md) | Kernel flows — draft-plan, e2e, incident-lessons |
| [`flows/e2e.flow.product.md`](flows/e2e.flow.product.md) | Finite e2e cycle (peer to draft-plan) |
| [`plans/plan-draft-entry.product.md`](plans/plan-draft-entry.product.md) | discuss / update / promote / build phrases |

**License:** [Apache-2.0](LICENSE) · **Edition:** `framework-v1-kernel` (see manifest)