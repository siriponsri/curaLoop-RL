# P0 closeout and owner decision

21 November 2026, Bangkok. **P0 complete. P1 and P2 remain on hold pending current runtime inventory and a new owner decision.** [Original readiness plan](../conductor-v4-sol-review/04_READINESS_AND_DECISIONS.md) · [Evidence and next-phase conditions](01_EVIDENCE_AND_CONDITIONAL_PLAN.md).

## What P0 answered

| Question | Finding | Decision impact |
|---|---|---|
| Which source should the study use? | **ChEMBL 37 is the documented candidate.** The provider publishes ChEMBL under CC BY-SA 3.0 with attribution and share-alike obligations for adaptations that are distributed. The proposed use is local, internal evaluation of source-faithful dossiers. The served release and eligible records have yet to be verified through the API. | Use a single verified live release in a later authorized P1. If its version differs from the approved release, stop and return the mismatch. |
| Which model is the existing candidate? | **Typhoon 2.1 Gemma3 12B Q4_K_M.** The historical Ollama manifest, the historical model-blob receipt and the publisher's file metadata agree on the expected identity. The expected file was not found at the Windows locations checked. | The recorded `dr-train` copy and runtime image are the preferred candidate. Confirm their current presence, identity and available capacity. |
| Can the local Windows machine run all phases? | Windows has 12 logical processors, 15.67 GiB installed RAM, about 3.49 GiB free RAM and 58.62 GiB free on C: at inspection. Only Intel UHD Graphics was listed. The existing RDKit installation metadata was present in both CuraLoop environments. | Use Windows for scoped local documentation and later CPU-only tasks that pass their own headroom check. Recommend `dr-train` for a possible P2 pilot only after inventory and a fresh release. Neither host has a measured P2 capacity result. |

Sources and exact identifiers are in the [P0 evidence record](01_EVIDENCE_AND_CONDITIONAL_PLAN.md).

## One decision for the owner

**Recommended: authorize a one-time, read-only inventory of the existing `dr-train` machine.** Use the existing access profile, with a proposed ceiling of 30 wall minutes and 1 aggregate CPU core-hour, no GPU allocation. Check only the recorded model and runtime image, plus available RAM, disk and a candidate GPU's current capacity and reservations. Permit metadata inspection and hashing of the one already stored model file. The decision covers the inventory only and grants zero model/data downloads, inference, service starts, research-job control and spending.

A matching inventory would make it possible to present one concrete P1–P2 release proposal. If the owner prefers to avoid remote access, maintain **HOLD** or supply an equivalent current inventory receipt. A missing identity, busy unavailable allocation, or unclear access returns a hold with the exact reason.

P1 would establish whether the ChEMBL frame can yield the proposed 96 connected groups and four answerable compound–target dossiers per group. P2 would establish whether the comparison is worth running and fits the limits. Both are future work. The provisional five-point practical benchmark remains an interpretation aid for the later result. The owner can evaluate a dossier's usability against assay-level evidence, missingness and qualifiers once an authorized development example exists. [Conditional scope and stop rules](01_EVIDENCE_AND_CONDITIONAL_PLAN.md).
