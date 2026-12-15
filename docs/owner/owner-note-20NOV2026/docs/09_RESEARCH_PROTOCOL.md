# Conductor v4: learning to acquire supported scientific evidence under a budget

**Status: PROPOSED / NOT_RUN / NOT_AUTHORIZED.** This is a new planning protocol. It neither executes nor authorizes acquisition, inference, learning, SSH, remote changes, paid services, manuscript writing, or publication. The authoritative numerical proposal is `config/research_design.json`; the work and accounting plan is `docs/10_EVALUATION_AND_RESOURCES.md` (package-root paths). None of the v3 resource limits or proposed approvals is inherited.

## 1. One main research question

**Does a small controller that adapts to intermediate tool responses complete more independently verified compound–target evidence dossiers within the same interaction budget than strong deterministic, greedy, contextual-bandit and imitation controllers?**

The product is a broad GUI scientific workspace with a tool registry, ToolUniverse-compatible catalog access, and MCP integration. The research uses a deliberately bounded subset of that capability. Extensible engineering does not make every connected tool part of an experiment. The GUI exposes requests, plans, evidence, unfinished obligations, receipts, costs and user intervention; screenshot/mouse-control learning is outside the study.

The main contribution, if demonstrated, would be an empirical result about **feedback-dependent scientific evidence acquisition and supported completion under a budget**. It is not the first use of RL, MCP, semantic tool descriptions, provenance, scientific agents, or budget-aware orchestration. ToolOrchestra already studies learned orchestration and transfer [R1]; contextual-bandit tool selection is a serious alternative [R2]; budget-conditioned search policies also have prior art [R3]. These precedents motivate the comparators and restrict the novelty claim.

The study does not train a molecule generator, optimize docking scores, claim a discovered drug, or estimate clinical effectiveness. Scientific correctness means fidelity to a pinned public source and the declared interpretation contract. The source can itself contain errors; faithful use of it is not experimental confirmation of a biological effect.

### Primary and secondary questions

- **RQ1, primary:** At 12 charged interactions, what is the difference in supported dossier completion between the learned controller and the strongest non-RL controller selected on development data?
- **RQ2, mechanism:** Does intermediate evidence change useful decisions, and does removing that feedback reduce performance under the same budget? Which effects remain after comparison with a strong greedy controller and a contextual-bandit workflow selector?
- **RQ3, boundaries and cost:** How do completion, incorrect release, incomplete coverage and cost vary at budgets 8, 12 and 16? What is the measured training/deployment cost and any amortization break-even? The LLM baseline is planned at budget 12 only.

The tool-plug contract and future patent branch are engineering interfaces, not a second confirmatory study hidden inside RQ3.

## 2. Task and source frame

An episode requests four equally weighted dossiers for a user-specified shortlist of compound–target pairs. The initial study uses public ChEMBL records for human single-protein targets and IC50 measurements, with RDKit used for fixed structure/identity checks where relevant. Tool versions, source release and permitted endpoints remain unverified until the future readiness step.

Each complete dossier must include both:

1. **An evidence inventory:** source identifiers, eligible exact measurements and bounds, relation/unit interpretation, assay grouping, exclusions and retrieval completeness.
2. **A within-assay exact-value descriptive summary:** a deterministic count and declared descriptive statistic for eligible exact measurements within a specified assay group, with no cross-assay biological-potency inference.

The grouping, duplicate policy, censoring policy, tolerance and permissible insufficient-evidence statements are written in the independent source-based specification before policy training. Do not pool different compounds, endpoints or assay groups to manufacture a convenient scalar outcome.

The primary frame requires each requested dossier to be answerable from the complete authorized source extract. This is determined from source facts before policy outcomes, not by retaining tasks the learner succeeds on. A correct scoped partial statement may be displayed but is not counted as a complete dossier. Naturally insufficient requests appear in product acceptance/diagnostic reporting under their own expected response, rather than being mixed into the primary completion denominator.

This frame is a case study of source-grounded evidence assembly. It does not estimate prevalence across ChEMBL, patents, clinical science or arbitrary scientific tools.

## 3. Why sequential control may help, and why it may not

The environment must contain consequential dependencies. A resolved identifier can unlock an activity query; an activity page can reveal assay identifiers; metadata can establish eligibility or expose a missing qualifier; a continuation receipt can reveal that more evidence is needed. Metadata shared across dossiers can make one acquisition useful to several unfinished dossiers. These are candidate mechanisms, not already observed facts about the eventual sample.

