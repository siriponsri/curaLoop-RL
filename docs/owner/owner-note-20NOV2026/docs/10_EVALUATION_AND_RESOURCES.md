# Conductor v4: finite readiness-to-results plan and resource accounting

**PROPOSED / NOT_RUN / NOT_AUTHORIZED.** This is a concrete future work order for one bounded scientific-workflow learning study. The companion `config/research_design.json` (package-root path) is authoritative for counts. The current user request authorizes package preparation, not execution. No v3 budget or experiment permission carries over.

## 1. Fixed proposed envelope

| Quantity | New proposed ceiling | What it means |
|---|---:|---|
| Independent dependency groups | 96 planned: 48 train / 16 development / 32 test | Availability/disjointness unverified; not 96 presumed independent targets |
| Dossiers per group | 4 | Same source-defined requirements; two orderings are repeated views |
| Candidate target IDs inspected | 160 | One preordered acquisition reserve; no endless target search |
| Training budgets | 8 and 12 | Uniformly sampled interaction allowances |
| Primary test budget | 12 | All budgeted policy families |
| Secondary test budgets | 8 and 16 | Six non-LLM families only; LLM secondary runs not planned |
| RL runs | 2 settings × 3 seeds = 6 | At most 20,000 episodes and 50,000 optimizer updates each |
| Accounted replay/interaction operations | 1,600,000 | Includes training, diagnostics, validation, final evaluation and bounded reserve |
| Model calls | 1,440 | Frozen model only; no LLM weight training or hidden calls |
| Aggregate CPU | 240 core-hours | Summed process CPU consumption, not wall hours |
| Allocated GPU | 48 device-hours | Includes loading, idle allocations and failed attempts |
| Active RAM | 32 GiB | Total active process RSS cap; capacity unverified |
| Additional disk | 32 GiB | Raw cache, state references, traces, models and headroom |
| Scientific transfer | 4 GiB | All response bodies/metadata and failed/retried transfers counted |
| Scientific request attempts | 12,000 | Counts transport retries, discovery and acquisition metadata |
| Activity records | 250,000 total; 5,000 per candidate target | A cap, not permission to truncate a supposedly complete target |
| New model downloads / paid service spend | 0 / 0 | Missing artifacts or paid access are a stop condition |
| Elapsed window | 42 days | Planning ceiling, not a staffing or completion guarantee |

All hardware and throughput assumptions are **UNVERIFIED**. These ceilings limit possible authorized work; they are not promises that the study fits. Expected human work is roughly 80–140 hours for planning purposes, with high uncertainty from source eligibility, oracle disagreements and implementation readiness. Record actual effort rather than treating this range as a measured estimate.

Maximum execution concurrency: four CPU equivalents combined, one GPU and one model request. Source acquisition is a single conservative request stream. Existing retained model bytes are inventoried; no pull, upgrade, replacement quantization or CPU inference fallback occurs automatically.

## 2. One staged work order

| Stage | Required output | CPU cap | GPU cap | Planning window |
|---|---|---:|---:|---|
| P0: reconcile/readiness | Latest instructions/handoffs; protected boundaries; exact installed artifacts and resource inventory | 8 h | 0 h | Days 1–2 |
| P1: bounded acquisition/specification | One-release source manifest, dependency components, eligible split, independent scientific specification | 40 h | 0 h | Days 2–10 |
| P2: harness and one calibration | Typed replay environment; gate/oracle separation; bounded diagnostics; one pilot; freeze or stop | 32 h | 8 h | Days 8–16 |
| P3: bounded learning | Six fixed RL runs; fixed non-RL fits; five development checkpoints/run; one selected setting | 100 h | 0 h | Days 15–25 |
| P4: locked final evaluation | All main/secondary dispositions, no policy updates, primary LLM baseline | 40 h | 36 h | Days 25–34 |
| P5: analysis and product review | Statistics, cost ledger, 32 live product scenarios, owner report and verified artifacts | 20 h | 4 h | Days 34–42 |
| **Total** | One account; unused allowance closes | **240 h** | **48 h** | **42 days** |

Overlapping indicative windows do not authorize simultaneous operations beyond the concurrency cap. All stages are future work. Documents may be inspected and static schema/fixture examples validated now, but those activities are not empirical readiness evidence, source coverage, training episodes or experimental results.

## 3. Readiness and one finite calibration

