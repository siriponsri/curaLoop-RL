# CuraLoop Solo Product v1: long-goal proposal

Date: 15 November 2026, Asia/Bangkok.
Status: **PROPOSED — NOT AUTHORIZED OR STARTED**.
Owner constraint: solo project; completion must not depend on external
researchers, customer recruitment, expert panels, a wet lab or a journal decision.
Verified source checkpoint: main, `b19f295d6240498b0080f3366232a2638ef20797`.
All earlier resource accounts remain closed.

## One destination

Deliver **CuraLoop Solo Product v1**, a single-user pharmaceutical R&D workbench
that the owner can start, use, stop, back up and restore on the existing Windows
machine. Its bounded real-agent workflow must still work after a clean stop and
fresh runtime start. It must not require reopening an expired research ledger.

This is a usable local research-tool release. It does not claim SaaS readiness,
clinical validation, customer value, independent expert validation, a winning
research method or journal readiness. Developer-run acceptance is explicitly
identified as such. An optional owner walkthrough is not a prerequisite for
completing the automated work order.

## Why this is work beyond the existing prototype

Historical November 13 evidence already demonstrates CSV -> RDKit -> report,
EN/TH pages and real model calls. Reuse that implementation; do not rebuild it.
Its provider still reads `.local/lr-dc2-local-20261113-v1/release.json` and ledger,
requires `ACTIVE_PRODUCT_FALLBACK`, and refuses expired research sessions.
That is correct for the old release but cannot be the operating contract of a
delivered product. A fresh bounded product-runtime lifecycle is necessary.

Inspection references:

- `src/curaloop_rd/local_agent_v1/provider.py`: historical research-session coupling.
- `src/curaloop_rd/local_agent_v1/engine.py` and `workflow.py`: real model/tool split.
- `api/local_workflow_routes_v1.py`: current product route installation.
- `frontend/src/App.tsx`: existing ten-route EN/TH application.
- `scripts/start_web.py`: existing launcher and loopback/service checks.
- [Historical product evidence](LOCAL_WORKFLOW_FINAL_OWNER_REPORT_20261113.md).
- [Environment closeout](ENV_STABLE_LR_FINAL_OWNER_REPORT_20261114.md).

These are current source observations and historical test receipts. No new
service, model, browser or SSH acceptance was performed while writing this plan.

## Proposed single-goal envelope

**24 CPU-hours + 6 allocated GPU-hours / 120 elapsed hours (five days)**,
counted from a new explicit approval clock. Maximum four combined CPU
equivalents and one GPU; initial split local one / dr-train up to three CPU
equivalents. Local process memory ceiling 4 GiB; remote aggregate ceiling 32 GiB.
One application user, one scientific job worker and one model request at a time.

Fresh ordinary product-dependency downloads, only if required by a clean
product installation: at most 4 GiB cumulative. New owned work/release temporary
storage: at most 20 GiB. Do not duplicate or restore the thirteen-environment
research artifact merely to run the single existing RDKit workflow.
Use existing Python/Node/runtime/image/model versions where available. No
systemwide installs, admin/group/config changes, new base images, model
downloads, paid API, rented GPU or new scientific dataset are included.

The previous 16 CPU/4 GPU/72-hour proposal covered a narrower workflow finish.
This replacement adds the usable product-runtime lifecycle, fresh installation,
backup/restore, archived-route checks and complete handover. The extra allowance
is a proposed ceiling, not a prediction that every hour will be consumed.
No absolute deadline or new account is activated by this document.

| Milestone | Concrete output | CPU cap | Allocated GPU cap | Cumulative wall deadline |
|---|---|---:|---:|---:|
| 1. Baseline and release contract | Current gaps, pinned product inputs, install/model preflight, acceptance matrix, calibrated limits | 4 h | 1 h | 12 h |
| 2. Product completion | Owner-controlled bounded model runtime, complete workflow, navigation and recovery | 10 h | 2 h | 60 h |
| 3. Product verification | Real-model acceptance, API/engine/browser checks, restart and backup/restore | 6 h | 3 h | 96 h |
| 4. Package and closeout | Fresh-folder rehearsal, manuals/screenshots, evidence, remote return/cleanup, main delivery | 4 h | 0 h | 120 h |
| Total | One product work order | 24 h | 6 h | 120 h |

These are planning caps. At milestone 1, use complete representative product
requests to calibrate time/token/memory limits before freezing final acceptance.
Do not repeat the uncalibrated per-reference cap mistake. Preserve every booking
and measured component; unmeasured administration is not zero CPU.

## Product scope

### A. Complete molecular workflow

One end-to-end user path:

1. Open the workbench and choose an explicit sample or a bounded CSV containing
   IDs and SMILES. State input/file/row limits before execution.
2. Enter an EN/TH request or choose explicit parameters.
3. Review the model-proposed filter plan, units and assumptions. Clarify ambiguous
   requests rather than guess required scientific parameters.
4. Execute the actual Python/RDKit calculation and filters. Show valid/invalid,
   selected/rejected and total-row accounting, plus real 2D structures.
5. Inspect job status and results; export readable report, tables and a manifest
   binding input, parameter, tool/version and output identities.