The controller must sometimes choose between competing feasible acquisitions under a common remaining budget. It should be possible for intermediate evidence to change which continuation is useful. Merely executing a long fixed chain does not establish an RL problem.

Before training, inspect the development dependency graphs and a bounded set of exact traces. If all eligible tasks reduce to a fixed mandatory DAG whose ordering cannot change supported completion under the budget, or a simple contract scheduler resolves the apparent choice, report that finding. Do not inject artificial scientific uncertainty, remove useful metadata, or weaken the heuristic to create an RL advantage. The owner then decides whether a learning study remains justified. This is part of one finite readiness phase, not an open-ended search for a benchmark RL can win.

Bounded enumeration on development examples may expose a trivial action space. It is an instrument for understanding the problem, not a deployable oracle: an enumerator that reads unseen future responses has privileged information. At its computation cap, report BEST_FOUND rather than EXACT_OPTIMUM unless exhaustive completion was established.

## 4. Environment, observations and actions

The underlying source environment is fixed during an episode, but unqueried contents are hidden from the controller. The natural formulation is a finite-horizon partially observed decision process. A compact feature vector must not be asserted to be Markov merely because it is called a state.

### Environment state and permitted observation

The environment holds the source snapshot, requested dossier identities, acquired responses, pending obligations, completed action history, and remaining interaction budget. The policy observes only the task, returned receipts, its own action history, permitted registry contracts and budget. The complete source extract and oracle result are evaluator state, not policy input.

Proposed controller inputs use at most 96 numeric/categorical features and four ordered dossier slots. Candidate-action features include capability role, required input type, declared output type, whether prerequisites are observed, already-seen continuation/metadata indicators, documented cost class, candidate association, and observed opportunities to share acquired metadata. State features include missing-obligation masks, observed page/row counts, received completeness signals, observed ambiguity/conflict flags, completed dossier count and remaining budget.

Raw target/compound/document IDs, final labels, held-out source values, oracle correctness and future responses are forbidden features. IDs may support equality/join relations and actual tool arguments; they must not become memorization embeddings. Feature normalization is fitted on training data only. Any flag available to the policy must be reproducible from information already delivered in that episode.

### Bounded action templates

| Action family | Permitted purpose | Required boundary |
|---|---|---|
| Resolve identifier | Obtain a permitted canonical mapping or target/compound metadata | Preserve ambiguity; do not choose a favorable hidden entity |
| Fetch activity page | Obtain the first or next declared activity page for a dossier | Use observed continuation state; preserve response and request provenance |
| Fetch assay metadata | Obtain metadata for an assay observed in acquired evidence | No oracle-provided list of unseen relevant assays |
| Fetch declared source metadata | Resolve a provenance obligation from an observed source reference | No unrestricted web research or new source family in the main study |
| Stop | Release eligible dossiers and state unresolved scope | No unsupported answer filling |

The initial compiled registry exposes at most 32 grounded candidate actions per decision. Argument construction is deterministic from allowed task inputs and observed identifiers. Invalid/unsafe calls are blocked by the executor and recorded. Fixed normalization, identity validation, scientific grouping, completeness checks and claim release are not optional RL actions that can be skipped for reward.

The action interface can be served through FastMCP and replayed through the same typed adapter contract. MCP describes transport/tool interaction; it is not a scientific validity certificate. A broad catalog may exist in the GUI while only the frozen capability subset is enabled in a research episode.

## 5. Interaction budget and full resource accounting

The primary task constraint is **12 charged interactions**, with budgets 8 and 16 as secondary conditions. Every scientific tool invocation consumes one interaction, including cache-replayed calls, failed calls, redundant calls and executor-blocked attempted tool actions. The frozen atomic tool contract permits at most one underlying provider request per scientific invocation; an adapter that fans out to several provider requests charges each request, not one inexpensive wrapper label. An LLM planning/routing call or an external tool-discovery/candidate-finding request also consumes one interaction. No free repair, retry, hidden judge, final synthesis call or off-budget search is allowed.

The main small-controller arms use the precompiled registry: external candidate-finding calls=0 and LLM calls=0. Deterministic local action enumeration, masking, policy inference, cache reads, normalization, gates and rendering still have their counts and actual CPU/wall costs logged. They consume no external/model interaction credit; this convention is explicit and does not mean their computational cost is zero. Report both the interaction ledger and the full resource ledger.

