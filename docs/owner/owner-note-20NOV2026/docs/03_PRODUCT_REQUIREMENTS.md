# Product requirements

## Primary user and use

One scientist operates a local-first bilingual workspace. They can provide an objective, public compound/target identifiers or permitted documents, inspect a proposed workflow, and obtain a source-grounded dossier with useful artifacts. Future team use is a separate deployment milestone; no existing multi-user/AWS installation is assumed.

## User journeys

| Journey | Observable user outcome | Evidence required before claiming completion |
|---|---|---|
| Scientific evidence | Resolve inputs, gather activity/assay context, inspect supported findings and gaps | Actual source/tool receipts and independently checked task result |
| Patent context | Import an approved PTP export, inspect permitted fields/metadata and explicit omissions, review entity links | Projection rights/integrity checks; source spans only when included and permitted; no legal conclusion |
| Compound QC | Reuse deterministic descriptor/structure workflow | Current actual RDKit outputs and row accounting |
| Saved work | Reopen a dossier and its original artifacts | No implicit inference; same source/version/result binding |
| Interrupted work | Inspect an incomplete action, choose a permitted continuation and retain prior attempts | Owned job identity, idempotency/recovery proof and honest unknown costs |
| Add a tool | Register an adapter and see supported operations/status | Connectivity distinct from task-level validation; credentials remain backend-side |

## Required GUI areas

1. **Workspace:** objective, inputs, constraints and current task state.
2. **Workflow:** proposed and executed nodes, dependencies, status and editable parameters where safe.
3. **Connections:** capability purpose, connection health, permitted use and task-validation status.
4. **Evidence:** source cards, assay context, permitted patent fields/sections with omissions, uncertainties and links between entities.
5. **Artifacts:** structures, tables, reports and versioned exports.
6. **Activity and budget:** completed/pending/failed calls, remaining limits, pause/cancel/resume and owner review.

Keep transport names, schema hashes and implementation diagnostics in expandable details. The main view should show the scientific question, what was found, what remains uncertain and what action is proposed.

## Acceptance principles

- A fluent answer cannot override an incomplete source response or failed scientific rule.
- An unsupported request receives a scoped explanation and a useful permitted continuation.
- Patent text, measured activity, predicted properties and hypotheses have visibly different evidence labels.
- A source-integrity check is displayed as source integrity; it is not relabelled validated efficacy or legal clearance.
- Each connection reports discoverable/runnable/task-validated separately.
- Reopening old results does not spend a new model budget.
- English and Thai translations preserve technical values and qualifications.

## Product modes

**Review mode** reads approved stored artifacts. **Interactive mode** performs actions inside an active bounded owner session. **Research mode** uses a pinned tool snapshot, frozen competitors and isolated outcomes. A mode switch does not transfer credentials, budget or outcome access automatically.

Browser automation is an optional adapter for services that require it. The core scientific contribution concerns workflow decisions; screenshot/mouse control is not required for the first study.