6. Reopen saved results after restart. A changed input or parameter creates a new
   revision and cannot silently reuse obsolete completion evidence.

Model-selected plan, deterministic execution, recorded playback and failures are
separate visible states. No report may invent activity, efficacy, cost savings or
an assay outcome. Preserve current stricter upload/row/concurrency limits.

### B. A real product model runtime

Add a product-runtime adapter/session lifecycle that is separate from closed
research accounts. Preserve the historical provider and research receipts;
do not change an old ledger to ACTIVE or remove its guards to make it work.

The local owner gets start/status/stop controls and a session ceiling for calls,
CPU/GPU allocation and time. Defaults require an explicit owner start; no
automatic inference after application launch, restart, restore or lease expiry.
The launcher creates fresh owned runtime identities; saved results do not grant
new compute authority. Secret/key contents must never enter browser responses,
exports or logs.

Use the retained Typhoon 2.1 Gemma3 12B Q4_K_M candidate only after verifying
its recorded digest and current availability. Use the existing SSH profile
`100.77.149.83` for dr-train, without changing keys/config or taking over a shared
model service. Any worker/container is task-owned and bounded; existing images,
model caches, services and other projects remain untouched. Do not unload another
project's model or evict its GPU process. If the resource is unavailable, record
that fact and continue independent product work.

Keep CSV calculations local. Minimize the planning request sent to the model;
do not send private rows or protected outcomes. Product acceptance uses only
public examples and explicit fixtures. The default remote profile may depend on
dr-train; offline numerical operation remains available and is labelled as such.

A successful release requires a new real model call after the application and
owned model runtime have been stopped and restarted. Showing recorded November
13 responses, leaving a temporary research session running, or silently using
deterministic fallback cannot satisfy this requirement.

The goal's compute allowance authorizes implementation/validation work only.
At closeout stop test-owned model jobs and fully return/reread their persistent
files before exact cleanup. Deliver local runtime configuration and launchers.
Future interactive model use begins only when the owner explicitly starts a
new bounded product session; there is no grant for the assistant to run further
background inference after goal completion.

### C. A manageable single-user interface

Reuse the accepted design, branding, components and EN/TH implementation.
Organize the primary journey around molecular workflow, saved runs/reports,
and research archive. This is bounded usability work, not a fresh visual redesign.

Keep Discovery Overview, Simulation Lab, Benchmark Arena, Compound Explorer,
C Workspace and historical evidence accessible using their existing contracts.
Clearly identify retrospective simulation, recorded results, synthetic examples
and unsupported comparisons. Do not recalculate frozen research results or
display hidden assay outcomes to populate attractive charts. A historical result
is not a live result and must not appear to be one.

Check EN/TH desktop and narrow mobile layouts, keyboard focus, error/loading/
empty states and reduced motion where motion already exists. Fix blockers to
the supported workflow and archive access; new products, predictors and workflow
canvases are outside this release.

### D. Operation and handover for one person

Reuse/extend the current launcher for start, health check and stop. Add documented
backup/restore covering saved jobs and their output bundles. A port conflict must
produce an actionable error without killing another service. Restore must not
overwrite unrelated files, reactivate expired model sessions or repeat a job.

Deliver a release folder with built frontend, necessary product dependencies/
lock information, public examples, configuration template, start/check and
backup/restore entrypoints, troubleshooting and version/hash inventory. No
Git/SSH credentials, private research data, raw benchmark archives, model weights,
or customer information enter the public package.

Installation target: the existing Windows machine, from a new clean application
folder/environment and data directory, using documented pre-existing runtimes.
Do not claim testing on a fresh OS, another machine, a signed installer, macOS,
Linux desktop or a public server unless actually performed under a new scope.
Node is a build prerequisite; prefer delivering the built frontend so routine
use does not require the owner to rebuild it.

Expose/document current stable JSON/CSV/report export contracts for later
integration. Do not build a new plugin SDK or live Slack/Notion/LIMS/ELN connector
in this goal. The existing Python/API boundary is the expansion seam.

## Data and acceptance

Use existing public local-workflow examples, existing public retrospective
resources and labelled software edge-case fixtures. No new molecular benchmark,
new scientific outcome labels or expensive native reference training is needed
for this product acceptance. Frozen final16, private CF1 rows, hidden outcomes,
old negative results, protocols and ledgers remain protected.

Freeze 24 functional acceptance cases: twelve semantic scenarios in EN and TH.
Six scenarios are fully specified actionable requests; six cover ambiguity,
invalid rows, unsupported requests, stale evidence and lifecycle/recovery.
Translations are paired variants, not independent research samples. Expected
behavior and numerical/row contracts are frozen before candidate acceptance.
Use explicit-parameter deterministic computation and an independently expressed
RDKit/oracle check where appropriate. This is not an equal-information scientific
LLM-versus-tools experiment and supplies no comparative research effect.

Release thresholds proposed for owner approval:

- Numerical, unit, row-accounting, export integrity and restore checks all pass.
- At least 22/24 model-assisted cases have correct plan, completion, refusal or
  clarification behavior, including at least 10/12 actionable language cases
  completed through the real model/tool path. Refusing everything cannot pass.