The training-free LLM baseline uses one planning call to select each next typed action and one charged interaction to execute that tool action. At budget 12 it can make at most six such planning calls; a stop decision consumes a planning interaction but no tool interaction. All final scientific cards use the common deterministic renderer, so no extra answer-generation call is hidden. Invalid model output or a model timeout terminates that episode without a repair call; retain its disposition and incomplete dossiers. Also enforce a hard six-model-call counter at budget 12. A proposed extra discovery/search step must be charged before execution and cannot preserve a six-call bound by being omitted from the ledger.

Equal interaction count is not equal money or latency. Report source calls, model calls, local candidate builds, tokens, CPU, allocated GPU time and observed wall time separately. Main comparisons with non-RL controllers isolate learning more directly than a comparison that mixes cheap local decisions with costly LLM planning.

## 6. Independent scientific oracle and frozen release gate

The **production gate** checks whether a proposed card is releasable from the evidence actually acquired. The **evaluation oracle** separately determines what a correct complete dossier contains using the complete pinned source extract and an independently implemented scientific specification. The evaluator must not call the production normalizer, card builder or release gate to decide correctness.

Validate the oracle using hand-computed boundary cases, independent implementations where available, deliberate negative controls and a logged discrepancy process. Include exact/bounded values, unit scaling, empty and all-invalid evidence, identity mismatch, assay grouping, repeated immutable records, ambiguous duplicate flags, and incomplete retrieval. Developer adjudication is labeled developer QA; it is not independent expert validation. If a second domain reviewer is unavailable, record that limitation.

Training reward may use the oracle on training instances. This is ordinary supervision, not permission to expose labels in the observation. Development labels may calibrate the fixed choices described below. Final labels are accessible only to the scoring process after the policy/configuration freeze. Raw source curation needed to establish eligibility is distinguished from viewing final policy outcomes.

No learned critic, surrogate, model self-confidence, generic judge score or gate-acceptance rate is the primary correctness label. A learned surrogate may estimate action value but cannot certify its own success. Scientific evidence validity is not proved by a patent relevance score, docking predictor or ADMET predictor.

## 7. Learning method and reward

The proposed learner is a small action-scoring Double-DQN controller with replay, not an LLM fine-tune. The proposed network has two 64-unit hidden layers and fewer than 50,000 parameters. Inputs are shared state/action features, so policy behavior need not depend on a hard-coded tool-name embedding. That design does not establish transfer to a genuinely new scientific capability.

Use finite-horizon undiscounted return (gamma=1), a 100,000-transition replay-buffer cap and a 64-transition minibatch. Two learning-rate candidates, 0.001 and 0.0003, are evaluated on development data; other settings are frozen in the implementation manifest before training. Three proposed training seeds are 17, 29 and 43. There are six training runs in total, each capped at 20,000 episodes and 50,000 optimizer updates. Training budgets are sampled uniformly from 8 and 12. Five development checkpoints monitor each run, but the final scheduled checkpoint is used for setting selection; do not choose a favorable earlier checkpoint. No recurrent/hierarchical RL, new model family, reward search or additional hyperparameter sweep is authorized by this proposal.

Let C be the number of newly released dossiers the independent training oracle judges complete and correct, and W the number of newly released incorrect/unsupported dossiers. For four requested dossiers, the proposed return is `(C − 2W)/4`. Dense increments, if used, must telescope exactly to that terminal return. The penalty weight 2 is a proposed engineering preference, not a literature-derived scientific constant. Report completion and wrong releases separately at evaluation so the reward scalar cannot conceal either. Empty abstention earns zero; correct but incomplete partial evidence earns no complete-dossier credit.

The main learner interacts with a finite replay environment whose observations are actual pinned tool responses. It is **online learning in a cached environment**, not automatically offline RL from logged data. The environment must implement every supported action/transition within the declared frame. An unavailable unqueried response cannot be invented by a learned simulator. If only logged transitions are available, the current protocol is not executable; report the support gap rather than silently switching to off-policy evaluation.

The same source-frame access and fixed resource ceilings are available to the learned baselines. Bandit/imitation fits use the scripted macro-strategy training pool and its training-only labels; I0 does not use RL-generated demonstrations while being called a non-RL baseline. Baselines may reuse those transitions but may not see final data. Their actual smaller fitting/interaction cost remains visible. Savings from replay reuse are accounting savings, not additional independent source examples.

## 8. Comparator set

