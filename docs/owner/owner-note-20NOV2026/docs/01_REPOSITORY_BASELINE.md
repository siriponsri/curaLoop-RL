# CuraLoop repository baseline and reuse

Observed 20 November 2026 through the GitHub connector. Default branch `main` resolved to `a8378f4d5398c6be9fc71957b8c25a8135bdf60c`. The root instruction's latest closeout is Solo Product v1, dated 15 November; the root HANDOFF begins with an older 13 November closeout. Read both, and follow the newer applicable closeout rather than an old active section. No Windows working tree or current dr-train process was inspected.

## Verified source anchors

| Source | Inspected meaning |
|---|---|
| [AGENTS.md](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/AGENTS.md) | Latest bounded-product closeout; historical approvals do not reopen accounts |
| [Solo owner report](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/docs/08_agent_rd/SOLO_PRODUCT_V1_FINAL_OWNER_REPORT_20261115.md) | Working compound QC/descriptor triage, persisted jobs, export and recovery; developer acceptance scope |
| [Engineering memory](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/docs/00_project/ENGINEERING_MEMORY.md) | Preserve legacy validator bytes, handle unknown attempts/costs honestly, separate prepared environments from runtime |
| [MCP v1](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/src/curaloop_rd/mcp_v1.py) | Implemented bounded stdio JSON-RPC/MCP subset, protocol string 2025-11-25, cached metadata/readiness tools; no live retrieval/model/destination client |
| [MCP v2](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/src/curaloop_rd/mcp_v2.py) | Reuses v1 transport with additive portfolio/export views |
| [Local workflow routes](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/api/local_workflow_routes_v1.py) | `/api/v1/local-workflow` jobs, review/clarify/approve, cancel/resume, artifact and structure routes |
| [Solo product routes](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/api/solo_product_routes_v1.py) | Separate bounded runtime start/stop, samples and backup |
| [Evidence ledger](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/src/curaloop_rd/local_agent_v1/evidence.py) | Host-owned evidence events and artifact identity; model declarations cannot create validation events |
| [Product bundles](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/src/curaloop_rd/local_agent_v1/product_workflow.py) | Build/validate/inspect versioned workflow artifacts |

The existing MCP code is real source, but it does not establish a tested general-purpose remote MCP client, an online scientific connector catalog or a Patent-to-Pilot integration. Preserve it while designing an additive adapter layer.

## Historical evidence to retain

The Solo report records 24/24 fixed EN/TH acceptance cases, 58 product/archive checks and 32 frontend checks. The EN/TH cases are paired versions of 12 scenarios. They establish the stated developer-tested product scope, not 24 independent scientific tasks or comparative agent benefit.

The earlier AgentRD closeout records P and B2 at 67/96, B0 at 96/96 and B1 at 60/96; the paired P/B2 outputs were identical. This is retained counterevidence against assuming that another agent wrapper automatically improves results. Earlier RL/AL findings remain negative/inconclusive under their original conditions. The new external benchmark comparison remains NOT_RUN and its effect NOT_ESTIMABLE. [Historical owner report](https://github.com/siriponsri/curaLoop-RL/blob/a8378f4d5398c6be9fc71957b8c25a8135bdf60c/docs/08_agent_rd/FINAL_OWNER_REPORT_20261111.md).

## Additive reuse decisions

Reuse GUI conventions, deterministic RDKit computation, job identity, recovery, evidence receipts and model-provider separation. Add new modules rather than changing hash-pinned legacy validators. Keep existing model/data references as inventory candidates until the local owner session rechecks them.

Do not auto-expose the complete existing OpenAPI. `api/main.py` includes historical study and generic mutation routes, including CF1 paths. A curated capability allowlist must exclude protected studies, historical run mutation and old account controls.
