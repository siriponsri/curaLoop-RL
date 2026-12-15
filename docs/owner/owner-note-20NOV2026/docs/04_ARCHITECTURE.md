# Architecture

## Recommended topology

Keep independent repositories and releases. Conductor owns the user-facing scientific task, plan, action selection, local orchestration state and assembled research dossier. Patent-to-Pilot owns its retrieval/indexing models, patent corpus, native job state, native dossier validation and protected research experiments. Each system exports only the explicitly permitted projection of its results.

![System topology](../diagrams/system_topology.svg)

The first bridge is **approved-file exchange**. A later local MCP facade wraps a curated subset of Patent-to-Pilot's existing HTTP service. The facade supplies purpose-aware projection, authentication/authority boundaries and capability contracts; it is not an unrestricted proxy. Long-running work stays owned by the originating job service.

## Component responsibilities

| Component | Owns | Does not own |
|---|---|---|
| Conductor GUI | Objective, visible workflow, evidence review and intervention | Provider credentials or oracle outcomes |
| Task state store | Observed inputs/results, obligations, graph, budgets and attempt IDs | Unqueried source truth |
| Planner/controller boundary | Proposed plan and next eligible action; interchangeable deterministic/LLM/learned policies | Scientific rule relaxation |
| Capability registry | Namespaces, schemas, preconditions, provider/version, cost hints and validated tasks | Proof that every online tool works |
| Execution worker | Calls, job references, retries, cancellations, receipts and recovery | Implicit replay of uncertain side effects |
| Scientific rules | Typed units/relations/identity/context and eligible result construction | An independent evaluation label |
| Patent bridge | Export/projection integrity, allowed purpose, source links and entity-link proposals | PTP TEST, raw corpus, native training or legal judgement |
| Independent evaluator | Held-out correctness, completeness, uncertainty and comparative statistics | Runtime hints or adaptive policy updates on final data |

## Stable boundaries

Use namespaced entities, tasks, receipts and artifacts. Example namespaces are `curaloop`, `ptp` and individual source providers. Store original identifiers alongside normalized identifiers and the transformation version. Do not equate patent family, publication, claim, compound mention, chemical structure and assay record.

Expose task-oriented capabilities through MCP while preserving backend-independent domain contracts. Existing Python/CLI/API calls may implement the same capability. Broad product extensibility is independent of the finite catalog used in the first experiment.

## Reliability and recovery

Plans are proposals until the active session permits execution. Each invocation has a request ID, idempotency key where supported, input digest, provider version and attempt record. A timeout after dispatch may be an unknown result, not a clean failure. Query the owned job before a retry; charge failures and uncertainty honestly. Results are immutable once bound to a receipt. Changed inputs or transformations create a new version.

Persist large artifacts outside conversational context and return bounded references. Only permitted relative artifact paths are accepted by file import; reject traversal, symlinks and unexpected files. Never include provider secrets in evidence or export bundles.

## Deployment stages

Initially keep existing local applications and configured loopback endpoints. A multi-user or remote deployment requires authenticated service access, per-user/session scope and isolated job/data storage. No network-wide binding, tunnel or AWS account is assumed or activated by this design.
