# Kernel flow index

Baked-in flows (this tree only):

| Flow ID | Definition | Role |
|---------|------------|------|
| **draft-plan** | `{HUB_ROOT}/flows/draft-plan.flow.product.md` | Living plan: discuss → update → promote → build |
| **e2e** | `{HUB_ROOT}/flows/e2e.flow.product.md` | Finite cycle: iterate → measure → audit → improve the loop |
| **incident-lessons** | `{HUB_ROOT}/flows/incident-lessons.flow.product.md` | Incident → RCA → approved lesson; pair with memory loop (**MEMLOOP1**) / **LTL1** |

**Compose:** draft-plan decides; e2e runs cycles; **incident-lessons** is the miss path; memory loop (**MEMLOOP1**) retrieves/uses on events. Lessons re-enter via **`update plan`**.
