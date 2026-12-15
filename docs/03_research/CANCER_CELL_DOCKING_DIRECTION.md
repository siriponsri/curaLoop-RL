# Cancer-cell research direction for CuraLoop-RL

Owner-selected focus, 27 November 2026. Status: research design. Docking pilot, controller comparison, computer-use evaluation and local-model evaluation: NOT_RUN. This design sets no compute allowance.

## The pharmacist's question

For a defined cancer-cell context, which small-molecule candidates warrant experimental follow-up against a specified human protein target, and what evidence supports that choice? The researcher supplies the biological question and reviews the shortlist. The proposed assistant reads a versioned knowledge packet, runs permitted tools and records why it accepts a result, spends another docking attempt or refers an ambiguous case for human review.

The first proposed task measures the quality of a predicted ligand pose for a known binding site. A pose is the predicted orientation and conformation of a molecule in that site. This task gives the controller an independently checkable outcome before using it to prioritize compounds. Target identification and new protein design would require their own tasks and evaluation.

## Evidence needed for each case

| Question | Evidence to record | Interpretation |
|---|---|---|
| Why study this model? | Cancer type, cell-line identity, relevant molecular context and a cited rationale linking the target to the model | Defines where the hypothesis applies |
| Is the pose credible? | Exact compound identity, protein structure and construct, source of pocket coordinates, preparation choices, engine version, settings, seed, output structure and geometry checks | Supports a structural hypothesis |
| Does the compound affect the target? | When available, target-specific binding or biochemical assay, units, relation and assay conditions | Supports the endpoint actually measured |
| What happened in cells? | When available, cell line, compound, endpoint, concentration or dose-response summary, exposure duration, controls and source | A viability or growth response alone leaves the mechanism unresolved |

Mark missing evidence explicitly. Carry each measurement with its assay context. A docking score cannot supply a missing cellular IC50. Keep cellular assay results and reference poses hidden from the controller when they serve as evaluation answers.

## First comparison

Test whether feedback-guided decisions improve the fraction of assigned cases delivering a physically plausible, reference-consistent top-ranked pose with a replayable record. Compare the same cases in three arms.

1. One-shot planning uses the same model and knowledge packet to fix an executable plan before intermediate results arrive.
2. An expert-authored adaptive script uses the same observations and permitted actions to decide when to inspect, retry or stop. This is the primary comparator.
3. CuraLoop uses the model to make those decisions after observing tool output. Each decision cites the actual output and consumes the applicable budget.

Use the same AutoDock Vina version, initial inputs, permitted pocket information, tool access, docking-call and compute ceilings. Record elapsed time, CPU, model use, failed attempts, abstentions and human interventions. Freeze the submission rule before evaluation. Count every assigned case in the success denominator. For reference-bearing regular-size ligands, a proposed success rule combines a symmetry-aware heavy-atom RMSD of at most 2 angstroms to the withheld pose, prespecified physical checks and verifiable run artifacts. Assess paired differences by independent target groups. Keep related targets and ligand scaffolds out of opposing splits where they could reveal the answer.

The development pilot should establish how often real cases present a decision that could change the outcome. Track both recoveries and cases where feedback damages an initially acceptable result. A later screening study would need an independent activity endpoint and an adaptive screening baseline such as MolPAL.

## Two loops and a local implementation path

During a case the policy is fixed. It can use remaining resources to inspect an output, apply an allowed correction, or stop. In development, adapt Karpathy's autoresearch approach: propose one policy change, name its expected effect, evaluate within a fixed budget, and retain the outcome and cost of every attempt. Define a finite trial count before starting. Freeze the selected policy, evaluator, exclusions and action interface before final testing. The controller never sees the withheld reference coordinates or final scores during development.

Reuse the existing local RDKit workflow, saved jobs and reports where appropriate. Invoke Vina through a reproducible interface. For computer use, a proposed task is opening the correct receptor and pose in a 3D viewer and exporting a labelled view for pharmacist review. Verify the selected structure and pose against the run artifacts. Evaluate manual corrections and review time on this task. For local AI, substitute the model behind the same action interface and measure decision quality, latency and memory on the named machine.

## Owner decision before execution

