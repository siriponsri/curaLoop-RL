# Evidence and entity linking

## The bridge joins records, not conclusions

The same dossier may contain a patent passage, a curated activity record, a computed descriptor and an agent hypothesis. Keep these as separate evidence objects. The GUI can connect them with explicit relationship types, but must preserve why each edge exists and what it does not establish.

| Link | Required basis | Remaining limit |
|---|---|---|
| Patent publication -> passage | Original document identity, section locator and exact source span/provenance | A span match does not establish patent status or legal interpretation |
| Passage -> chemical mention | Located text/table/structure reference and extraction method | Names, examples and Markush descriptions may be ambiguous |
| Mention -> structure | Document-grounded mapping or corroborated identifier; transformation record | Parent/salt/stereo equivalence may be partial |
| Structure -> activity | Explicit compound and assay record linkage | Similar molecules and text proximity are insufficient |
| Activity -> target | Source target mapping plus organism/endpoint/context | Target-family or phenotype observations may not support a single-protein claim |
| Evidence -> conclusion | Named task contract and satisfied obligations | A narrow supported conclusion is not drug efficacy or freedom to operate |

## Proposed identity policy

Retain raw identifiers and structure representations. Record each normalization step and its version. An exact match, standardized parent match, candidate match and unresolved match are separate statuses. An ambiguous link displays candidates or requests review; it cannot be upgraded because the downstream result looks plausible.

Patent-family membership is useful for grouping and deduplication, but publication versions can contain different claims and text. Keep family IDs in addition to publication IDs and section locators. Preserve jurisdiction/kind code/date as reported metadata; do not infer current legal standing from a publication number.

## Data approach

The main study uses its own approved scientific snapshot and independent oracle. For the later patent bridge, prefer a bounded set of curated patent-linked bioactivity records and original-document evidence before tackling arbitrary full-patent extraction. BindingDB and SureChEMBL provide relevant starting evidence and identifiers; HARVEST is close prior art for agentic extraction. Exact releases, permissions, overlap and task definitions must be checked before any acquisition. See [data and literature](11_RELATED_WORK_AND_DATA.md).

If curated BindingDB answers are visible to an agent, describe the task as retrieval and verification. A blind-extraction evaluation must keep the reference answer outside the agent's tools and observations. The same source/data access applies to all competitors.

## Exposure and deduplication

Use a manifest of source document/family, compound identity/structure cluster, target, assay and dataset role. Check overlap before training/evaluation splits. Imported PTP research material does not become public training data merely because its transport is MCP. Sealed and unknown-role records are denied from the bridge; development-exposed data remains labelled exposed.
