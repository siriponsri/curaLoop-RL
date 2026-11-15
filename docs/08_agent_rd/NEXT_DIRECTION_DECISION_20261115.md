# CuraLoop next-direction decision

Date: 15 November 2026, Asia/Bangkok.
Status: **PROPOSAL ONLY. NO NEW GOAL, COMPUTE, DOWNLOAD OR MIGRATION RELEASED.**
Verified checkout: main, `b19f295d6240498b0080f3366232a2638ef20797`, clean before this proposal.
Prior accounts remain closed. This document does not reopen their allowance.

## Recommendation

Change the immediate delivery priority to a complete, reliable pharmaceutical
R&D workflow using the product and engine already demonstrated. Pause broad
scientific-coding benchmark qualification. Do not migrate automatically to
CORE-Bench and do not rename the earlier artifact-binding/checker proposal as a
new contribution.

This is a product-first direction with a bounded publication-position review.
It does not promise a new algorithm, an agent advantage, customer value or an
ESE/JSS paper. If publication is the owner's overriding priority, choose an
explicit research-first redesign instead of implying that product acceptance
alone will produce publishable evidence.

## What the current evidence actually says

| Observation | Supported interpretation | Unsupported interpretation |
|---|---|---|
| ENV-STABLE: 13 workloads and 26 cold checks pass | Selected dependencies/runtime paths work in the retained image | Every native task qualifies |
| Task 12 stopped at 2,097.239 CPU seconds | Our preallocated cap prevented completion; full-training capacity was not calibrated | The model, algorithm or benchmark failed |
| Tasks 13 and 71 pass their native predicates | Two real unchanged development references completed and scored | A scientific agent or proposed mechanism wins |
| Task 72 executes and scores 0.081978 against 0.73 | Numerical acceptance fails; cause remains unresolved | Dependency repair explains or fixes the score |
| No locked agent comparison ran in ENV-STABLE | The scientific effect remains unanswered | A measured null agent effect |
| Earlier local product ran CSV -> RDKit -> report, with 58 checks and 12 real model responses | There is an implemented product base to extend | A validated commercial platform or a comparative scientific study |

The earlier loader/packaging defects were ours. Choosing an uncalibrated
35-minute cap for a ten-epoch reference was also our study-infrastructure
decision. These mistakes must remain separate from scientific outcomes.
At a higher level, we made heterogeneous task-environment qualification a
prerequisite for showing useful product behavior and for evaluating a mechanism
whose novelty was already uncertain. That sequencing exposed the project to
large setup costs before answering its main question.

Evidence: [environment closeout](ENV_STABLE_LR_FINAL_OWNER_REPORT_20261114.md),
[local workflow closeout](LOCAL_WORKFLOW_FINAL_OWNER_REPORT_20261113.md),
[previous design](LOCAL_AGENT_PROTOCOL_DESIGN_20261113.md), and
[engineering memory](../00_project/ENGINEERING_MEMORY.md).
The product results above are verified historical receipts, not newly rerun
localhost/service/model acceptance on 15 November.

## Three choices

| Choice | Potential value | Remaining risk | Recommendation |
|---|---|---|---|
| Continue ScienceAgentBench toward the old full study | Reuses the installed artifact and admitted source roles | 26 locked candidates remain natively unqualified; reference capacity and numeric discrepancies remain; generic checking is close prior art | Pause rather than open another repair-to-qualification goal |
| Switch directly to CORE-Bench | Published paper-level tasks and an established evaluation ecosystem | A different environment/scorer/data-rights population; local setup and version parity still need work; migration itself supplies no contribution | Do not use as an assumed shortcut |
| Complete the existing R&D workflow and make the journal decision separately | Concrete localhost deliverable, actual model/tool evidence, direct use of existing implementation | Product value and research novelty still need distinct evidence | Recommended immediate priority |

