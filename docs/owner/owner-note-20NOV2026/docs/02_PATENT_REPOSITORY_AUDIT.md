# Patent-to-Pilot repository audit for Conductor/CuraLoop

**Status:** read-only design evidence; no bridge implemented or runtime accessed.  
**Audit date:** 20 November 2026.  
**Repository:** https://github.com/siriponsri/patent-to-pilot  
**Default branch:** main.  
**Pinned commit:** cca33abba5572c773ee0754c3bef9e9493e63198.  
**Commit time:** 2026-11-20T12:13:43Z.  
**Tree:** c9b9b9ff04bdf90ea4c655f50e0131483fd86925.  
The default-branch SHA was unchanged when checked again after the reads.

## 1. Recommendation and audit boundary

Integrate Patent-to-Pilot as an independently released evidence/dossier worker through an explicitly versioned, initially read-only bridge. Its local HTTP jobs, version history, source inspection and JSON/Markdown exports already exist. A new universal runtime or patent-retrieval implementation is unnecessary for the first integration. Keep Conductor general-purpose; this is one specialized worker with its own scientific, licensing and operational boundaries. [S4, S6–S10]

The GitHub connector was used explicitly. Root AGENTS.md and HANDOFF.md were read first, followed by MASTER-PLAN.md, INDEX-PLAN.md, CLAUDE.md, the shared-memory index and routed current plans/status, before code inspection. Public document/code/schema files were fetched at the pinned commit. No raw heldout rows, private CF1/final16 material, model/data blobs, credentials, live job logs or untracked owner files were fetched. No tests, model inference, job commands, SSH, installations, remote writes or experiments were performed. Recorded outcomes below are repository reports, not fresh measurements. GitHub cannot reveal an uncommitted local working tree or the latest untracked owner decisions. [S1–S5]

## 2. State that must survive integration

HANDOFF contains accumulated history. Later 20 November checkpoints supersede earlier “idle”, “NOT_RUN” and “nothing on real data” lines for the same workstream. The current roadmap separates IS2/B53, journal P1–P3, and Solution Scout. This integration must not change their paper targets, experiment decisions or data access. [S2–S4]

| Workstream | State recorded at the pinned snapshot | Integration consequence |
|---|---|---|
| Historical P1-DAPFAM | Closed; H1 INCONCLUSIVE; H2/H3 were not tested after the gate closed. | Preserve the conclusion; do not reopen its protected test or use already exposed outcomes to select new methods. |
| P1 BridgeRet fine-tuning grid | Completed on DEV; all five configurations underperformed the reported zero-shot Qwen3 and PatEmbed comparators. Full-TRAIN S* was NOT_RUN after the owner chose to rethink P1. | Do not describe fine-tuning as a validated improvement or automatically continue the old training plan. |
| AM-7/AM-7.1 | Amendments frozen. Latest checkpoint reports detached stage2a-v2 running, with sensitivity chained afterward; no new-system result recorded in that checkpoint. | Report “repo-reported running/queued; live state unverified”. This audit neither polled nor resumed jobs. |
| P1/P2/P3 protected TEST | Recorded as unopened for the current BridgeRet program. | No TEST reader, raw rows, hidden oracle or per-query export enters the bridge. |
| P2 CEDS | Harness/arms engineering-tested with doubles; real retrieval evidence not established by that receipt. | Do not describe this as measured production research performance. |
| P3 EG-SHE | Design-stage in the current roadmap. | A future experimental component, not an implemented adaptive product capability. |
| Product/Solution Scout | Local TH/EN prototype; P0 scenario report records 41 pass/1 expected failure. Several helpers remain unwired into API/UI. | Reuse existing boundaries while retaining known incompleteness. Counts are historical receipts, not a current-head rerun. |

Sources: current checkpoint [S2], roadmap [S4], aggregate rethink [S5], product gap audit [S11]. The product audit also records eight pre-existing research-test failures in its full-suite receipt; this audit does not claim the repository is wholly green.

CuraLoop’s separately stated “Product v1 complete / old accounts closed / AgentRD complete / new external benchmark NOT_RUN” is not the state of the entire Patent-to-Pilot repository. Keep those ledgers separate.