Read the latest local instructions, root handoff and uncommitted status before any authorized future repository work. Reconcile CuraLoop and Patent-to-Pilot independently. Preserve frozen negative results and hidden sets. The pinned Patent-to-Pilot handoff reports active AM-7 work and sealed TEST; live process status was not verified. Do not touch those jobs or sealed outcomes. Its active-job status must not be overwritten by CuraLoop's closed-account status.

P0/P1 must establish the exact source release/endpoints, schema, model digest/runtime, available RAM/VRAM/disk, licensing/access status and source dependency graph. These are currently unknown. Complete the dependency/eligibility check before the confirmatory freeze. If 96 usable disjoint groups cannot be obtained within 160 candidate targets and the data caps, return the actual frame and a consolidated owner decision; do not reduce the test set or change benchmark/model automatically.

One development phase uses the 16 development groups. The deterministic pilot runs four scripted reference/sanity controllers at both training budgets and both candidate orderings. A small LLM pilot uses eight development groups, two orderings and budget 12. The pilot measures costs and validates parsing, action masks, registry behavior, oracle/gate independence, complete/partial outcomes, failed calls and source-caching semantics. It also examines whether any meaningful feedback-dependent decisions exist.

At most **two consolidated engineering correction cycles** may repair concrete parser/schema/implementation defects within the same fixed reserves. They may not search alternative models, data sources, reward families or favorable test effects. After that, freeze or return a feasibility report. No extra calibration round is created by renaming it qualification, readiness-2, external-3 or a new goal.

Before learning starts, freeze: source/split hashes, task requirements, action features/templates, operation accounting, core algorithm and two settings, controller seeds, baselines, diagnostics, development checkpoints, final budget matrix, statistical endpoints and stop rules. Development may select the one prespecified setting and comparator b*. Final response/outcome access occurs only after those choices are recorded.

## 4. Exact model-call ledger

Main learning and the six non-LLM evaluation arms make no LLM calls. The fixed LLM planner is a training-free comparator at budget 12, where planning and its associated scientific action each consume one interaction. An invalid model output or model timeout terminates the episode; a separate hard six-model-call cap applies at budget 12.

| Component | Formula | Maximum model calls |
|---|---|---:|
| Primary final LLM comparator | 32 groups × 2 orderings × 3 decoding seeds × floor(12/2) | 1,152 |
| Development LLM calibration | 8 groups × 2 orderings × 1 seed × floor(12/2) | 96 |
| Live GUI/MCP product acceptance | 32 scenarios × at most 2 calls | 64 |
| Engineering reserve | Total across at most two correction cycles | 128 |
| **Total** | No hidden planner/judge/retry/synthesis calls | **1,440** |

The final LLM comparator is **NOT_PLANNED at budgets 8 or 16**. Trajectory prefixes do not substitute for budget-conditioned evaluations. The LLM uses the same allowed tools and deterministic release/rendering path. A stop consumes a planning call but needs no tool call; budget exhaustion triggers the common final renderer. There is no extra final natural-language generation in the main evaluation.

Three decoding seeds do not create three independent targets. Deterministic references are computed once where outputs are identical and reused transparently. They are not presented as three experimental replications.

## 5. Replay, learning and evaluation operation ledger

The following upper bounds count charged interaction opportunities or explicitly bounded local diagnostic evaluations. Actual model requests also appear in the separate model ledger; do not add these two ledgers as if they were disjoint costs.

| Component | Formula / declared cap | Maximum accounted operations |
|---|---|---:|
| RL training | 6 runs × 20,000 episodes × 12 maximum interactions | 1,440,000 |
| Four macro strategies for bandit/demo preparation | 48 train groups × 4 orderings × 4 strategies × (8+12) | 15,360 |
| RL development checks | 6 runs × 5 checkpoints × 16 dev groups × 2 orderings × (8+12) | 19,200 |
| Bandit/imitation development checks | 6 fitted models × 16 dev groups × 2 orderings × (8+12) | 3,840 |
| Deterministic development pilot | 4 scripts × 16 dev groups × 2 orderings × (8+12) | 2,560 |
| Six non-LLM final policy families | 6 × 32 test groups × 2 orderings × 3 seeds × (8+12+16) | 41,472 |
| Final LLM primary interactions | 32 × 2 × 3 × 12 | 2,304 |
| Development LLM interactions | 8 × 2 × 12 | 192 |
| Live product tool/control allowance | 32 scenarios × at most (8 non-model + 2 model) interactions | 320 |
| Engineering interaction allowance | At most 128 model + 128 associated tool interactions | 256 |
| Complete-retrieval final reference | 32 groups × 2 orderings × 64-reference-interaction cap | 4,096 |
| Development bounded enumeration | Hard diagnostic transition-evaluation cap | 50,000 |
| **Explicit subtotal** | Sum of rows | **1,579,600** |
| **Unallocated remainder to hard cap** | For logged bookkeeping/declared diagnostic operations, not new experiments | **20,400** |
| **Total hard cap** | No automatic refill | **1,600,000** |

