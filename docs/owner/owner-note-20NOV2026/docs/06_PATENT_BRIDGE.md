# Proposed Patent-to-Pilot evidence bridge

**Status:** design only; not implemented, deployed or exercised. This document grants no execution, download, spending or protected-data authorization.  
**Reference producer:** siriponsri/patent-to-pilot at cca33abba5572c773ee0754c3bef9e9493e63198.  
**Consumer:** the new general-purpose Conductor/CuraLoop system.  
**Initial scope:** read approved immutable result/evidence exports; retain independent repositories, releases and research ledgers.

## 1. Integration decision

Use Patent-to-Pilot’s existing dossier worker and source-integrity records as a specialized capability. Conductor supplies the common GUI, capability discovery, policy enforcement, orchestration and inspection. Patent-to-Pilot retains retrieval, native dossier generation, source-rights decisions and its research program. MCP is a possible interface; it does not establish scientific validity, publication rights, authorization or a deployed service. Existing HTTP/file seams permit a thin adapter without merging repositories. [B1–B6]

Start with owner-selected immutable JSON exports and provenance, not a filesystem crawler or live research endpoint. Add authenticated read access after purpose-specific export behavior is checked. Markdown is a presentation artifact, not canonical interchange.

## 2. Independent lifecycle and trust boundaries

- Version Conductor, Patent-to-Pilot and the bridge separately; record all three revisions. The producer SHA is an audit baseline, not a promise of compatibility with future commits.
- Pin each imported artifact’s actual producer commit and schema bytes. pyproject version 0.1.0, HTTP adapter version and mutable main are insufficient compatibility identifiers.
- Keep the consumer registry outside producer research/state directories. Import permitted immutable artifacts without editing producer history.
- Maintain configured approved artifact/job/version IDs. There is no existing general GET /jobs listing; do not invent one or enumerate private storage.
- Treat source text as untrusted data. Text cannot grant tools, widen rights/budgets or authorize follow-up retrieval.
- Never mount protected qrels, final16, private CF1, hidden outcomes, raw per-query results, checkpoints, model directories or credentials. If aggregate research reports are later approved, use a distinct report adapter retaining descriptive/inconclusive/NOT_RUN labels.

This preserves the producer’s evaluator/runtime boundary and the user’s separate CuraLoop constraints. [B1, B2]

## 3. Two interchange types

### A. Native local dossier

Use only when complete local use is permitted. Preserve original JSON, native DossierVersion schema and custom validation semantics. The source digest is canonical-JSON payload SHA-256. A bridge receipt must distinguish verified byte integrity, checked provenance and producer-reported validation.

JSON Schema validation alone cannot reproduce all Pydantic cross-reference/source checks. A future validator must pin or faithfully implement those pure checks with synthetic compatibility cases before declaring an import native-valid. Never regenerate IDs or drop fields to “repair” an invalid artifact. [B2, B3]

### B. Purpose-specific projection — recommended product boundary

Use a proposed, separately versioned envelope: conductor.patent-evidence-projection, contract_version 0.4.0-design. It wraps an approved product_display or redistribution projection. Existing external exports can filter payload/evidence while retaining original source hashes; they must not be mislabeled as a newly hash-validated native DossierVersion. [B3, B4]

| Required group | Fields and rule |
|---|---|
| Identity | bridge_schema_version, producer_repository/commit/schema_sha256, bridge_revision, artifact_kind, project_id, dossier_id/version/parent_version, run_id; optional producer_job_id. |
| Use boundary | export_purpose, intended audience/scope, data_class, rights-policy references/revisions, limitations and omissions/reasons. Deployment policy fixes purpose; a model cannot widen it. |
| Integrity | received_artifact_sha256 over received bytes; optional projection hash with named canonicalization; original source digest with original scheme. Never replace the original digest. |
| Provenance | source_id, URI/type, revision, source_date, jurisdiction, retrieval metadata where present, permitted field/locator and rights basis. |
| Evidence | Original ID/kind/statement/support basis/verification state; permitted source field/quote; producer-reported versus bridge-rechecked status. |
| Candidates | Raw/canonical patent IDs, optional sourced family, retrieval actions/scores, original association/disclosure reference. Mark supporting evidence unavailable if the view omits it. |
| Claim scope | Preserve validation_scope=source_integrity_only, system_inference/unresolved and not_independently_validated. |
| Completeness | Declared boundaries and omissions; pagination or size refusal must not masquerade as a complete dossier. |

