# End-to-end product scenario and future pilot brief

**Proposed user journey.** No source retrieval, biological experiment, pilot, live bridge or scientific claim was executed for this example. It describes how the broad product can grow while the first empirical study remains bounded.

## User objective

“Review this compound–target shortlist, tell me which statements are supported by the available evidence, add relevant context from my approved patent dossier, and prepare the unresolved questions for a possible next pilot.”

The GUI turns this into visible outputs: a scientific evidence inventory, assay-specific descriptive summaries, an optional patent context view, explicit gaps, a resource receipt and a draft decision brief. It does not promise a successful molecule, a clinically useful therapy, a patent right or a funded pilot.

## One continuous workspace

| User step | Conductor behavior | Boundary or visible limitation |
|---|---|---|
| Provide shortlist and target | Resolve exact identifiers, intended use and required outputs; show a plan and proposed budget | Ambiguous structures/targets stay unresolved; no salt/stereoisomer collapse hidden in a lookup |
| Authorize a bounded scientific workflow in a future session | Acquire the declared source scope through typed capabilities; show progress and unfinished obligations | Tool limits, failures and incomplete pagination are visible; current package grants no such execution authority |
| Inspect evidence | Show source records, unit/relation interpretation, assay groups, exclusions and exact-value summaries | A source-faithful summary does not validate the original experiment or establish clinical efficacy |
| Add approved PTP artifact | Read one immutable authorized projection, preserve source/dossier versions and explicit omissions | Existing approved content only; no new search or corpus scan |
| Link entities and assertions | Suggest exact/transformed/ambiguous associations with evidence; retain patent section and native evidence kind | Mention/retrieval rank does not establish disclosed association or measured activity; omitted supporting text remains unavailable |
| Review combined dossier | Keep measured source records, computational properties, patent statements, inferences and owner notes distinguishable | Conflicts are shown without a language model inventing a reconciliation |
| Prepare a future pilot decision | Draft a bounded verification question, required evidence and readiness gaps from the reviewed dossier | This is a planning artifact, not permission to run an assay, legal clearance or a second confirmatory study |
| Export and reopen | Preserve artifacts, selected versions, provenance, omissions, attempted costs and unresolved states | Reopening a result does not resubmit its job; uncertain dispatch must be reconciled with the origin service |

## Proposed pilot brief contents

A later pilot brief can contain the objective/hypothesis, intended beneficiary or scientific decision, source-supported statements and their evidence IDs, unresolved identity/assay/translation questions, the smallest additional validation needed, success/failure criteria, required capabilities/data, practical constraints, owners, estimated resources and explicit approval state. It must distinguish factual source statements from proposed next actions.

For the drug-discovery vertical, a valid brief might say that a source-scoped measurement summary is available but its transfer to a different assay context remains untested. It can propose that the owner decide whether further validation is worthwhile. It must not convert a patent mention or a computed property into a claim of efficacy. The system can later support other scientific/technology verticals through new task contracts; those capabilities require their own validation.

This brief is a **future artifact concept**. No `PilotBrief` production schema, pilot execution engine or validated decision-quality claim is delivered in contract version `0.4.0-design`. A later design revision should add the contract after actual consumer needs and producer fields are reconciled. The existing ten contracts support the initial evidence exchange; they do not silently authorize the remaining workflow.

## Why the bridge can add value

The design gives the user a single place to inspect the connection between a scientific question, permitted tool observations, patent context and a proposed next step. Independent services retain their specialized models and state. Evidence is linked at its actual granularity, which allows a future reviewer to identify whether a decision rests on a measured record, a source field, an inference or missing support.

That is the intended product benefit. Real productivity, decision quality, domain coverage and trust benefits remain `NOT_EVALUATED` until measured. The main RL study evaluates the narrower source-acquisition question and cannot supply these broader claims by itself.