The preparation table uses four training candidate orderings for cheap macro-strategy coverage; the scientific final evaluation uses two. Reordering the same four dossiers does not increase the number of independent source examples. Learned baselines can reuse the recorded scripted/macro-strategy training pool; imitation does not use RL demonstrations under a non-RL label. No new environment interaction is concealed by a replay-buffer read. CPU spent on replay sampling, optimizer steps, local candidate enumeration, masking, gates and fitting is counted separately even though it does not consume another source-call credit. The 1.6-million cap bounds transition/charged-interaction records and declared diagnostic evaluations, not every machine instruction or local function invocation.

The replay buffer is capped at 100,000 transitions and the six RL runs at 300,000 optimizer updates total. Store hashes/references to immutable source observations rather than duplicating full payloads in every transition. Proposed disk allocation is 12 GiB raw/cache, 4 GiB traces, 3 GiB features/replay, 1 GiB small models/configs, 4 GiB temporary work and 8 GiB headroom. If complete audit records do not fit, stop; do not silently discard failure traces or provenance.

## 6. Acquisition and support checks

Acquire from one official ChEMBL release using the fixed public frame. Retain page chains, request parameters, response hashes, record IDs and joined assay/document provenance. Scientific transfer is capped at 4 GiB and request attempts at 12,000, including errors/retries. At most three transport attempts per request are allowed under the same cap; honor source retry/backoff instructions. Inference/evaluation has no automatic model retries.

Activity records are capped at 5,000 per candidate target and 250,000 total across selected and reserve targets. A target exceeding the completeness cap is ineligible under this bounded frame; it is not “complete after the first 5,000 rows.” Record metadata-only candidates and exclusion reasons. Any ordinary source request needed to discover candidates consumes the acquisition budget.

The replay environment must support all legal actions in its frame using actual acquired responses or exact deterministic transformations whose meaning is declared. A source response missing from the cache cannot be replaced by an LLM prediction and then scored as real tool feedback. Release changes or incomplete joins stop the snapshot freeze. No full database dump, alternative provider or new source family is an automatic contingency. Main replay does not estimate live network-failure prevalence; injected timeout/malformed-response product fixtures are labeled synthetic acceptance checks and never added to natural scientific exposure counts.

## 7. Capacity formulas and measured preflight

The resource ceilings are independent constraints: a total that fits may still exceed a phase cap or RAM/VRAM. Use the measured pilot condition mix and booked overhead, not an average from a favorable short prompt.

- **Model time:** `H_model = sum(call wall seconds)/3600`. Include cold loads, failed calls, controller waits while the GPU remains allocated and explicit administration overhead. For illustration only, 1,440 calls at 30/60/90 seconds require 12/24/36 model-hours; a 15% margin gives 13.8/27.6/41.4 hours. These are scenarios, not measured expectations. At 120 seconds the same scenario becomes 55.2 hours and fails the 48-hour total cap.
- **CPU time:** `H_CPU = sum(process user+system CPU seconds)/3600`, plus explicitly booked unmetered overhead. Four busy cores for one wall hour can consume four core-hours. Track environment transitions and optimizer/fitting costs separately.
- **Replay forecast:** `T_env = N_steps × observed seconds per step` is only the environment component. Add measured gradient updates, feature building, independent scoring, serialization and bootstrap analysis. Do not infer training feasibility from fast cache reads alone.
- **Trace footprint:** `D_trace = N_events × observed bytes per event`, including indices and error records. Data transfer and retained disk are different quantities.
- **Break-even:** when a comparable measured cost unit is available, `N* = (C_train_RL − C_train_baseline)/(C_deploy_baseline − C_deploy_RL)`. If the denominator is nonpositive, there is no finite cost break-even on that metric. Report model/tool/CPU/GPU measures separately unless an explicit price schedule justifies conversion.

