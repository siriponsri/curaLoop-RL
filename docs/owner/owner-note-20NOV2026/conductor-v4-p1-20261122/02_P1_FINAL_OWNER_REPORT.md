# Conductor v4 P1 final owner report

22 November 2026, Bangkok. **P1 stopped: the fixed reserve cannot supply 96 eligible independent groups. P2 did not start.**

## Decision and scope

The owner approved P1 and conditional P2, followed by a narrow source-provenance amendment. P1 had to use ChEMBL 37 and validate the live response contract before and after acquisition, retain response SHA-256 digests, and keep the original sample criterion, resource caps and deadline. The earlier source-admission hold remains a historical receipt. This result closes the amended P1 route without opening P2 or P3. [Earlier source admission](00_P1_SOURCE_GATE_AND_DECISION.md) · [Original staged proposal](../conductor-v4-dr-train-inventory-20261121/00_OWNER_DECISION.md).

## Verified result

The pre-acquisition census enumerated 5,869 unique target identifiers with human taxonomy and a single-protein target type in ChEMBL 37. A seed and SHA-256 ordering rule were recorded before the requests. The first 160 formed the fixed reserve. Each independent group requires a distinct designated target with at least four distinct compounds that can supply eligible exact-measurement dossiers. The screen used the provider's target-scoped IC50 row counts and exact-relation row counts under that requirement. It retained only activity identifiers as markers and did not retrieve potency values. [Scientific contract](../docs/21_SCIENTIFIC_CONTRACT.md).

| Screen disposition | Targets |
|---|---:|
| Checked before stopping | 97 |
| Fewer than four IC50 records in the declared query scope | 59 |
| Four or more IC50 records, with fewer than four exact-relation records | 3 |
| Query scope exceeded the approved 5,000-record per-target completeness ceiling | 3 |
| **Total definitely excluded** | **65** |
| Screened with no exclusion at this optimistic stage | 32 |
| Remaining reserve targets not screened | 63 |
| **Maximum possible groups in the fixed reserve** | **95** |

Even if all 32 remaining screened targets and all 63 unexamined targets were eligible and mutually independent, the reserve could supply at most 95 groups. This is below the required 96. The worker stopped at the first decisive bound. No reserve target was replaced. Four distinct eligible compounds require at least four exact records. Positivity, duplicate flags, identifier/assay provenance and shared lineages could reduce the remaining count. The exact eligible count was not established. This result concerns the frozen frame and approved limits. It supplies no estimate of an AI benefit or of eligibility across ChEMBL as a whole.

## Source and accounting

- ChEMBL reported database release 37 both before and after the screen. Canonical SHA-256 fingerprints of the live activity, target and assay schemas matched across the two checks. The delivery retains the actual response-body digests and query metadata alongside the source/schema checks. The software build identifier remains undisclosed under the approved amendment. [ChEMBL service documentation](https://chembl.gitbook.io/chembl-interface-documentation/web-services/chembl-data-web-services).
- The screening worker made 152 requests and retained 815,582 response-body bytes. The earlier seven admission attempts bring the cumulative totals to 159 attempts and 872,323 retained bytes. The independent recount reread all 152 screen bodies against SHA-256, reconstructed reserve selection and exclusions, and verified the before/after source bindings.
- Screening took 277.344 wall seconds and used 1.390625 measured worker CPU seconds. Administrative ceilings and the worker's wall/affinity booking are recorded separately in the receipt. No GPU, model, SSH, paid service, training, or held-out comparison was used. The 96-group split and P2 calibration were not run.
- The recount verified 21 selected preservation identities and all 83 original package checksums. The original budget and 6 December 2026 16:41:09 Bangkok deadline were kept. Unused allowance does not carry forward to a different frame or P2. No commit or push was made.

**Owner disposition:** stop this approved route at P1. Any later change to the frame, eligibility criteria or group threshold needs a separate owner decision. [Final P1 receipt](03_P1_FINAL_RECEIPT.json).