| Code | Policy | What it controls |
|---|---|---|
| D0 | Deterministic dependency/contract scheduler | Strong training-free workflow completion with explicit prerequisites |
| D1 | Cost-aware greedy scheduler | Observed remaining obligations, shared metadata benefit and reported retrieval cost; no future source contents |
| B0 | Contextual bandit selecting a complete workflow strategy | Four predefined scheduler motifs; initial task/registry features, same terminal correctness objective |
| I0 | Supervised action ranker | Imitation of successful scripted/macro-strategy training traces; same feature interface |
| R0 | Proposed sequential RL controller | Feedback-dependent decisions and delayed value |
| Rblind | Frozen RL with evidence feedback withheld | Initial context, budget and own planned action history; dynamic source-content/quality observations are withheld |
| L0 | Training-free frozen LLM typed-tool planner | Same primary interaction allowance and fixed release gate; no learning or model substitution |

D0/D1 are specified by rules before test outcomes and receive the same useful observed metadata as R0. B0 chooses among dependency-first, round-robin, shared-metadata-first and observed-lowest-remaining-cost motifs; every motif is a complete valid executor strategy, not an artificially weak one-action baseline. I0 is trained only on the fixed training trace pool. Initial candidate ordering is counterbalanced identically for all policies.

For Rblind, symbolic action templates are grounded by the executor without revealing response contents to the policy. A requested next-page/metadata action that is not enabled is blocked and charged. This measures the value of observed feedback, including prerequisite information; it is not a pure intervention on semantic reasoning alone. Guards still protect releases. Do not quietly provide the blind policy with a response-derived legality mask while describing it as fully feedback-blind.

A complete-retrieval deterministic reference is reported separately, with its additional acquisition cost and a 64-interaction per-episode reference cap. It is not an equal-budget competitor. If it cannot complete within that cap, label REFERENCE_INCOMPLETE. An always-stop and uniform-random policy are development sanity controls, not the main scientific baselines.

The primary comparator b* is selected on development data from D0, D1, B0 and I0 using mean supported completion at budget 12; ties prefer fewer wrong releases, then lower measured interaction use, then fixed order D1,D0,B0,I0. Freeze b* before final outputs. The final table still shows every baseline; a primary gain over b* does not license hiding a better final baseline.

## 9. Cohort, grouping and concealment

The proposed target is **96 dependency groups: 48 training, 16 development and 32 final test**. Each group contributes one designated target and four compound–target dossier candidates, giving 384 requested dossiers in the nominal source frame. Two fixed candidate orderings per group assess order sensitivity; they are not independent scientific tasks. The existence of 96 sufficiently independent eligible groups is UNVERIFIED.

Build a dependency graph before assignment using target identity/aliases, compound identity, assay identity and source-document joins. Keep connected components together. Select the required groups from a preordered metadata-based reserve of at most 160 candidate target IDs and within the acquisition caps. Record any additional dependency identified during curation. If groups merge across proposed splits, reconcile before freeze; do not split a component to preserve sample size.

If the bounded frame cannot supply the required eligible/disjoint groups, return the observed count and a concrete owner decision. Do not automatically change the source, endpoint, target population, model, group definition or test size. A smaller descriptive study would be a different approved scope.

No private CF1 rows, final16, hidden prior outcomes, frozen ledgers or results from either project enter this corpus. The old CuraLoop negative AL/RL results remain unchanged and are explicitly acknowledged as prior negative evidence. The new action/reward/task formulation is a new hypothesis, not a retroactive explanation of success.

## 10. Frozen evaluation and statistical interpretation

For group g, policy p, ordering o and seed s, define `Q(g,p,o,s)=correct_complete_dossiers/4`; every requested dossier remains in the denominator. Incorrect release, premature stop, timeout, invalid output, budget exhaustion and an unresolved dossier contribute zero completion. Track wrong release, correct partial evidence, abstention and execution failure separately. A warning does not make an unsupported claim correct.

At budget 12, the primary contrast is the equal-group mean `Delta = Q(R0) − Q(b*)`, averaging orderings and applicable seeds within group first. Positive values favor RL. Give a paired group-bootstrap 95% interval with 10,000 resamples of the 32 final dependency groups, preserving all orders, budgets and policy outcomes inside each group. State the small-group limitation and that inference is conditional on the observed training/development process. Report the three training-seed outcomes separately; seeds and dossier rows are not extra independent targets.

If policies tie, report the tie and cost; do not force a positive learning story. Final superiority claims over multiple comparators require the preregistered Holm procedure across those specified contrasts. Otherwise secondary comparisons are estimates with descriptive intervals, not simultaneous superiority claims. A proposed 0.05 absolute completion gain is an owner-review practical threshold, not a power guarantee or a literature constant.

