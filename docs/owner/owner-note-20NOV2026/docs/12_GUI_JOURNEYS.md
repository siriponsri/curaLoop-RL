# GUI journeys and information hierarchy

## Scientific investigation

The scientist creates a workspace, provides compound/target inputs and states the evidence question. Conductor shows the proposed capabilities, expected outputs and an estimated budget. After permitted execution begins, each node shows waiting/running/completed/incomplete/failed status. The evidence panel links conclusions to source records and shows unresolved obligations. The export includes the same supported result and provenance, not an expanded unverified narrative.

## Adding patent context

The user selects **Add patent context**, chooses an approved Patent-to-Pilot export or a later separately authorized new query, and sees a preview of the source version and allowed content. Conductor checks the projection envelope and displays permitted fields, source metadata and explicit omissions. It shows sections/spans only when the approved projection actually includes them. It may then propose compound/target links; missing text does not trigger automatic live retrieval. Ambiguous identities stay visible. The final dossier separates patent disclosures from assay measurements and computed properties.

A future live query displays its originating PTP job and status. It does not create a second independent computation when the user reopens the same result. PTP search/ranking settings remain owned by its service and recorded in the result provenance.

## Layout proposal

Use a left workspace/task navigation rail, a central workflow/evidence area and a contextual details panel. Keep task progress and remaining budget visible. Offer an evidence table for exact comparisons and cards for individual sources. Technical receipts and hashes belong in expandable details. Provide English technical terms with Thai explanations and consistent numeric formats.

## Interaction states

| State | User sees | Allowed continuation |
|---|---|---|
| Draft | Objective, inputs and missing required fields | Edit or clarify |
| Ready for review | Proposed plan, tool purposes, estimated resource envelope | Approve within an active work order or revise |
| Running | Current action, completed artifacts and remaining limits | Pause/cancel if supported; inspect evidence |
| Partial | Completed evidence, unmet requirements and reason | A specific permitted continuation or scoped final result |
| Unknown attempt | Dispatch fact and uncertain completion/cost | Inspect origin job; explicit recovery, never silent replay |
| Completed | Supported result, limitations, artifacts and original receipt | Reopen/export without new inference |
| Imported review copy | Read-only source projection and its scope | Inspect/link; create a separate version for edits |

## Visual acceptance later

Exercise actual EN/TH desktop and narrow-screen flows, keyboard navigation, error states, long compound/patent identifiers, cancellation, source links and export/reopen. Developer checks establish only the observed layouts and operations. External usability benefit remains NOT_EVALUATED until an appropriate study exists.