Select one cancer context, one target with structural evidence and a documented cell model. Review data rights, exposure and available independent references. Agree on the pilot cases, primary outcome, stop rules, machine, storage, maximum docking and model calls, CPU/GPU ceilings and elapsed deadline before starting. Record the decision in a fresh release. The ChEMBL P1 B ledger belongs to its earlier dossier study.

## Proposed phase goals for owner review

Phase 1 public metadata review is complete under its own local account. The owner prioritized lung or colorectal cancer in Thailand. See the [lung cancer case selection and proposed pilot budget](CANCER_CELL_DOCKING_PHASE1_REPORT_20261127.md). Phases 2 through 5 await owner decisions.

| Phase | Deliverable | Decision at closeout |
|---|---|---|
| 1. Case and protocol selection | Compare up to three cancer contexts using public source metadata. Recommend one cancer type, cell model and human protein target. List structure accessions, construct or variant, ligand identities, assay provenance, source terms, pocket information available to all arms, and overlaps. Write a blinded evaluation protocol and a pilot budget. | Advance only if at least four candidate development complexes have usable reference metadata, there is a documented cell-model rationale, and the assessor can withhold reference coordinates. The owner selects the case and reviews the pilot cost. Otherwise report the missing evidence. |
| 2. Development pilot | On four approved development cases run a reproducible Vina workflow, verify the independent evaluator, measure real runtime and identify naturally occurring decisions. Apply the autoresearch approach to at most two prespecified policy revisions on development cases. Keep each attempted revision, failures and actual costs. | Freeze a policy for comparison only if artifacts replay and at least one observed case offers a genuine choice of next action. Report how often that choice occurred. A four-case pilot supports feasibility only. |
| 3. Blinded controller comparison | Run one-shot planning, an expert-authored adaptive script and CuraLoop on the same previously unseen cases with matched Vina and compute ceilings. Score top-ranked pose accuracy, physical validity and replayability under the primary rule above. Report paired successes, regressions, abstentions and uncertainty. | Set the sample size and attainable precision from the available independent groups before running. Bound any single-target result to that target. Deliver the observed comparison, including a tie or loss. |
| 4. Computer use with AutoDockTools (ADT) | Compare manual and agent-operated ADT on the same review tasks, versions, structures and poses. Verify exported files, named selections and saved views. Record human active time, corrections and task completion. | Check license and machine compatibility, and identify a consenting operator before allocating a GUI study. Report computer-use performance separately from the Vina comparison. |
| 5. Local AI and cellular relevance | Replace the controller model behind the frozen interface. Measure task quality, latency and peak RAM on an approved local machine. If the owner wants a hit-prioritization claim, design a separate blinded study against independently measured assay activity with a screening baseline. | Decide separately whether local deployment meets the owner's requirements and whether independent cellular evidence supports a screening study. |

**Proposed phase 1 ceiling.** Two calendar days, four local CPU core-hours, at most two simultaneous CPU equivalents, 250 MiB of new local files and zero paid spend. Public literature and source metadata lookup only. GPU allocation, docking runs, research-model inference, software installation, bulk dataset acquisition and remote compute each have a zero allowance. The four-case threshold and resource figures are planning assumptions. Phase 1 ends with an owner decision even if time or capacity remains.

**Later costs.** Phase 1 will propose phase 2 caps for elapsed time, CPU, storage, source transfer and docking/model calls on the named machine. Measure per-case costs in phase 2 before pricing phase 3. Human operator time and local-model hardware requirements belong in their respective phase budgets.

## Evidence and design sources

- [Earlier matched CuraLoop agent comparison](../08_agent_rd/FINAL_OWNER_REPORT_20261111.md)
- [Existing local product capabilities](../08_agent_rd/SOLO_PRODUCT_V1_FINAL_OWNER_REPORT_20261115.md)
- [AutoDock Vina](https://pmc.ncbi.nlm.nih.gov/articles/PMC10683950/) and [PoseBusters](https://pubmed.ncbi.nlm.nih.gov/38425520/) for docking and independent pose assessment.
- [DDA](https://pmc.ncbi.nlm.nih.gov/articles/PMC13574642/) for prior agentic structure-based workflows and the limits of delivery comparisons.
- [MolPAL](https://github.com/coleygroup/molpal) for adaptive virtual screening.
- [Karpathy autoresearch](https://github.com/karpathy/autoresearch) for bounded per-trial changes and comparable development runs.
