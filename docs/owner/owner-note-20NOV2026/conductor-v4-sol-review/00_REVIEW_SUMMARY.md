# Conductor v4 review and recommendation

20 November 2026, Bangkok. **Design recommendation ready for owner decision. New study readiness is blocked pending evidence and a fresh release.**

**Keep Conductor as a broad, bilingual scientific workspace.** Reuse CuraLoop's existing no-code workspace, RDKit calculations, review/recovery and saved evidence. Add one typed compound–target evidence workflow as the first drug-discovery use case. Show the source record, units and assay context, what is missing, and what the next action would cost. Keep a deterministic path available. [Product and study plan](03_RECONCILED_PLAN.md).

**Evaluate one scientific question.** Does adapting the choice of the next data request to evidence already seen yield more correct, complete dossiers from one ChEMBL release at the same 12-interaction budget? The study uses four compound–target dossiers per group and a scorer implemented separately from the product. Compare a small Double-DQN controller against strong schedulers and learned alternatives, with a frozen LLM planner as a secondary comparator at budget 12. Correctness means faithful use of declared source records, including bounds, validity flags, duplicate accounting and within-assay summaries. Clinical efficacy and cross-assay potency claims are outside this endpoint. [Scientific clauses](../docs/21_SCIENTIFIC_CONTRACT.md) · [Analysis plan](03_RECONCILED_PLAN.md).

**Keep Patent-to-Pilot independent.** Start a future bridge with one approved immutable file when a use purpose and recipient are agreed. Preserve version, original source identity, what was removed for rights reasons and whether the original evidence can be rechecked. A curated authenticated endpoint for existing results is a later increment. The pilot brief is a future planning artifact. [Bridge review](02_EVIDENCE_AND_CONFLICTS.md).

| Verified or documented | What it means for this decision |
|---|---|
| The flattened v4 package matches all 83 listed content hashes. CuraLoop and PTP local commits match the two v4 review pins. A newer local CuraLoop handoff and existing uncommitted files were preserved. | The design was reviewed against the correct files and local checkpoint. [Reading ledger](01_READING_LEDGER.md) |
| CuraLoop Solo v1 was delivered and old accounts are closed. The historical guarded and tool-only AgentRD arms tied at 67/96. The proposed external comparisons and v4 study remain unrun. | Preserve the working product and the prior result. A new budgeted study should demonstrate a real feedback-dependent choice before investment in training. [Evidence and conflicts](02_EVIDENCE_AND_CONFLICTS.md) |
| PTP's pinned/local checkpoint records detached AM-7 stage2a and chained sensitivity. Protected BridgeRet TEST remains closed. No live job status was observed. | Read-only approved file exchange can be proposed without resuming or controlling either research programme. |
| Arithmetic reconciles to 1,440 model calls, 1.6M accounted operations, 240 CPU core-hours, 48 allocated GPU hours and 42 days across the proposed full study. Installed Windows RAM is about 15.67 GiB. | Source release/cohort, exact retained LLM/runtime and capacity are unverified. Phase limits and the independent scientific oracle matter as much as the overall totals. [Readiness](04_READINESS_AND_DECISIONS.md) |

**Recommended decision.** Adopt the design direction and choose whether to release the bounded P0 inventory and access check. Hold training and confirmatory work until the admissible source groups, useful intermediate feedback, independent scoring and measured capacity all pass one finite readiness phase. If those checks fail, report the reason and use the working deterministic product path where appropriate. Keep ESE preferred and JSS fallback with readiness pending actual evidence and owner results review. [Consolidated decisions](04_READINESS_AND_DECISIONS.md).

[Session handoff](05_SESSION_HANDOFF.md) records exact scope and next action.
