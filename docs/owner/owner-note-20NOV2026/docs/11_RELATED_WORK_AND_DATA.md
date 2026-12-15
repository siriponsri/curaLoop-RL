# Patent-to-evidence related work and the recommended data path

**Scope: future patent extension only.** The current sole main study is the ChEMBL scientific acquisition protocol in `09_RESEARCH_PROTOCOL.md` and `21_SCIENTIFIC_CONTRACT.md`. This document does not add a second confirmatory study or change that source frame.

Review date: 20 November 2026. Scope: a bounded literature and documentation review for the next Conductor plan. No datasets, models, patent archives, or benchmark artifacts were downloaded; no experiments were run. The sources below support design choices, not a claim that the proposed system has been validated.

## 1. Position the contribution around evidence quality and decisions

Conductor can remain a general scientific workbench with a GUI, extensible tool adapters, and an optional learned orchestration policy. Patent-to-pilot should be a substantial workflow within that product. It should turn a research question into a reviewable evidence dossier and a proposed next experiment, with the provenance and uncertainty needed to decide whether to proceed.

Agentic extraction of patent bioactivity is already direct prior work: HARVEST extracts structured compound–activity–target records from pharmaceutical patents and introduces H-Bench [V4L04]. Structure indexing, curated patent bioactivity, patent entity/reaction extraction, and patent co-occurrence search also have established resources [V4L01–V4L03, V4L05, V4L08]. Consequently, neither a GUI, MCP integration, nor an agent that reads patents is sufficient on its own as the research contribution.

**Recommended research proposition:** evaluate whether an orchestrator can choose retrieval, identity resolution, source verification, reconciliation, or abstention actions that improve the correctness and completeness of a scientific evidence dossier under a fixed resource budget. A learned policy is one candidate mechanism, subject to comparison with deterministic and training-free policies. The empirical claim concerns decision quality on a declared task population; general product extensibility remains a product capability to demonstrate separately.

This is a proposed differentiation, not a verified novelty claim. A future patent-extraction contribution requires a closer implementation-level comparison with HARVEST before a manuscript asserts an advance. HARVEST is contextual prior work, not a new mandatory baseline or prerequisite for the current ChEMBL acquisition study.

## 2. Directly relevant sources and what each establishes

