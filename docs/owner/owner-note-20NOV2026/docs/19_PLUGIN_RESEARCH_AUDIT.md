# Research connector audit

Review date: **20 November 2026**. This is a focused source/architecture review, not a systematic review, an exhaustive novelty certificate or an execution study. Paper metadata, abstracts, indexed full text, primary pages, repositories and actual runtime behavior are distinct evidence levels.

| Connector or source | Actual use in this review chain | What the evidence supports / limit |
|---|---|---|
| GitHub MCP | Fresh metadata, pinned branch/tree and selected documentation/code reads for both repositories | Current remote source capabilities and documented status; not local Windows diffs or process status |
| SciSpace | Scientific-agent direction searches; fresh patent-data search and HARVEST fetch | Discovery and abstract metadata; indexed title/version differences were resolved or retained as unresolved |
| Consensus | Fresh orchestration/budget/semantic-tool searches and abstract fetches for ToolOrchestra, Semantic Context for Tool Orchestration and One Policy, Any Budget | Comparator and scope choices; abstracts do not prove implementation equivalence or transferable costs |
| scite | Fresh identifier searches and indexed full-text sections for HARVEST, BindingDB and historical SureChEMBL | Relevant extraction/curation limitations; full-text access failed or was absent for some other records |
| Scholar Sidekick | Batch title/identifier audit of eight new patent/data references, including SureChEMBL 2026 | Eight metadata matches, no retraction flag returned; not an endorsement of methods or a guarantee about every notice |
| Zotero Desktop skill | Local API/connector/profile status probe | Local API and connector unavailable; user library could not be searched or updated. Importable bibliography is supplied instead. |
| alphaXiv | Raw primary pages and selected appendices for the semantic-bandit and AnySearch papers; earlier MCP-Universe RL method review | Formulation/feature/budget and reported-cost details; no experiment replication |
| Undermind | Successful focused search in the immediately preceding GUI/MCP/RL direction review | Supplemental discovery; retained with that review's scope, not represented as a new patent-specific search |
| Elicit | Two earlier attempts returned INVALID_ARGUMENT | No evidence attributed to a successful Elicit review; no repeated paid/deep job was started |
| Web search/open | Fresh primary publisher, official data/schema documentation, MCP/FastMCP documentation and repository sources | Independently checked identities and factual boundaries; some PMC/bioRxiv direct opens were blocked, with readable indexed/publisher sources recorded |

## Resolved and unresolved conflicts

- HARVEST already describes agentic patent bioactivity extraction and H-Bench. SciSpace and the indexed body disagree on headline numerical totals/agreement. This package uses qualitative capabilities/limitations and does not select a convenient number. Its dataset artifact version/license remains unverified.
- ToolUniverse's current primary title/version differs from an older SciSpace record. Use the primary v3 identity; tool-count headlines are unnecessary to this design.
- The prior review found differing descriptions of TxAgent training. Do not infer a specific RL algorithm from another paper's characterization; TxAgent is not the proposed learner.
- SureChEMBL 2026's primary paper provides a current redesign/API/data-access account. Its bulk cadence says weekly, while the documentation page reviewed says every two weeks. No fixed cadence is assumed; pin the actual release if a future download is approved.
- ChEMBL release selection through the live API is not historical-version selection. Record acquisition start/end release and preserve actual responses; stop on a release change or unverified identity.
- PTP root LICENSE and README disagree about whether a repository license is declared. The audit records the code license file but does not infer data/model rights from it. The live Scout model path and commercial product requirements also require reconciliation.

## Audit files

`references/references.json`, `references/references.bib` and `references/SOURCE_REGISTER.md` preserve source identities and reading depth. `audit/patent_repository_provenance.json` and `audit/curaloop_repository_provenance.json` record pinned source reads. Connector/search logs and the new Scholar Sidekick batch audit are included. Raw protected project files, scientific datasets and paper full texts are not redistributed.

Failed connectors are explicitly reported. No plugin output is accepted as authority to run a job, expose a hidden dataset, widen an export purpose or change a frozen outcome.
