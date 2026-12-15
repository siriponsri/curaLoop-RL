# Proposed single-source scientific contract

**PROPOSED / NOT_RUN / NOT_AUTHORIZED.** This contract specifies source-faithful evidence assembly, not biological efficacy. The current ChEMBL release, response schema and installed RDKit version remain **UNVERIFIED**. It adds no acquisition permission. Existing empirical rows, private outcomes and Patent-to-Pilot experiment artifacts must not populate examples or fixtures.

## 1. Source boundary and eligibility

Use one ChEMBL release. The API exposes the current release, not an arbitrary historical version [S1]. After acquisition authorization, record release identifiers at acquisition start and end, endpoint/query parameters, pagination receipts, timestamps and SHA-256 hashes of the actual collected responses. A release change, unverifiable release identity or unresolved response inconsistency causes **STOP**. Freeze these responses for replay. Whole-database downloads and automatic source substitutions are excluded.

The proposed task requires a target classified as `SINGLE PROTEIN`, assigned to *Homo sapiens* (taxonomy 9606), with assay-to-target confidence 9. Confidence 8 is excluded because it can represent homologue mapping [S2]. “Human” describes target assignment, not clinical relevance or necessarily the organismal context of the assay. Preserve assay context and comments.

For each requested exact compound identifier, inventory every returned IC50 record in the complete declared query scope. Quantitative eligibility requires matching compound, target and assay identifiers; `standard_type=IC50`; finite positive `standard_value`; a supported standardized relation/unit; validity comment null or `Manually validated`; and an explicitly false potential-duplicate flag. Other records remain in the exclusion ledger with reasons. Missing or undocumented flags are not silently false. Field names here are proposed mappings: verify their types, null semantics and availability against the actual release before freezing the adapter.

## 2. Values, groups and duplicates

Use the standardized value, relation and unit together; retain original fields for provenance. Convert to nM with exact decimal factors: M ×10^9, mM ×10^6, uM/µM/μM ×10^3, nM ×1, pM ×10^-3. Unit case matters. Reject unsupported units, mass concentrations, missing values and nonpositive/nonfinite numbers from quantitative summaries. Do not infer a conversion from molecular weight or substitute pChEMBL.

Accept `=`, `<`, `<=`, `>`, `>=`, mapping Unicode ≤/≥ explicitly. Preserve strictness and direction. Censored measurements remain bounds; never treat their thresholds as exact observations. Unsupported approximate relations enter the exclusion ledger.

Group by **exact compound ID × target ID × assay ID × endpoint**. Never pool assays, compounds, endpoints, salts or stereoisomers into a potency estimate. Structure checks cannot silently collapse source entities.

Repeated occurrences of an identical immutable activity ID count once; retain every retrieval receipt. Conflicting payloads for the same ID block completeness pending resolution. Distinct IDs are distinct source records even if their numbers match; disclose this and make no independence claim. ChEMBL’s potential-duplicate flag can indicate repeated citation rather than independent measurement [S2]. Flagged or unknown-status records remain visible but are excluded from the quantitative set.

For each group, report eligible exact-record count, bound count, exclusion counts/reasons and the median of exact nM values. For an even count, average the two central values. A group with no eligible exact value has `median=null`, never zero. Retain exact decimal results internally; compare displayed medians using decimal round-half-even to three significant figures. Counts, relations, IDs, inclusion decisions and completeness must match exactly.

## 3. Completeness and independent oracle

A complete dossier covers every page of its declared pair query, reconciles distinct activity IDs with available count/continuation receipts, resolves required assay/target/source metadata, accounts for every record, and gives each group’s inventory and summary. A truncated page stream, cap hit, missing metadata or unresolved identity yields `INCOMPLETE`, even when the visible median is correct. Completeness concerns this frozen query scope, not all published knowledge.

The evaluator independently computes these outputs from the complete frozen extract; it must not call the production normalizer, grouping code or release gate. Hand calculations validate boundary fixtures before empirical use. RDKit parsing, identity and descriptor checks are deterministic engineering checks, not measured binding, hit discovery or efficacy evidence.

## 4. Outcome-independent cohort selection

Before any policy output, freeze a hash-ordering rule and seed for the at-most-160-target reserve. A target needs four distinct eligible compound IDs, each with at least one eligible exact measurement. Choose four by the frozen ID hash order, without potency thresholds or controller-success filters. Build dependency components across target aliases, compound identities, assays and source documents before assigning splits; retain cross-links. Select one designated target per component by the same rule. The proposed 96 groups and 48/16/32 split are conditional on eligibility and disjointness. An inadequate viable sample causes **STOP and owner review**, not automatic benchmark changes.

## 5. Synthetic, independently checkable boundaries

All examples below are invented and contain no empirical rows.

| Synthetic inputs | Required result |
|---|---|
| Same assay: `=20 nM`, `=0.05 uM`, `>1 uM` | Exact count 2; median 35 nM; preserve `>1000 nM` separately. |
| Same compound: assay A `=10 nM`; assay B `=90 nM` | Two summaries, 10 and 90; no pooled 50 nM claim. |
| One activity ID delivered twice identically | One source record; two retrieval receipts. |
| `potential_duplicate=true`; or `=0 nM` | Exclusion with the applicable reason; no median contribution. |
| Correct visible values, missing next page | Incomplete dossier; zero complete-dossier credit. |

## Sources

- **S1:** ChEMBL, [General Questions](https://chembl.gitbook.io/chembl-interface-documentation/frequently-asked-questions/general-questions), release-access section read, 2026-11-20.
- **S2:** ChEMBL, [Assay and Activity Questions](https://chembl.gitbook.io/chembl-interface-documentation/frequently-asked-questions/chembl-data-questions), confidence, validity and duplicate sections read, 2026-11-20. The filtering decisions above are this study’s proposed rules, not universal ChEMBL requirements.

- **S3:** Zdrazil et al., [The ChEMBL Database in 2023: a drug discovery platform spanning multiple bioactivity data types and time periods](https://doi.org/10.1093/nar/gkad1004), Nucleic Acids Research 52(D1), 2024; online 2023. Primary metadata/abstract rechecked in this review. This paper supports the scientific data-resource choice; it does not establish the proposed cohort's availability or the current release schema.