| ID | Primary work or maintained source | Established overlap and useful role | Boundary and actual read depth |
|---|---|---|---|
| V4L01 | Liu et al., **BindingDB in 2024: a FAIR knowledgebase of protein-small molecule binding data**. NAR 53(D1), 2025; online 2024. [DOI](https://doi.org/10.1093/nar/gkae1075) | Provides patent-derived measurements associated with molecular structures, protein identifiers, assay descriptions, and source records. The described patent workflow uses software-assisted preparation followed by two curators. Strongest initial reference-candidate source. | Paper-era selection rejects patents containing only binned affinity data; this limits representativeness. Curated records remain fallible. Primary metadata/abstract plus indexed full-text introduction, data structure, resource relationships, and curation sections read through scite, characters 0–16,000; not the entire paper. |
| V4L02 | Papadatos et al., **SureChEMBL: a large-scale, chemically annotated patent document database**. NAR 44(D1), 2016; online 2015. [DOI](https://doi.org/10.1093/nar/gkv1253) | Describes automated compound extraction from text, images, and structure attachments, with patent and document-section mappings. Reuse it as an identity/provenance resource. | Compound presence does not supply an assay result. The paper describes its historical system, not all current implementation details. Primary metadata and indexed full-text introduction/data-content sections read through scite, characters 0–16,000. |
| V4L03 | EMBL-EBI, **SureChEMBL bulk-data documentation**, accessed 2026-11-20. [Official documentation](https://chembl.gitbook.io/surechembl/downloads/bulk-data) | Current schemas expose compounds, patents, family IDs, and patent–compound–section links; section codes distinguish description, claims, abstract, title, image, and structure attachments. | Full documentation page read. Current documentation says the old data client no longer receives updates. A section label is document provenance, not an interpretation of legal claim scope. No bulk snapshot inspected. |
| V4L04 | Shepard et al., **HARVEST: Unlocking the Dark Bioactivity Data of Pharmaceutical Patents via Agentic AI**. bioRxiv preprint, 2026. [DOI](https://doi.org/10.64898/2026.03.15.711910) | Direct overlap: agentic USPTO patent extraction, molecular/target normalization, comparison with BindingDB, and H-Bench for bioactivity prediction evaluation. | SciSpace record/abstract and scite-indexed main text, characters 0–32,000, read. The text relies on structured USPTO inputs and identifies Markush, figure-only data, target resolution, and reference-coverage limits. Headline counts/agreement differ between indexed versions; no single release or artifact license was verified. No peer-reviewed venue verified. |
| V4L05 | Nguyen et al., **ChEMU: Named Entity Recognition and Event Extraction of Chemical Reactions from Patents**. ECIR 2020. [DOI](https://doi.org/10.1007/978-3-030-45442-5_74) | Provides a directly relevant patent-language task: entities with reaction roles, event triggers, and arguments. Useful for a later reaction/protocol extraction module. | Primary metadata, abstract, and indexed introduction/task description read; complete paper and examples not inspected. The task is reaction extraction, not compound–assay correctness. The linked [dataset v1](https://doi.org/10.17632/wy6745bjfj.1) lists CC BY-NC 3.0; do not assume permission to redistribute it within a commercial product. |
| V4L06 | Tariq et al., **A Benchmark Evaluation of Chemical Structure Extraction from Patents: Insights and Challenges in Chemical Structure Recognition**. Chemical Research in Toxicology 39(7), 2026. [DOI](https://doi.org/10.1021/acs.chemrestox.6c00057) | Evaluates patent chemical-image extraction tools and motivates explicit treatment of ambiguous diagrams and structure-recognition failures. | Primary PubMed metadata/abstract read. scite returned no readable body. Detailed dataset size, release license, and per-method performance were not verified. Do not use it to claim that arbitrary patent OCR is solved. |
| V4L07 | Béquignon et al., **Papyrus: a large-scale curated dataset aimed at bioactivity predictions**. Journal of Cheminformatics 15, 3 (2023). [DOI](https://doi.org/10.1186/s13321-022-00672-x) | Integrates and standardizes bioactivity sources for predictive modelling; provides quality filtering and Papyrus++ construction. Useful optional downstream modelling context. | Publisher abstract and selected methods read, including normalization, quality tiers, and mapping. This does not establish a document-span reference for patent extraction. The separate [2024.2 release](https://zenodo.org/records/13987985) documents later fixes; paper results and later release contents must not be conflated. |
| V4L08 | Kim et al., **PubChem 2025 update**. NAR 53(D1), 2025; online 2024. [DOI](https://doi.org/10.1093/nar/gkae1059) | Describes the patent knowledge panel and distinct compound, substance, and bioassay collections. Useful for identity bridges and source discovery. | Primary abstract, metadata, and indexed collection descriptions read. Patent co-occurrence is a discovery signal; it is not a measured interaction or independent corroboration of a copied assay record. |

## 3. Recommended data path for a future approved patent study

**Use a bounded, version-pinned set of BindingDB staff-curated patent entries, link each candidate measurement back to the original patent evidence, and use SureChEMBL and PubChem only for declared identity/provenance functions.** This reduces the initial dependence on arbitrary PDF OCR while retaining a scientifically consequential problem: deciding whether the claimed compound–target–measurement relationship is actually supported.

The review supports this source choice, but the exact eligible volume, download size, API limits, redistribution terms, and annotation effort remain unmeasured. The next plan must therefore specify a finite readiness gate before making any dataset-size or budget promise.

### Proposed inclusion contract

Begin with a declared patent jurisdiction/language and document format compatible with the accessible source pipeline. Require an identifiable publication, an explicit discrete compound, a resolved target specification, and at least one quantitative assay statement that can be inspected in the source. Do not select targets or documents after seeing the orchestrator's performance. Preserve an eligibility ledger for inaccessible, ambiguous, and unsupported cases instead of silently replacing them.

A narrower exact-measurement cohort is a candidate for a future separately approved patent study. Censored values, categories, ambiguous structures, and complex targets should have explicit handling and may form a prespecified extension. Report the resulting population restriction. Success on a curated US patent cohort does not establish success on all jurisdictions, all patent formats, or all biomedical hypotheses.

### Proposed record contract

Keep an immutable source representation alongside each normalized representation:

- **Document:** publication identifier with kind code, family identifier when available, source URL, publication date, retrieval timestamp, document version/hash, and section/table/page or XML locator.
- **Compound:** original label and representation, exact normalized structure with stereochemistry where supported, full InChIKey, normalization procedure/version, source database identifiers, and ambiguity status.
- **Target:** original wording, resolved accession, organism, construct/mutation/domain or complex description when available, and resolution uncertainty.
- **Measurement:** assay identifier/description, endpoint type, comparator, original value and unit, normalized value and unit, and relevant experimental conditions. Keep IC50, EC50, Ki, and Kd distinct; retain inequalities and missing values.
- **Evidence:** supporting span or table-cell references, extraction method, database lineage, adjudication status, unresolved conflicts, and the reason for any abstention.
- **Decision:** action history, tool/provider version, observed cost/latency when later measured, accepted evidence, rejected evidence with reasons, and the proposed next scientific step.

These are proposed requirements, not a claim that every source already supplies every field. In particular, source-span annotation and qualified target/assay matching may require new curation.

### Reference construction and evaluation access

A BindingDB row should nominate a candidate reference, followed by a prespecified independent check against the original patent. Record disagreements and uncertainty; do not force source agreement. Use separate roles for policy development and held-out adjudication. Group patent-family equivalents and duplicate underlying measurements before assigning splits. Unknown family identifiers need an explicit unresolved-family rule; they are neither evidence of independence nor one common family.

BindingDB, ChEMBL, and PubChem exchange data [V4L01]. Their agreement can therefore arise from shared lineage. Count underlying documents/experiments, not the number of database mirrors, when evaluating corroboration. Preserve exact molecular identity for evidential matching; connectivity-only joins should be flagged as a broader relation rather than silently equated with stereochemical identity.

If public curated records are available to an agent during evaluation, describe the task as **retrieval and verification**. A blind-extraction claim requires excluding those answer-bearing records from every evaluated arm and documenting that access restriction. The proposed real-workflow evaluation can legitimately allow curated sources, provided all comparison arms have the same information access and the independently adjudicated source evidence remains the assessment reference.

Useful outcomes include complete evidence-tuple correctness, supported-statement precision, evidence coverage, successful abstention on unresolved cases, and cost per correctly supported dossier. Treat units of analysis and grouped uncertainty as protocol decisions. Do not infer biochemical validity merely because an extraction is faithful to its source; a patent-reported assay and a prospectively replicated assay are different evidence states.

## 4. Optional expansion after the first path is fixed

**HARVEST/H-Bench:** inspect an exact code/data release, provenance schema, license, and source-document accessibility before reuse. Compare a reproduced or clearly bounded HARVEST-style extraction path only if feasible under the approved budget. H-Bench's intended role is prediction evaluation; it is not automatically a gold standard for an agent's reasoning or extraction. Absence from BindingDB does not prove absence from an LLM's pretraining. Numerical claims are withheld here because the accessed versions disagree [V4L04].

**ChEMU and chemical-image benchmarks:** use as separate module-level evaluations when reaction/protocol extraction or image recognition is added. Keep their labels, denominators, and task metrics distinct from bioactivity evidence linking [V4L05–V4L06].

**Papyrus:** consider only when a downstream predictive-model question is approved. Pin the release and retain upstream provenance, measurement types, and identity transformations. Do not substitute a modelling-ready aggregate for original patent evidence [V4L07].

## 5. Verified findings, provisional choices, and remaining decisions

**Verified in this review:** the named papers and DOI identities; direct HARVEST overlap; BindingDB's described curation and cross-database sharing; SureChEMBL's current documented section/family schema and old-client warning; the distinct ChEMU reaction task; ChEMU v1's displayed license; the stated roles of Papyrus and PubChem. Read depth differs by source as recorded above.

**Provisional design choices:** the bounded BindingDB-first cohort, evidence tuple, action space, reference-construction method, split rules, evaluation outcomes, and learned-policy comparison. These must be made concrete within a future separately approved patent protocol before approval.

**Still unverified:** available cohort counts and resource budget; current source access/redistribution conditions; exact HARVEST version, code/data availability and license; completeness of source spans; future-target transfer; any downstream biological benefit; and the advantage of RL over simpler orchestration.

This component authorizes no data acquisition or experiment. It does not reopen the existing private/frozen evaluations, assert novelty priority, interpret patent claim coverage, or make a freedom-to-operate conclusion. A pilot proposal remains subject to the project's scientific review and execution authorization.

## 7. Current SureChEMBL update

The primary **SureChEMBL in 2026** paper, published 27 October 2026, adds a current account of redesigned chemical/biomedical annotation, API access and bulk delivery [V4L09]. Its methods and data-availability sections were inspected directly in the publisher page. The paper states CC BY 4.0 for the SureChEMBL data; this does not establish unrestricted rights to every underlying patent image/text or third-party/model artifact. The paper says weekly bulk exports while the maintained page reviewed says every two weeks. Pin the selected actual release rather than assume either cadence. No release files were downloaded.

[V4L09] Bosc et al. (2026), [SureChEMBL in 2026: an open database of chemical and biomedical annotations from the patent literature](https://doi.org/10.1093/nar/gkag1057).