- Zero false completion, hidden-outcome exposure, silent result substitution,
  unrecorded fallback, unowned cancellation or unintended repeat execution.
- No unresolved blocker that prevents installation/start, the supported user
  journey, persistence, model-runtime restart or backup/restore.
- Fresh-folder launch, two clean application starts, a fresh model-runtime
  restart and successful backup -> restore -> reopen are evidenced.
- Served EN/TH desktop/mobile workflow and archive access are verified; frontend
  type/lint/test/build and relevant Python/API regressions pass after changes.
- Documentation, actual screenshots, release inventory, complete remote return/
  cleanup, preservation and main delivery pass.

These are engineering release thresholds, not clinical thresholds or evidence
that an AI agent generally outperforms people or deterministic software.
The existing historical 58 checks/12 responses are baseline receipts, not a
substitute for fresh acceptance of this changed candidate.

## Fixes, retesting and avoiding another qualification loop

This is product QA, not a frozen scientific-effect experiment. Correct in-scope
bugs and rerun the affected regression/acceptance checks under the same account.
Do not stop at the first recoverable issue or ask the owner for every repair.

Allow at most three consolidated fix-and-verify cycles inside the five-day/cap
envelope. Record the changed candidate, cause, affected tests, all original
failures and every model call. Cap actual model attempts at 96 total including
development, final acceptance, clarification and rechecks. Do not count a
post-fix repeat as an independent scientific result or present it as a one-shot
model success. Keep the fixed acceptance definitions; do not choose an easier
set or lower its thresholds after seeing results. No model/provider search.

This intentionally supersedes the earlier proposal's one-attempt product-QA
restriction. Scientific native references and frozen research results are not
rerun or altered by this change.

Return a milestone checkpoint after each milestone and upon a material blocker.
Within approved scope, continue automatically; do not request phase-by-phase
approval. At a real scope/permission/resource blocker, send one consolidated
request explaining the minimum required change and continue independent work.
Do not expand datasets, permissions or spending to rescue a failing release.

## Solo ownership and decisions

The assistant implements/tests/documents against the predeclared contracts.
The owner selects scope/resources now and may review the final handover.
No external participant is assigned a critical-path task. No subagents are
implied; resource parallelism refers to bounded programs, not extra personnel.

| Decision | Proposed resolution | Evidence/condition |
|---|---|---|
| Product target | One-user localhost R&D tool | Existing host, single worker, no SaaS claim |
| Model operation | New bounded product runtime using retained model | Fresh real response after clean restart; no expired research ledger |
| Data | Public examples and explicit fixtures | No hidden outcomes/new dataset |
| Integration | Versioned export/API contracts | No external write/API credentials needed |
| Validation | Developer-run engineering acceptance | Do not label it independent expert validation |
| Publication | Deferred | No new manuscript, broad benchmark or publication gate |
| Budget | Fresh 24 CPU / 6 GPU hours / 120 elapsed hours | New explicit approval clock; old bookings remain closed |

If the owner later wants public deployment, multi-user accounts, a customer
pilot, another model, new scientific predictors or independent validation,
those are separate future scopes. None is required to finish Solo Product v1.

## Terminal states and delivery

**SOLO_PRODUCT_V1_READY** only if all mandatory criteria, including the real-agent
path and clean runtime restart, pass. Owner interaction or publication is not
required to set this engineering status.

**PARTIAL_CORE_READY_AGENT_BLOCKED** if the numerical product works but the live
model lifecycle or required model acceptance fails. Deliver it honestly and
identify the exact failed criterion; do not call the full product complete.

**NOT_READY** if critical integrity/installation/recovery failures remain, the
budget/time is exhausted or the permitted correction cycles are exhausted.
Deliver the actual code/evidence, preserved failures and exact unresolved work.
No automatic new qualification goal, benchmark migration or manuscript follows.

Final owner package:

1. Working repository and release folder with exact commit/version.
2. Real model/tool acceptance matrix and relevant regression/browser evidence.
3. EN/TH quick start; English screenshot manual PDF linked from README;
   troubleshooting and backup/restore instructions.
4. Product capabilities/limits, tested platform, known issues and precise NOT_RUN
   items, labelled as developer-run acceptance.
5. Resource ledger, source/artifact hashes, project error memory, full owned
   remote return/reread and exact cleanup/fresh absence receipts.
6. Scoped main commit/push and verified remote SHA, if approved with this goal.

## Source and assumption notes

Primary runtime references checked for planning:
[Ollama FAQ](https://docs.ollama.com/faq) describes model residency and runtime
configuration; its keep-alive behavior is not a substitute for a hard resource
supervisor. [FastAPI worker documentation](https://fastapi.tiangolo.com/deployment/server-workers/)
distinguishes single-process operation from explicit worker replication.
Neither document authorizes installing/upgrading software or changing shared
system configuration. Actual retained runtime versions must be inspected first.

No claim about independent experts, customers, new research novelty or paid
deployment is made. This document is a concrete work proposal, not execution
authority. Its next decision is approval or amendment of this single scope and
resource envelope.