This schema name is proposed, not an implemented producer contract. No real job/dossier ID or scientific outcome is invented.

An exact match stays an exact match. Accepted rationale, retrieval rank and disclosed product–patent association are not clinical, legal or scientific correctness judgments. Show missing support; do not supply model-generated substitute evidence. [B2, B5]

## 4. Minimal read-only capability surface

Names below are **proposed Conductor tools**, not implemented MCP tools. A future pinned MCP SDK/FastMCP can expose them while bridge code enforces policy/rights. Do not auto-export every upstream route.

| Proposed tool | Behavior / existing seam | Boundaries |
|---|---|---|
| patent_artifacts_list | List approved local artifact-manifest entries. | No upstream enumeration or filesystem search; return IDs/type/version/provenance/availability. |
| patent_dossier_get | Read a fixed version from an approved export; later adapt GET /jobs/{id}/export?format=json&version=N&purpose=… . | Policy fixes purpose; validate native versus projection type; no implicit latest. |
| patent_evidence_get | Select imported, permitted evidence/source fields by artifact/evidence ID. | No arbitrary URI/path dereference; do not proxy /source to external clients because it defaults to local research. |
| patent_history_get | Read approved lineage metadata; later adapt GET /jobs/{id}/history for an allowed job. | Authorized lineage only; content still requires fixed version/purpose. |
| patent_receipt_get | Return approved producer/run receipt plus distinct import-validation receipt. | Do not assume retrieval counts include separate generation; never expose hidden rows. |

The first implementation may be entirely file-backed. HTTP is optional; hosted MCP is unnecessary at this stage. Finite artifact-count/byte/evidence/page/time/rate bounds must be configured after examining permitted examples and before model-outcome comparisons. Oversize content returns a typed refusal or declared pagination, never silent evidence truncation.

Do not offer generic raw /result, /history/{version}, /generation or /source proxying: these can expose local-research content or generation material without the chosen projection. Keep ScoutSession distinct from dossier records; Scout family source_text needs a rights-aware projector first. [B3–B7]

![Projection integrity boundary](../diagrams/patent_projection_integrity.svg)

## 5. Mapping rules

| Producer concept | Consumer handling |
|---|---|
| SourceRecord/SourcePayload | Preserve identity/revision and original digest; transmitted-artifact digest is separate. |
| EvidenceItem | Preserve kind, verification_status, extraction_method, basis and locator. Add a bridge-check receipt without replacing the producer record. |
| PatentCandidate | Preserve retrieved_candidate/disclosed_link and supporting references; do not infer disclosed association from rank, company name or approval. |
| DossierVersion | Preserve version/parent/run/input identity; user editing is separate from integrity validation. |
| RunManifest/AcquisitionEvent | Preserve policy/config/data/corpus hashes, budgets, stop reason and engineering evidence level; retain failures. |
| generation.json | Preserve separately from retrieval manifest and verified source evidence. |
| Frontend recovery overlay | User-authored data only; import when requested, without promoting notes to source evidence. Backend exports may lack browser notes. |
| ScoutSession/TransferRationale | Optional later adapter; retain replay/live, rationale provenance, own/other-field lanes, system_inference and literal-match-not-semantic-support label. |
| Research status | Preserve closed, INCONCLUSIVE, NOT_RUN, designed, engineering-only and unverified-running distinctions. |

Scout text hashes and dossier canonical-JSON payload hashes use different schemes. Every digest needs a scheme tag. Changed bytes with the same dossier ID/version create an artifact conflict/new digest, not an overwrite. [B2, B5–B7]

## 6. Future bounded jobs reuse the existing API

Only after a reviewable implementation and explicit execution scope should job commands be added. Existing POST /jobs is the seam; arbitrary shell execution is unnecessary.