These are engineering/reviewer judgments, not measured publication probabilities.
No new execution budgets are proposed for the first two routes in this document.
They need a separately chosen scientific design if the owner prefers them.

## What changed after the literature check

This was a targeted source review, not an exhaustive novelty search.

1. [Rules to Tools](https://arxiv.org/abs/2610.00313) already studies prepared
   executable scientific checks against matched written requirements, with
   task-dependent outcomes. A callable checker alone is not our new method.
2. [Beyond fabrication](https://arxiv.org/html/2610.38691v2) studies wrong-run,
   wrong-metric and wrong-experiment attribution and introduces a deterministic
   provenance-aware checker. Generic claim-to-evidence checking is also close
   prior art. Its results are source-reported, not replicated by CuraLoop.
3. [Life After Benchmark Saturation](https://arxiv.org/html/2606.26158v1) studies
   CORE-Bench v1.1 along reliability, efficiency and model/scaffold dimensions.
   Therefore a dataset change plus a generic reliability/cost comparison is not
   sufficient differentiation either.
4. The [old CORE-Bench repository](https://github.com/siegelz/core-bench) says its
   harness is no longer actively maintained and recommends HAL. Its documented
   local setup uses privileged containers. Neither that setup nor paid cloud
   resources are authorized by this proposal.

The prior CuraLoop design already proposed binding requirements to current
artifact digests. This is retained product engineering, not a new discovery in
this proposal. The exact novelty of a more specific recovery/decision mechanism
is **NOT_ESTABLISHED**.

## Recommended single delivery goal, pending owner approval

Working name: **Reliable R&D Workflow Delivery**. Avoid another chain of
qualification-only goal names.

Proposed new ceiling: **16 CPU-hours + 4 allocated GPU-hours / 72 elapsed hours**
from a new explicit approval clock, at most four combined CPU equivalents/one
GPU. Logical split: local service/tests/reporting and dr-train model inference;
no agent delegation is implied. Local RAM 2 GiB and remote aggregate 32 GiB.
Actual model availability and hardware conflicts must be checked before use.
No model search/download, paid API, new scientific dataset, public deployment,
private/final outcome access, external team write or manuscript submission.

| Milestone | CPU ceiling | Allocated GPU ceiling | Cumulative elapsed ceiling |
|---|---:|---:|---:|
| Verify current single-workflow base, freeze acceptance and make necessary engineering fixes | 4 h | 1 h | 12 h |
| Complete real model -> explicit plan -> deterministic RDKit -> evidence/report flow | 8 h | 2 h | 48 h |
| One fixed acceptance run, browser evidence, guide, closeout and publication-position review | 4 h | 1 h | 72 h |

These are proposed safety ceilings, not measured runtime estimates or promises.
Do not reuse the closed ENV-STABLE account or restore all thirteen environments
merely to operate the existing single RDKit workflow.

### Product scope

Reuse the existing `/workflow` implementation, local Python engine and EN/TH
interface. Complete one end-to-end path:

1. User supplies a bounded public CSV and a request.
2. The real existing model produces an explicit plan/parameters or requests
   clarification; ambiguous units/unsupported scientific claims cannot silently
   become a guessed executable request.
3. The deterministic engine calculates actual RDKit descriptors and filters.
4. The workbench displays original/accepted/rejected rows, parameters, units,
   source identity, execution status and a downloadable report/manifest.
5. Changes to input or parameters invalidate prior completion evidence. Cancel,
   restart and collect behavior preserve job ownership and avoid silent repeats.

Keep current file/row limits and whichever existing limits are stricter. No
arbitrary code upload. Do not expand to autonomous literature search, multiple
external connectors or new predictors in the same delivery. Those would add new
rights/network/workflow questions before the core path is finished.

Data: existing public local-workflow examples and explicit software edge-case
fixtures, without assay-outcome prediction. Fixtures are labelled as such.
This is a product acceptance set, not a new molecular/scientific benchmark.
The historical model record fixes Typhoon 2.1 Gemma3 12B Q4_K_M, digest
`ab914ef406c9a78e2a8893eaa3b0ef78049f6c4e2703626433028e838d3a168b`;
that is a historical candidate, not a fresh inventory or an active session.
Verify it before use; do not choose another model automatically.

### Fixed acceptance and controls

Propose 24 acceptance cases: 12 distinct request scenarios, each in EN/TH.
Six scenarios are fully specified executable requests; six exercise invalid
inputs, ambiguity, unsupported requests, stale evidence or interruption/recovery.
Translations and variants are not independent scientific samples.

Freeze expected behavior/parameters using the existing engine contract before
the final model run. Include a deterministic engine/oracle control using explicit
parameters. It verifies tool correctness, not an equal-language agent baseline.
Record the LLM-produced plan separately from engine execution and fallback.

Proposed engineering acceptance thresholds for owner review:

- All deterministic numerical/row-accounting and lifecycle checks pass.
- At least 22/24 final cases have the correct parameter plan, completion, refusal
  or clarification behavior, including at least 10/12 executable language cases
  completing through the actual model/tool path. Refusing everything cannot pass.
- Zero false completion, silent substitution, hidden-outcome exposure or
  unrecorded fallback in the fixed acceptance run.
- Actual served EN/TH desktop/mobile flow, exports and recovery checks pass.
- Every model attempt/failure and all resources are retained. At most 48 model
  attempts total including development/clarification/failures; the final fixed
  acceptance set is attempted once, without outcome-driven prompt/model search.

These are proposed product thresholds, not a clinical or scientific meaningful-
effect threshold. API/test doubles may support unit tests but cannot count as
real model acceptance. Permit at most two recorded engineering correction cycles
before the final acceptance freeze, within the same goal/account. A failed final
acceptance ends with an honest failure/partial-delivery report, not a new retry goal.

### Concrete delivery

Working localhost workflow; actual model/tool traces and failures; engine/oracle
checks; EN/TH browser evidence; English guide/PDF if affected; reproducible public
examples and private/full logs; resource and preservation/return receipts; project
error memory; and scoped main commit/push if included in the owner release.
Show which capabilities pass, fail or were not run. Do not imply customer pilot,
independent expert validation or business revenue from developer acceptance.

## Research and publication decision

ESE remains a possible target, JSS the owner-selected backup. Neither becomes
submission-ready from this product goal. [ESE's official scope](https://link.springer.com/journal/10664/aims-and-scope)
accepts original and replicated empirical studies, but asks for strong empirical
software-engineering evidence. The official JSS scope page returned HTTP 403 in
this check, so no new detailed JSS policy claim is made.

A defensible subsequent question may be **when agent delegation adds value over
explicit deterministic workflows**, including ambiguity, abstention, recovery,
total preparation/execution cost and failure attribution. That is a candidate
empirical study, not an established novel algorithm. Generic provenance,
hash-checking, routing or adding a tool cannot be its sole novelty claim.

The delivery includes one bounded comparison with closest work, grounded in
the actual product traces, ending in one of:

- A specific, testable empirical replication/extension proposal, with a named
  published task population, lawful access, valid outcome oracle, equally
  informed controls, sample/dependence justification and new budget request; or
- **NO_GO_FOR_NEW_PAPER_CLAIM**, with the working product and complete evidence
  retained. No automatic benchmark search, full experiment or manuscript follows.

The proposed product acceptance cases must not be relabelled sufficient evidence
for ESE/JSS. A positive agent advantage is not required for an honest future
study; a clear question, valid comparisons and adequate evidence are required.
The owner reviews this choice before any subsequent scientific experiment.

## Owner decision requested

Choose the priority: product delivery first (recommended), or publication-first
research redesign. Approval of the numerical product envelope is separate from
the choice of research priority. No new goal has been activated by this file.
