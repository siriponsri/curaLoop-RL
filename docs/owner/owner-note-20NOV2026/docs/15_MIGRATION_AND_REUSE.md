# Integration into the working repositories

## Safe starting point

Read current local instructions/status and run only permitted read-only Git inspection. Preserve uncommitted files. Place this package in a new proposal directory. Prepare a scoped documentation diff rather than replacing root GOAL/PLAN/HANDOFF automatically. The public snapshots do not reveal local changes.

## Proposed code placement after implementation authorization

| Repository | Additive area | Reuse boundary |
|---|---|---|
| CuraLoop-RL | New Conductor capability/client/state modules and API/UI additions | Existing model provider, deterministic workers, evidence and recovery patterns |
| CuraLoop-RL | New contract-version serializers/validators | Preserve old whole-file-hashed validators byte for byte |
| patent-to-pilot | Purpose-aware export projection and later curated MCP facade | Existing native job service, dossier builder and source-span checks |
| Both | Small contract conformance fixtures and compatibility manifest | Independent release/version/rollback; no shared research ledger |

The names in this package are proposed module boundaries, not claims that these directories or routes already exist. Refer to the repository audits for actual implemented paths.

## Migration order

1. Reconcile local status and confirm that no protected or active work will be touched.
2. Freeze the first bridge's allowed purpose, fields and source/release manifest.
3. Implement new projection validation without round-tripping through the native PTP dossier validator.
4. Add read-only import/display/link review in Conductor.
5. Demonstrate failure, ambiguous identity, stale version, tampered artifact and duplicate import behavior.
6. Only in a later approved scope, wrap named live queries/jobs with actual authority and budget checks.

Do not merge the repositories, rewrite existing corpus storage, move model weights, share databases or expose raw research paths merely to create the first integration. Independent services with portable evidence give a concrete first deliverable and keep rollback local to the new modules.

## Rollback

Disable the new connector/catalog entry and retain imported immutable copies and receipts. Restore only the new active configuration to its prior version. Do not roll back frozen scientific ledgers or delete external jobs. Schema incompatibility should disable an adapter and surface an actionable message, not trigger silent migration.
