# Shared contracts and invariants

The JSON Schemas in `schemas/` specify proposed wire shapes. Cross-field checks in `tools/validate_package.py` cover the included illustrative examples and selected boundary failures. Runtime adapters, authentication, scientific oracles and real integration remain NOT_RUN.

## Contract families

| Contract | Purpose |
|---|---|
| Capability descriptor | Describe a permitted, versioned operation independently of backend transport |
| Task request | State objective, intended use, inputs and a proposed/active budget reference |
| Workflow plan | Name actions and dependencies before execution |
| Evidence item | Preserve evidence kind, source locator, entities, qualification and provenance |
| Artifact reference | Bind bounded file identity and content hash |
| Patent projection | Transfer a filtered result with original provenance plus separate projection integrity |
| Entity link | Record exact, transformed, ambiguous or absent cross-source identity links |
| Run receipt | Record actual attempts, dispositions, costs and produced artifact identities |
| Budget envelope | Separate proposed ceilings from active authority and actual consumption |
| Handoff manifest | Identify source release, intended recipient/purpose and permitted exported files |

## Mandatory semantics

1. An export's permitted use is checked for the actual recipient purpose. Public availability and read-only access do not grant every reuse right.
2. Original native/source hashes and the exported projection hash have different meanings. Require a named hash scheme: Patent-to-Pilot native source digests identify canonical JSON payloads, while Scout text digests identify UTF-8 text bytes. Check a received artifact against its file-byte digest. If the permitted original payload is absent, retain its original digest as producer_reported or not_rechecked; it cannot be independently verified from a filtered projection. Never pass that projection through a native round-trip validator as if unchanged.
3. A matching cryptographic digest supports identity of the representation named by its scheme, subject to the trusted expected digest and collision assumptions. A canonical JSON digest is not a digest of the original file bytes. None of these hashes proves author authenticity, biological truth, patent scope or effectiveness.
4. Preserve section role: abstract, description, example, assay table and patent claim text remain distinct.
5. A chemical mention does not become an exact structure automatically. Preserve original structure form, stereochemistry, salt/parent transformations and ambiguous/Markush status.
6. A compound link does not establish a compound-target activity. Target identity, organism, assay endpoint, relation, value/unit and experimental context require their own evidence.
7. Similarity/retrieval scores and model confidence are not calibrated scientific confidence or legal clearance.
8. A result released by the runtime gate still requires independent research scoring. The evaluator is not implemented by importing the same rule functions under test.
9. Every retried/failed/unknown action has an attempt and cost disposition. A remote job remains owned by its origin service; Conductor stores a reference, not a duplicate job.
10. Workflow dependencies are acyclic, references resolve, IDs are namespaced, budgets are nonnegative and planned actions cannot execute under a PROPOSED budget.
11. Unknown schema/policy versions are rejected or quarantined for review, never silently normalized into a familiar version.
12. Production exports contain no final/test answers, private rows, credentials or training-evaluator state. Release manifests carry role/exposure metadata and an explicit allowed-field policy.

## Compatibility policy

Version all new contracts as `0.4.0-design`. This signals a design proposal, not compatibility with either existing native schema. Adapt at the boundary. Retain the producer's original schema/version and transformation version. A later implemented release must use a new explicit version and migration evidence.

## Illustrative data

Example files use synthetic identifiers and explanatory text solely to validate shape and linkage. They are not scientific observations, patent statements, source exports or experimental tasks. They must be excluded from any empirical outcome or training population.

## Original producer semantics

The projection contract carries a typed producer/source block: schema digest and bridge revision, project/dossier/parent/job identities, source URI/type/revision/date/jurisdiction and permitted locator/rights basis. It retains native evidence semantics separately from the consumer display kind. Native `source_fact`, `patent_disclosure`, `reported_experiment`, `regulatory_record`, `trial_record`, `system_inference` and `unresolved` labels are not collapsed into a generic verified fact. Inference and unresolved entries preserve `not_independently_validated`.

Original statement/support fields may be null only with an explicit omission record where policy removes them. All envelope metadata and original semantic fields remain subject to purpose/field policy; a schema field is not a grant to disclose it. Preserve retrieved-candidate versus disclosed-link association and its supporting references; omitted supporting evidence stays visibly unavailable.

The illustrative producer schema digest identifies an authored fixture descriptor, explicitly not an upstream producer schema digest. Production import must pin the actual permitted producer schema bytes and bridge revision. This package supplies no actual native dossier and therefore asserts no native round-trip compatibility.