A future start request contains approved input_artifact_id, fixed workflow/policy ID, provider profile, immutable code/config hashes, idempotency key, deadline and resource/cost envelope. Resolve IDs to server-owned configuration. Reject arbitrary commands, paths, URLs, credentials, model/download flags and unsupported provider switches.

| Future command | Existing upstream operation | Additional requirement |
|---|---|---|
| patent_job_start | POST /jobs | Approved DossierInput and finite acquisition/resource limits; spend defaults zero; hidden sources excluded. |
| patent_job_status | GET /jobs/{id} | Caller/project-owned allowed job; observation time and actual state. |
| patent_job_result | Fixed-version allowed export | Committed identity, rights purpose and omissions. |
| patent_job_cancel | POST /jobs/{id}/cancel | Distinguish requested/acknowledged from immediate resource termination; preserve committed-result indication. |
| patent_job_resume | POST /jobs/{id}/resume | Disabled by default; new scope/policy check and attempt receipt because it performs work. |

The service enforces one worker and local configured providers, but acquisition-count caps are not a CPU/RAM/time envelope. Zero paid-provider cost is not zero compute. Do not claim hard-kill or wall-time guarantees the producer lacks. Product job commands must not control AM-7/B53 research jobs. [B3]

## 7. Implementation order and acceptance evidence

1. **Contract package:** native/projection schemas, approved-artifact manifest, compatibility matrix, purpose/field policy and failure codes. No live source acquisition.
2. **Synthetic read adapter:** future boundary cases for malformed schema, digest mismatch, ID collision, omitted disclosure evidence, disallowed purpose, unapproved version, oversize content and protected-material rejection. Verify inference labels and overlay separation. These are contract tests, not scientific experiments.
3. **Permitted existing export:** inspect one owner-selected already generated artifact without rerunning its job. Record checks that succeed and those unavailable. Consumer readability is distinct from research effectiveness.
4. **Optional authenticated HTTP reads:** allowlist producer/jobs/versions/routes; add identity/project authorization, network binding, rate/size limits and receipts. CORS is insufficient authorization.
5. **Optional jobs:** provide a concrete implementation, bounded resource plan and meaningful test evidence for one decision. Downloads, paid services, inference and protected TEST access are independent permissions; a read-bridge decision does not authorize them.

Stop on schema/digest mismatch, unknown rights, incompatible producer change, ambiguous identity or protected-artifact discovery. Keep originals intact and return the blocked reason. Do not weaken validation, switch models/benchmarks, retrieve hidden evidence or restart research to continue.

## 8. Remaining decisions/gaps

Choose intended audience/use purpose and permitted existing artifacts first. A file-backed reader needs no model or GPU. Service execution, hosted deployment, live Scout and job control are later choices. Source/model redistribution terms, LICENSE/README inconsistency, native/projection compatibility and Scout rights mapping remain concrete gaps. GitHub alone cannot establish local owner context or runtime health.

## Pinned primary references

[B1] [AGENTS.md](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/AGENTS.md); [HANDOFF.md](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/HANDOFF.md).  
[B2] [Native contracts](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/contracts.py); [DossierVersion schema](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/schemas/healthtech/DossierVersion.schema.json).  
[B3] [HTTP service/jobs/routes](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/http.py).  
[B4] [Export serializer](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/engine.py); [rights/projection](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/rights.py).  
[B5] [Provenance](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/provenance.py); [history/source view](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/history.py).  
[B6] [Browser adapters](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/frontend/healthtech-web/app/src/adapters.js); [recovery/export](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/frontend/healthtech-web/app/src/core/export.js).  
[B7] [Scout contracts](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/scout.py); [Scout service](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/src/patent_to_pilot/healthtech/scout_service.py).  
[B8] [Roadmap](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/docs/writing/RESEARCH-ROADMAP.md); [product gap receipt](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/docs/healthtech/product/P0-P2-GAP-AUDIT.md); [CLI](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/scripts/healthtech/serve_http.py).  
[B9] [LICENSE](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/LICENSE); [README](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/README.md); [metadata](https://github.com/siriponsri/patent-to-pilot/blob/cca33abba5572c773ee0754c3bef9e9493e63198/pyproject.toml).