## 3. Existing integration surfaces

| Boundary | Exact location | Implemented behavior |
|---|---|---|
| Local service/entry point | src/patent_to_pilot/healthtech/http.py; scripts/healthtech/serve_http.py | Durable local job records, one worker, idempotent submissions, status, cancellation/resume and artifact/history methods. Default CLI address 127.0.0.1:8787. |
| Native dossier records | src/patent_to_pilot/healthtech/contracts.py and engine.py; schemas/healthtech/ | Pydantic contracts and checked-in JSON schemas for DossierInput, DossierVersion, EvidenceItem, PatentCandidate, RunManifest and related records. |
| Evidence integrity | src/patent_to_pilot/healthtech/provenance.py | Exact source identity/revision/hash/date/jurisdiction, literal span or structured value checks. |
| Rights/export | src/patent_to_pilot/healthtech/rights.py and engine.py | Explicit local_research, product_display and redistribution purposes; policy enforcement and external field/evidence projection. |
| History | src/patent_to_pilot/healthtech/history.py | Contiguous versions, optimistic parent-version check for edits, source inspection and history manifest. |
| Browser client | frontend/healthtech-web/app/src/adapters.js | Actual HealthTech and Scout HTTP clients with loopback URL validation. |
| Browser recovery | frontend/healthtech-web/app/src/core/export.js | p2p-healthtech-ux-recovery formatVersion 1; dossier, source-dossier hash, manifest/events and separate user overlay. |
| Solution Scout | src/patent_to_pilot/healthtech/scout.py and scout_service.py | Distinct ScoutSession/TransferRationale contracts, replay or configured live search, family source views and usage receipts. |
| Provider seam | src/patent_to_pilot/healthtech/api.py | Dry-run/mock request seam rejecting live mode. This is not the complete HTTP service or proof that all other provider code is disabled. |

Source details: [S6–S10, S12–S16].

### Existing HTTP methods

Read paths include GET /healthz, /providers, /jobs/{id}, /jobs/{id}/history, /jobs/{id}/history/{version}, /jobs/{id}/result, /jobs/{id}/generation, /jobs/{id}/source/{source_id}, and /jobs/{id}/export. Export accepts format=json|markdown, language=en|th|auto, version and purpose. There is no general GET /jobs listing in the inspected router. [S6]

Mutating methods already include POST /jobs, /jobs/{id}/cancel, /jobs/{id}/resume and /jobs/{id}/history/{version}/edits. Submission accepts a DossierInput, a supported server-configured local provider and an idempotency key; it is not an arbitrary-command runner. Paid dispatch is blocked in this local job seam. Cancel is cooperative: retrieval/generation can finish before a result is withheld or preserved after commit. “Cancel requested” is not proof of immediate resource termination. [S6]

Scout exposes GET /scout/info (or /scout/replay), /scout-sessions/{id}, /scout-sessions/{id}/receipt, and /scout-sessions/{id}/families/{family_id}. Session creation, rationale materialization and decisions use POST. These are distinct from dossier jobs. [S6, S14]

No native MCP server or OpenAPI route specification was found in the inspected entry points, dependency manifest and filename inventory. This is a bounded finding, not exhaustive proof of absence. MCP-named audit files about other services do not establish an implemented Patent-to-Pilot MCP server.

## 4. Semantics to preserve exactly

DossierVersion fixes validation_scope to source_integrity_only. Evidence kinds distinguish source_fact, patent_disclosure, reported_experiment, regulatory_record, trial_record, system_inference and unresolved. Verification states include exact_span_checked, field_value_checked and not_independently_validated. Exact provenance checks do not establish entailment, clinical suitability, patent validity, approval, freedom to operate or investment merit. [S1, S7, S9]

PatentCandidate preserves raw/canonical document identifiers, source revision, retrieval-action IDs, optional sourced family IDs, and retrieved_candidate versus disclosed_link. The latter requires independent disclosure evidence. Kind codes, leading zeros, jurisdiction and family provenance must survive mapping; reviewer acceptance or retrieval score cannot silently create a disclosed link. [S7]

