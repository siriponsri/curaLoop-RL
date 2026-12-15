# Implementation backlog and reviewable milestones

**Design proposal only.** The current deliverable creates documents, illustrative contracts and an offline package checker. It does not change either application. The paths below are candidate additions to reconcile with the actual local tree before implementation.

## One implementation route

| Order | Proposed change | Existing seam to inspect first | Reviewable output and acceptance |
|---|---|---|---|
| 0 | Add the planning package under an unused versioned docs directory | Latest root AGENTS/HANDOFF, working-tree diff, engineering memory | A change inventory, source-pin comparison and explicit state map; no old goal restart |
| 1 | Introduce pure domain contracts under a new Conductor namespace | Existing local-agent evidence ledger and hash-pinned legacy validation | Versioned schemas, explicit migrations and synthetic conformance cases; no old validator-byte edit |
| 2 | Add a capability registry with an explicit enabled subset | Existing `mcp_v1.py`, `mcp_v2.py`, portfolio tools and API route inventories | Typed descriptors, provider/version identity, capability-level limits and disabled-by-default entries |
| 3 | Implement local task/plan/attempt state and deterministic scheduler | Existing product workflow, job cancel/resume and artifact services | Restart-safe state transitions, unknown-after-dispatch handling, honest call/cost receipts |
| 4 | Add bounded source adapters and source-based scientific rendering | Existing RDKit checks; official ChEMBL schema after acquisition approval | Release/response pinning, complete page accounting, typed activity interpretation; independent oracle stays separate |
| 5 | Add one read-only file bridge for approved PTP projections | PTP contracts, `serialize_dossier`, source-rights projection and exact-version export | Received-byte integrity, purpose/field checks, original digest state, omissions and ambiguous-identity display |
| 6 | Add the GUI work area and evidence inspection | Existing desktop workflow and recovery UI | Plan, progress, constraints, permitted evidence, incomplete obligations and export/reopen journeys |
| 7 | Implement one research harness after separate authority | New frozen source frame and contract; not old AgentRD/private studies | Matched D0/D1/B0/I0/R0/Rblind/L0 runners; separate oracle; reproducible seeds and resource accounting |
| 8 | Optional local MCP facade for approved existing PTP exports | Existing HTTP exact-version export and approved lineage metadata | Authentication/identity boundary, allowlisted owned jobs/versions, finite response limits and parity with file adapter |
| 9 | Future new PTP search/jobs | Existing POST jobs/Scout lifecycle; source-rights and provider configuration | New bounded execution authority, idempotency/recovery/cancel evidence; never AM-7 research-job control |

Steps are not time estimates or promises that runtime code already exists. Each branch should produce a small reviewable diff and observed acceptance evidence. A runtime prerequisite that is absent is reported; it does not trigger an automatic download, external account, model switch or benchmark change.

## Candidate module layout

Keep the consumer additions under an additive namespace such as `src/curaloop_rd/conductor_v4/`: `contracts`, `registry`, `policy`, `execution`, `evidence`, `bridges/patent_to_pilot`, and `ui_presenters`. Prefer the existing job/artifact service where its behavior fits. Do not create a second competing state machine merely to match this document.

Keep study-specific code outside the production policy boundary, for example a separate `research/conductor_v4/` harness with private evaluator access controlled by role. The final naming must follow the actual repository conventions. No new production import may load evaluator labels, hidden source truth or training-only reward code.

The producer may need a small additive export/projection extension to carry omitted fields only where rights permit. That belongs in a separately reviewed Patent-to-Pilot change. Consumer-side reconstruction of omitted text is not a substitute. Existing native source hashes and validation behavior remain unchanged.

## Definition of done by release

**Design package:** coherent source audits, contracts/examples, one research protocol, resource arithmetic, unresolved decisions and new-session handoff. Static checks establish only this scope.

**First product slice:** one actual source-to-evidence workflow and one approved-file import can be opened, inspected and reopened; original/projection integrity and omissions remain correct; no unsupported scientific promotion; relevant failure/recovery cases pass in the real app. The slice may use a deterministic controller.

**Main-study readiness:** complete source support, eligibility/dependency graph, exact retained runtime, independent oracle checks, meaningful sequential decisions and a measured resource forecast. Freeze or stop after one calibration phase and at most two engineering correction cycles.

**Main-study completion:** all planned dispositions and costs are accounted for, final outputs remain unchanged, statistics are derived from the fixed analysis unit, negative evidence is preserved, and the owner receives a results package before any manuscript.

**Future live bridge:** separately demonstrate purpose-safe authenticated access, origin-owned jobs, bounded requests, idempotency, cancellation/resume semantics and no protected-state exposure. A successful file import cannot be relabeled as a tested network integration.