Budgets 8 and 16 are secondary conditions for the six non-LLM policies. Budget 16 is outside the training-budget set and tests a narrow budget extension, not arbitrary-budget or new-tool generalization. **L0 at budgets 8 and 16 is NOT_PLANNED.** A prefix of a budget-16 trajectory is not a policy run conditioned on budget 8.

Report quality–interaction curves, actual compute and incomplete coverage. Cached replay wall time measures implementation overhead, not real API latency. Do not claim deployment speedups by substituting cache timing for network/tool time. The separate live product acceptance set can assess operation of the stack, but cannot turn this source-evidence result into a clinical or biological-discovery claim.

## 11. Plug-in/MCP and future patent-to-pilot branch

Adapter renaming, schema ordering and contract-equivalent provider substitutions can test engineering conformance. They do not demonstrate adaptation to a new scientific capability. A future unseen-tool or domain study needs its own explicit held-out capability and labels; it is not silently part of this protocol.

Patent-to-Pilot is a future **read-only external evidence branch**. An approved versioned patent-evidence export may later supply family/document IDs, dates/jurisdictions as recorded, claim/evidence spans, provenance, relevance scores with their version, and stated uncertainty. It must preserve distinctions among:

| Dimension | Permitted interpretation |
|---|---|
| Patent relevance | A document or passage may concern the specified scientific query |
| Scientific support | The cited evidence may or may not support a chemical/biological statement under the scientific contract |
| Legal status or freedom to operate | A separate specialist question; neither semantic relevance nor a matching claim span establishes it |

Patent relevance is not the main RL reward, a bioactivity ground truth, or a proof of legal clearance. The main controller never trains on Patent-to-Pilot hidden labels or active experiment outputs. Initial bridge work is schema/provenance compatibility and owner-approved public/versioned evidence only. It does not restart a paper or convert the current scientific study into a patent-retrieval benchmark.

The verified parent audit reports Patent-to-Pilot main commit `cca33abba5572c773ee0754c3bef9e9493e63198` at 2026-11-20T12:13:43Z, whose pinned handoff reported active detached AM-7 stage2a/sensitivity work on `dr-train` and sealed TEST. Live process status was not verified. Preserve those jobs and boundaries: do not interrupt, resume, merge or reinterpret them. “Old accounts closed” applies to CuraLoop, not to Patent-to-Pilot. Re-read the latest authorized handoffs before any future bridge work; this snapshot is not permission to act on either repository.

## 12. Conclusion rules

Evidence of RL value requires an independently scored completion benefit or a justified quality–cost improvement over the strong non-RL alternatives, with errors and training cost visible. If greedy scheduling, the bandit or deterministic processing suffices, recommend that policy. If RL improves a learned surrogate but not supported completion, the main result is negative. If confidence intervals are wide, report inconclusive evidence. If the environment has no consequential sequential choices, do not claim successful scientific-workflow learning.

The GUI, receipts and plug-in architecture can remain useful under any of these outcomes. New negative evidence is retained rather than used to reopen hidden sets or trigger an automatic benchmark/model switch.

## Primary-source basis and read depth

- **[R1] Su et al. (2025), ToolOrchestra: Elevating Intelligence via Efficient Model and Tool Orchestration.** https://arxiv.org/abs/2511.21689 . Consensus search and required abstract fetch completed in this v4 review; root reviewed its primary source previously. Used only to establish that learned efficient orchestration/transfer is prior art, not to transfer its gains or training cost to Conductor.
- **[R2] Müller (2025), Semantic Context for Tool Orchestration.** https://arxiv.org/abs/2507.10820v1 . Consensus abstract fetched; alphaXiv returned raw primary pages 1–4 and selected appendices. The formulation/feature construction was inspected. It explicitly motivates a contextual-bandit comparator and semantic action features; its conditional theoretical bounds are not a universal guarantee for this workflow.
- **[R3] Sun et al. (2026), One Policy, Any Budget: Internalizing Budget-Aware Search via Reinforcement Learning.** https://arxiv.org/abs/2609.00813 . Consensus abstract fetched; alphaXiv raw pages include formulation, budgets, baseline tables, limitations and training appendix. Its search-call budget and exact-match QA evaluation differ from the dossier task. Its reported training setup uses eight H800 80GB GPUs; no such infrastructure or feasibility is assumed here.

These focused reads support baseline and scope decisions. They do not establish exhaustive novelty, validate the proposed sample size, or prove hardware feasibility. Numerical limits below are the new project's proposed planning choices.