Readiness must measure at least median/p90 call time, token sizes, parse failure, model loads, peak RAM/VRAM, environment-step time, optimizer-update time and trace bytes. A p90-informed forecast is a conservative scenario, not an exact tail bound. Before freeze, choose one fixed request timeout and record it; the candidate ceiling is 120 seconds, not a measured requirement. A timed-out attempted interaction is charged and retained. Do not reduce scientific task scope or swap models automatically to make the forecast fit.

Historical live-source response times, if logged, may support a separately labeled latency scenario. Cached replay wall time cannot establish live network latency or operational speedup. The product acceptance set provides a limited live check of the integration, not an independent large efficacy study.

## 8. Endpoint and analysis checklist

Primary: equally weighted dependency-group mean supported completion at budget 12, R0 minus development-selected b*. Report absolute completion for all controllers; wrong/unsupported release; requested-dossier coverage; partial evidence; stop/abstention; invalid/blocked calls; runtime failure; budget compliance; all call/compute costs; and selected-setting provenance.

All requested dossiers remain in the denominator. An unattempted planned episode is NOT_RUN and indicates an incomplete study, not a fabricated failure observation. An attempted interrupted episode is retained with its actual terminal disposition and unresolved dossiers. Distinguish scientific outcome, execution state and scoring state. At zero released coverage, conditional error risk is NA rather than zero.

Use 10,000 paired group-bootstrap resamples, keeping all arms/orders/seeds/budgets inside a group. Never report thousands of bootstrap samples or training episodes as independent experiments. Report dependence discovered after freeze and its consequence rather than asserting independence from nominal target IDs.

Record the primary result before secondary ablations. A proposed five-percentage-point practical improvement is for owner review, not a significance gate. Negative effects, broad intervals, deterministic/bandit dominance and zero sequential value are valid results. Do not reopen calibration or harvest a different benchmark when they occur.

### Planned sample size and precision

The 32 final dependency groups are a budget-constrained proposal, not a powered guarantee of detecting a five-point completion gain. As an illustrative normal-approximation scenario only, a paired group-difference standard deviation of 0.10, 0.25 or 0.50 gives an approximate 95% half-width of 3.5, 8.7 or 17.3 percentage points using `1.96 × SD / sqrt(32)`. Actual paired bootstrap intervals may differ. Development-only variance and dependence diagnostics should inform the owner’s pre-freeze feasibility judgement; do not inspect test effects or automatically enlarge the cohort. Wide intervals remain an inconclusive result, not a reason to switch tasks.

## 9. Stop and change-control rules

| Trigger | Required outcome |
|---|---|
| Exact retained model/runtime missing or materially changed | Report inventory; no download/upgrade/substitution |
| Insufficient independent eligible source groups | Return feasible frame and one owner decision before confirmatory freeze |
| No meaningful feedback-dependent decision problem | Report deterministic/bandit sufficiency; do not manufacture RL difficulty |
| Oracle/gate common implementation or unresolved scientific disagreement | Stop scientific freeze; identify discrepancy |
| Replay lacks legal action support | Report unsupported counterfactuals; do not fabricate tool responses |
| More than two engineering correction cycles needed | Close with partial implementation/feasibility report |
| Resource or acquisition forecast exceeds any remaining cap | NO_GO_CAPACITY before expensive stages; no automatic refill |
| Final source/semantic defect discovered | Preserve original outputs; version the deviation; no retroactive favorable relabeling |
| Learning adds no benefit or is worse | Complete analysis and report the negative result |
| Patent branch requires active/private PTP state | Do not access it; use only separately approved versioned public evidence |

The one approval decision, when requested in a future session after local status reconciliation, should cover this exact main-study envelope, selected tools, data acquisition, hardware locations, source access and immutable boundaries. Routine authorized milestones then proceed without repeated permission requests. Material scope changes return to the owner once with a concrete revision.

## 10. Required owner report before a manuscript

Deliver completion status; frozen manifests and hashes; eligibility/exclusion flow; independent oracle validation; exact controller choices; primary effect and interval; every strong baseline; feedback-ablation result; budget curves and limitations; actual training/inference/acquisition costs; amortization analysis where justified; all failures/deviations; whether the GUI/MCP slice passed its 32 acceptance scenarios; and the remaining evidence for ESE/JSS or another justified venue.

Patent integration remains a future bridge item, not a condition for finishing this study. No new manuscript is drafted before the owner reviews the actual results. All old negative AL/RL evidence and frozen/private outcomes remain protected throughout.