SourcePayload hashes the repository’s canonical-JSON payload representation, including a string payload’s JSON representation. That differs from hashing raw downloaded bytes. Scout family source_sha256 hashes source_text UTF-8 bytes. Carry the hash scheme with every digest. [S7, S14]

RunManifest’s zero provider calls and model=not_used describe its offline retrieval contract. A local-generation job can separately attach generation.json and generation metadata. Preserve both receipts; do not infer “no LLM used” from the retrieval manifest alone. [S6, S7]

## 5. Material hazards

1. **External-use purpose:** result/history/source methods expose local_research views; source has no HTTP purpose parameter. Do not proxy them blindly. Select rights-reviewed export purpose and allowed fields per deployment. [S6, S8–S10]
2. **Projection versus native schema:** external serialize_dossier can remove payload fields/evidence while retaining original source hashes. When this happens it need not satisfy native SourcePayload hash validation or disclosure-reference closure. This is an inference from code, not a runtime observation. Use a separate projection envelope, preserve original digests/omissions and separately hash transmitted bytes. [S7, S8]
3. **Local service versus authorization:** frontend validation and CLI defaults are local, but --host/create_server accept a supplied host; the inspected handler has no authentication/tenant checks. CORS does not authorize native clients. Network exposure requires identity/project authorization and resource limits first. [S6, S12, S13]
4. **Scout rights:** family GET returns source_text/data_class without the dossier SourceRights projection. Public classification alone does not establish redistribution rights. Exclude this route until purpose-specific projection exists. [S14]
5. **Model/product terms:** the roadmap requires a commercially usable product stack, while the live Scout CLI names PatEmbed-large. Reconcile the actual model/card/version terms with the intended deployment before reusing that optional path. No new model was downloaded or licensed here. [S4, S12]
6. **Incomplete product behavior:** the recorded cutoff-change behavior rejects the whole input; family/date/conflict/withdrawal helpers and typed reviewer decisions are not fully wired. Preserve browser overlay separately from backend evidence. Wrapping these functions does not close the gaps. [S11, S16]
7. **License documentation conflict:** root LICENSE contains Apache License 2.0, while README states no repository-wide license is declared. Record the file and flag README for maintainer reconciliation. Neither grants rights to third-party models, data or papers. [S17]

## 6. Ready next action

Review the read-only bridge contract against synthetic or explicitly approved existing export artifacts. Pin producer commit/schema hashes, distinguish native dossiers from rights projections and keep research outputs outside the product adapter. Later implementation can add boundary tests and an authenticated read adapter. Job creation, live retrieval, model loading and protected-evidence access require their own concrete scope. Do not restart existing jobs to make integration convenient.

## Pinned primary-source index

Full blob SHAs, honest read depths and connector log are in the accompanying audit provenance.

[S1] [Root instructions](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/AGENTS.md).  
[S2] [Checkpoints](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/HANDOFF.md).  
[S3] [Current program/routing](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/MASTER-PLAN.md).  
[S4] [Roadmap](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/docs/writing/RESEARCH-ROADMAP.md).  
[S5] [Aggregate negative-result review](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/docs/healthtech/research/paper1-bridgeret/P1-RETHINK-20261120.md).  
[S6] [HTTP service/routes](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/http.py).  
[S7] [Dossier/evidence contracts](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/contracts.py).  
[S8] [Input and exports](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/engine.py).  
[S9] [Integrity checks](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/provenance.py).  
[S10] [Rights](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/rights.py); [history/source view](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/history.py).  
[S11] [Recorded gaps/test receipt](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/docs/healthtech/product/P0-P2-GAP-AUDIT.md).  
[S12] [CLI](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/scripts/healthtech/serve_http.py).  
[S13] [Browser adapters](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/frontend/healthtech-web/app/src/adapters.js).  
[S14] [Scout service](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/scout_service.py); [Scout contracts](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/scout.py).  
[S15] [Dry-run/mock seam](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/api.py); [dependencies](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/pyproject.toml); [schema exporter](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/scripts/healthtech/export_schemas.py).  
[S16] [Browser recovery/export](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/frontend/healthtech-web/app/src/core/export.js).  
[S17] [LICENSE](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/LICENSE); [README](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/README.md).
