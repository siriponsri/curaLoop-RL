# Source register

Source identities, roles and reading depth are separate. A real DOI/title match does not validate methods, current artifacts or this design. No bibliographic author is guessed where normalization is incomplete.

## V4L01 — BindingDB in 2024: a FAIR knowledgebase of protein-small molecule binding data

[Primary/source record](https://pubmed.ncbi.nlm.nih.gov/39574417/) · DOI: `10.1093/nar/gkae1075` · Year: 2025

**Status:** journal article

**Read depth:** Primary PubMed metadata/abstract; scite indexed fulltext chars 0–16000 (introduction, data structure, resource relationships, curation). Not entire paper.

**Role:** Recommended reference-candidate source for bounded patent evidence verification

- Paper-era screening excludes binned-only affinity patents.

- Database mirrors can share provenance.

- Curated rows are not infallible ground truth.

- Current data license/API limits and eligible cohort counts unverified.

## V4L02 — SureChEMBL: a large-scale, chemically annotated patent document database

[Primary/source record](https://pmc.ncbi.nlm.nih.gov/articles/PMC4702887/) · DOI: `10.1093/nar/gkv1253` · Year: 2016

**Status:** journal article

**Read depth:** Primary metadata and scite indexed fulltext chars 0–16000; introduction and data-content sections. Not entire paper.

**Role:** Patent–compound indexing and section provenance

- Historical implementation, not a current release specification.

- Compound mention does not establish assay outcome.

## V4L03 — SureChEMBL bulk data

[Primary/source record](https://chembl.gitbook.io/surechembl/downloads/bulk-data)

**Status:** maintained documentation

**Read depth:** Full retrieved documentation page, 98 lines

**Role:** Current schema for compounds, patents, families, compound/section maps and biomedical entities

- Bulk snapshots and release-specific schema not inspected.

- Unknown family_id is represented by -1 in documentation.

- Section label does not interpret claim scope.

- Current data-client documentation says old client no longer receives updates.

## V4L04 — HARVEST: Unlocking the Dark Bioactivity Data of Pharmaceutical Patents via Agentic AI

[Primary/source record](https://www.biorxiv.org/content/10.64898/2026.03.15.711910v1) · DOI: `10.64898/2026.03.15.711910` · Year: 2026

**Status:** preprint; no peer-reviewed venue verified

**Read depth:** SciSpace metadata/abstract; primary indexed abstract; scite indexed main fulltext chars 0–32000 of 32500. Supplementary methods/artifacts not inspected.

**Role:** Closest direct agentic patent bioactivity extraction and H-Bench prior

- SciSpace and current indexed body differ in record/scaffold/target totals and agreement figures; no headline quantitative claim adopted.

- Strong reliance on structured USPTO XML/chemical attachments.

- Markush and figure-only assay extraction limitations.

- Most corpus records lack an independent reference according to paper.

- Artifact URL, version and redistribution license unverified.

- Absence from BindingDB does not prove pretraining exclusion.

## V4L05 — ChEMU: Named Entity Recognition and Event Extraction of Chemical Reactions from Patents

[Primary/source record](https://pmc.ncbi.nlm.nih.gov/articles/PMC7148043/) · DOI: `10.1007/978-3-030-45442-5_74` · Year: 2020

**Status:** conference paper introducing CLEF evaluation lab

**Read depth:** Primary indexed abstract/introduction/task description; primary author publication record. Entire paper and data not read.

**Role:** Optional reaction-role and event extraction task

- Reaction events are not bioactivity evidence tuples.

- Noncommercial restriction displayed for dataset; no downstream redistribution permission inferred.

## V4L06 — A Benchmark Evaluation of Chemical Structure Extraction from Patents: Insights and Challenges in Chemical Structure Recognition

[Primary/source record](https://pubmed.ncbi.nlm.nih.gov/42186716/) · DOI: `10.1021/acs.chemrestox.6c00057` · Year: 2026

**Status:** journal article

**Read depth:** Primary PubMed metadata/abstract only; scite returned no readable body

**Role:** Chemical diagram extraction boundary and optional component-level benchmark

- No dataset files or exact sample/metric details verified.

- Do not extrapolate benchmark observations to all patent diagrams.

## V4L07 — Papyrus: a large-scale curated dataset aimed at bioactivity predictions

[Primary/source record](https://link.springer.com/article/10.1186/s13321-022-00672-x) · DOI: `10.1186/s13321-022-00672-x` · Year: 2023

**Status:** journal article

**Read depth:** Publisher abstract/introduction and selected methods: source integration, normalization, quality tiers, Papyrus++, mapping. Not entire paper.

**Role:** Optional downstream predictive modelling resource

- Modelling-oriented harmonization is not an original-patent evidence oracle.

- Preserve assay/identity/provenance transformations.

- Do not attribute paper results to later release contents.

## V4L08 — PubChem 2025 update

[Primary/source record](https://pubmed.ncbi.nlm.nih.gov/39558165/) · DOI: `10.1093/nar/gkae1059` · Year: 2025

**Status:** journal article

**Read depth:** Primary metadata, abstract and indexed introduction/collection descriptions; not full article

**Role:** Identity bridging and patent co-occurrence discovery

- Co-occurrence is not experimental evidence.

- Substance/compound/bioassay provenance must remain distinct.

- No current record counts or current release schema assumed.

## V4L09 — SureChEMBL in 2026: an open database of chemical and biomedical annotations from the patent literature

[Primary/source record](https://academic.oup.com/nar/advance-article/doi/10.1093/nar/gkag1057/9002501) · DOI: `10.1093/nar/gkag1057` · Year: 2026

**Status:** journal article; published 27 October 2026

**Read depth:** Primary publisher metadata, abstract, selected methods (extraction/API/delivery), data availability and relevant references. Not all article sections.

**Role:** Current patent chemical/biomedical annotation and data-access infrastructure

- No release artifact downloaded or schema exercised.

- Primary paper weekly bulk cadence differs from documentation biweekly cadence.

- Resource data CC BY 4.0 statement does not automatically license every underlying text/image or model.

## P01 — ToolUniverse: An open platform for democratizing AI scientists

[Primary/source record](https://arxiv.org/abs/2509.23426) · DOI: `10.48550/arXiv.2509.23426` · Year: 2025

**Read depth:** Current primary abstract+metadata; SciSpace older record; Scite current-title metadata. MCP-term lookup returned no excerpt. No full-text inspection.

**Review scope:** Earlier GUI/MCP/RL direction review in this conversation on 2026-11-20; not a new full-text read

**Role:** Extensible scientific tool ecosystem, typed interfaces, backend-agnostic invocation, generated/refined tool interfaces and composed workflows.

- SciSpace old title/authors and600tools conflict with current v3 title/11authors/2700+tools/130+skills. Version-pin any count. No inference about RL or MCP implementation details from abstract alone.

## P02 — Beyond Prompt-Based Planning: MCP-Native Graph Planning-based Biomedical Agent System

[Primary/source record](https://arxiv.org/abs/2606.04494) · DOI: `10.48550/arXiv.2606.04494` · Year: 2026

**Read depth:** Primary indexed abstract previously verified; fresh SciSpace full metadata/abstract; fresh Scite metadata with restricted body. No full text.

**Review scope:** Earlier GUI/MCP/RL direction review in this conversation on 2026-11-20; not a new full-text read

**Role:** BioinfoMCP Compiler standardizes heterogeneous biomedical software; a typed graph connects tools,operations,datatypes and workflow stages for planning.

- Preprint; tool conversion and graph planning are already adjacent. No learned-RL claim verified.

## P03 — Democratising real-world drug discovery through agentic AI

[Primary/source record](https://www.sciencedirect.com/science/article/pii/S1359644626000103) · DOI: `10.1016/j.drudis.2026.104605` · Year: 2026

**Read depth:** Primary indexed publisher abstract/highlights/metadata; SciSpace metadata/abstract; Scite metadata-only due license restriction. No full paper.

**Review scope:** Earlier GUI/MCP/RL direction review in this conversation on 2026-11-20; not a new full-text read

**Role:** ChatInvent: practitioner account of multi-agent drug-discovery system with GUI and molecular-design/synthesis-planning integration.

- Publisher labels review article. Author-reported adoption does not independently quantify all workflow benefits; SciSpace author list omitted one primary author.

## P04 — WeMol: A Cloud-Based and Zero-Code Platform for AI-Driven Molecular Design and Simulation

[Primary/source record](https://pubs.acs.org/doi/10.1021/acs.jcim.6c00014) · DOI: `10.1021/acs.jcim.6c00014` · Year: 2026

**Read depth:** Primary indexed publisher abstract and issue metadata; PubMed metadata; SciSpace metadata/abstract; Scite metadata-only due license restriction. No full text.

**Review scope:** Earlier GUI/MCP/RL direction review in this conversation on 2026-11-20; not a new full-text read

**Role:** Zero-code cloud workflow construction across similarity,docking,ADMET,generation,and molecular dynamics.

- Primary second author Xin Yan; SciSpace and Scite say Xiaoli Yan. Keep raw conflict and use primary. No RL controller verified.

## P05 — Molecular Lead Optimization via Agentic Tool Planning

[Primary/source record](https://arxiv.org/abs/2605.28862) · DOI: `10.48550/arXiv.2605.28862` · Year: 2026

**Read depth:** Primary abstract and targeted full text sections4-5,Algorithm1; SciSpace search excerpt.

**Review scope:** Earlier GUI/MCP/RL direction review in this conversation on 2026-11-20; not a new full-text read

**Role:** TRACE uses budget-aware tool sequencing,trajectory reuse,and feedback-based in-context correction.

- Explicitly training-free; adaptive orchestration must not be mislabeled RL. Strong non-RL baseline.

## D01 — The ChEMBL Database in 2023: a drug discovery platform spanning multiple bioactivity data types and time periods

[Primary/source record](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767899/) · DOI: `10.1093/nar/gkad1004` · Year: 2024

**Read depth:** Primary indexed abstract, introduction and selected data-content/access excerpts; not entire paper. Metadata corroborated by official ChEMBL citation page.

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## D02 — ChEMBL web services: streamlining access to drug discovery data and utilities

[Primary/source record](https://pmc.ncbi.nlm.nih.gov/articles/PMC4489243/) · DOI: `10.1093/nar/gkv352` · Year: 2015

**Read depth:** Primary indexed abstract and official ChEMBL citation metadata; full body not read.

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## S01 — ChEMBL Data Questions

[Primary/source record](https://chembl.gitbook.io/chembl-interface-documentation/frequently-asked-questions/chembl-data-questions)

**Read depth:** full relevant FAQ sections on standardization, pChEMBL, validity, duplicate flags and target-confidence scores

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## S02 — ChEMBL General Questions

[Primary/source record](https://chembl.gitbook.io/chembl-interface-documentation/frequently-asked-questions/general-questions)

**Read depth:** full licensing and release-version sections; additional page context

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## S03 — ChEMBL Data Web Services

[Primary/source record](https://chembl.gitbook.io/chembl-interface-documentation/web-services/chembl-data-web-services)

**Read depth:** resource list, status resource, pagination and filtering sections

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## S05 — An overview of the RDKit

[Primary/source record](https://www.rdkit.org/docs/Overview.html)

**Read depth:** overview, licensing, release cadence and citation sections

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## S12 — Empirical Software Engineering: Aims and scope

[Primary/source record](https://link.springer.com/journal/10664/aims-and-scope)

**Read depth:** full substantive scope text

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## S14 — Journal of Systems and Software: official description and scope

[Primary/source record](https://shop.elsevier.com/journals/journal-of-systems-and-software/0164-1212)

**Read depth:** full substantive scope, negative-result/replication and Open Science sections

**Review scope:** Earlier package source review on 2026-11-20; D01 and official ChEMBL FAQ/API statements rechecked in v4

## R1 — ToolOrchestra: Elevating Intelligence via Efficient Model and Tool Orchestration

[Primary/source record](https://arxiv.org/abs/2511.21689) · DOI: `10.48550/arXiv.2511.21689` · Year: 2025

**Status:** preprint as reviewed

**Read depth:** Consensus discovery and abstract fetched in v4; primary method review in immediately preceding direction review.

**Role:** Prior learned efficient model/tool orchestration and transfer; strong alternative context.

- Its gains and model-training cost are not Conductor feasibility evidence.

## R2 — Semantic Context for Tool Orchestration

[Primary/source record](https://arxiv.org/abs/2507.10820v1) · DOI: `10.48550/arXiv.2507.10820` · Year: 2025

**Status:** preprint as reviewed

**Read depth:** Consensus abstract fetched; alphaXiv raw pages 1–4 and selected appendices for formulation and features.

**Role:** Contextual-bandit comparator and semantic action features.

- Conditional bounds are not universal guarantees for the proposed scientific workflow.

- Current release/artifacts not exercised.

## R3 — One Policy, Any Budget: Internalizing Budget-Aware Search via Reinforcement Learning

[Primary/source record](https://arxiv.org/abs/2609.00813) · DOI: `10.48550/arXiv.2609.00813` · Year: 2026

**Status:** preprint as reviewed

**Read depth:** Consensus abstract fetched; alphaXiv raw formulation, budgets, baseline tables, limitations and training appendix.

**Role:** Budget-conditioned learning and narrow budget-transfer prior.

- QA/search-call objective differs from source-based dossier completion.

- Reported eight H800 80GB setup is not assumed or proposed here.

- Consensus venue label not independently verified; cite arXiv.

## R4 — MCP-Universe RL: A Framework for Training MCP Tool-Use Agents via Reinforcement Learning

[Primary/source record](https://arxiv.org/abs/2608.22167) · DOI: `10.48550/arXiv.2608.22167` · Year: 2026

**Status:** preprint as reviewed

**Read depth:** Earlier focused direction review: Consensus abstract fetch, primary project source and alphaXiv raw pages 1–9.

**Role:** MCP environment and rollout orchestration already exists.

- Not a drop-in scientific oracle or proof of solo-compute suitability.

## T01 — FastMCP OpenAPI integrations

[Primary/source record](https://gofastmcp.com/docs/integrations/openapi)

**Status:** official documentation

**Read depth:** Official page freshly opened in v4.

**Role:** Reuse API-to-MCP conversion and deliberate curated operation selection.

- Generated interface shape does not certify scientific semantics or authorization.

## T02 — FastMCP Proxy providers

[Primary/source record](https://gofastmcp.com/docs/servers/providers/proxy)

**Status:** official documentation

**Read depth:** Official page in immediately preceding direction review.

**Role:** Reuse controlled MCP facade/proxy instead of inventing transport.

- Version, authentication, session and header behavior require implementation checks.

## T03 — ToolUniverse MCP support

[Primary/source record](https://zitniklab.hms.harvard.edu/ToolUniverse/guide/building_ai_scientists/mcp_support.html)

**Status:** official project documentation

**Read depth:** Official project page in immediately preceding direction review.

**Role:** Selected scientific capability reuse.

- Task-level correctness, release, license and side effects must be validated per selected tool.

## T04 — About the official MCP Registry

[Primary/source record](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/about.mdx)

**Status:** official repository documentation

**Read depth:** Official document freshly opened in v4.

**Role:** Registry metadata/namespace role; registry is not scientific certification.

- Mutable documentation; SDK/protocol versions must be pinned at implementation.
