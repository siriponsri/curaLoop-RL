# Solo Product v1: no-code user journey review

Date: 15 November 2026. Method: developer-run task walkthrough on the served
localhost application, API regressions and real-model acceptance. This is not
independent expert validation or an external-user usability study.

## Intended user and destination

A pharmaceutical researcher who understands compound libraries and numeric
filters, but does not program. The destination is a verified report from real
structures. The user should not need to edit Python, understand JSON, manage
containers, enter an SSH command or read a research ledger to finish this task.
Installation and preconfiguration are separate operator responsibilities.

The workflow is **Compound Library QC & Physicochemical Triage**. Real public
MoleculeNet HIV structure projections contain 50 or 1,200 rows. The additional
600-row NCATS Tox21 AhR projection is local acceptance material, not a public
sample. No scientific population or assay result was synthesized for this
workflow. Explicit technical faults are copies of real inputs.

## Journey and observed evidence

| User goal | Product behavior | Evidence and status |
|---|---|---|
| Open the product | Start-Solo-Product.cmd opens the localhost workflow; no automatic model start | Launcher API, stop/start and fresh-folder receipts; PASS for programmatic launcher path |
| Choose compounds | Named real samples or a bounded CSV upload; raw CSV is collapsed under Advanced | Actual browser walkthrough, final EN/TH screenshots; PASS |
| Understand the input | Source name, paper DOI, structures-only scope and verified versus edited identity | Source contract, real-input checks and browser; PASS |
| Set filters without AI | Plain numeric fields with units and short definitions of MW, LogP and TPSA | Actual RDKit runs and no-model fresh-folder/restart checks; PASS |
| Ask AI for filters | Explicit Start AI assistant, then an EN/TH filtering request; numbers stay local except the request/defaults sent to dr-train | Fixed real-model cases plus actual browser-v2 request; PASS |
| Review before computing | Three readable numeric limits and units; Approve & compute is explicit | Actual model-plan screenshot, API review tests and browser; PASS |
| Resolve an unclear request | Ask for explicit values or correct units; preserve the original response and create a linked request | Four real clarification cases and linked-job regression; PASS; linked-job UI submission was not separately exercised in the final browser session |
| Handle unsupported predictions | Refuse cure/clinical-safety requests, with no fabricated result | EN/TH scope cases, zero model calls in these cases; PASS |
| See results | Actual row accounting, searchable table, selected structure drawing, units and limits | Real HIV50 result: 50 valid, 30 within limits; searched HIV-ROW-00036 and changed its 2D drawing; PASS |
| Collect outputs | Readable report, compounds within limits, rejected rows/reasons and Download all results | Actual downloads plus checksum/tamper tests; PASS |
| Reopen work | Saved analyses are named by date/time and state; reopening does not infer again | Actual app restart, browser reopen and unchanged result; PASS |
| Recover interrupted execution | Mark interrupted work for review; retain unknown attempt; require explicit model start and resume | Live server-handle interruption and actual second model/tool attempt; PASS |
| Protect work | Download a workflow backup, choose Restore a backup, open a separate verified read-only copy | Actual UI download/upload/restore, identical saved result, zero restore model calls; PASS |
| Understand restored scope | Visible restored-copy banner; active execution disabled; workspace selector returns to active work | Final EN/TH screenshots and DOM checks; PASS |
| Stop safely | Stop AI assistant returns its owned evidence and closes its session; Stop-Solo-Product.cmd invokes guarded launcher shutdown | Actual browser stop, remote return/reread/cleanup and launcher shutdown; PASS for executed programmatic path |
| Find prior research | Collapsed Research archive; C Workspace retains original metadata/rights limitations | Final C Workspace EN/TH render and archive API tests; PASS |

## Changes made after the owner requested a no-code review

- Replaced an authored example population with named real molecular structures.
- Replaced JSON plan review with a readable list of limits and units.
- Made the input, filter choice and approval sequence explicit.
- Moved raw CSV and technical logs into progressive disclosure.
- Renamed execution choices and output links around the user's task.
- Added short scientific definitions without requiring programming knowledge.
- Added browser-based backup restoration into a new read-only copy.
- Added clear restored-workspace state and prevented execution in that copy.
- Removed irrelevant archive-recovery notices from the molecular workflow.
- Disabled stale AI readiness after a lost app connection; a refresh is explicit.
- Kept the real table scrollable and the scientific values static.
- Removed motion calls against missing elements; reduced-motion behavior remains.

## Visual and interaction observations

Final workflow and C Workspace browser logs contain zero console errors and
zero warnings. An earlier candidate recorded three missing animation-target
warnings and a 404 for an old cached archive selection; both were retained in
the intermediate receipts. The final primary workflow did not display that
irrelevant archive notice.

Thai mobile verification used a 390 by 844 viewport. Document scroll width was
384 pixels, with no horizontal page overflow, no unnamed buttons and no workflow
alerts. The restored real result still showed 50 input rows, 50 valid structures,
30 within limits and zero rejected rows. Raw CSV remained collapsed. The table
has its own bounded scroll region. English desktop verification used 1440 by
1000. These are observed layouts, not a claim of complete accessibility coverage.

## Product boundaries the user must see

- A compound within descriptor limits is not an active hit, a safe medicine or
  a clinically effective treatment.
- AI use requires the existing authorized dr-train profile, retained model and
  a free GPU. Numerical mode remains available without them.
- One active analysis, 2,000 rows, 1 MiB CSV and 32 saved analyses per workspace.
- A default AI session stops after 15 minutes or 24 attempts, with a 30
  CPU-minute bound. An in-flight response may delay cancellation.
- Browser restore accepts a backup up to 32 MiB and opens a read-only copy.
  Advanced full restoration into a new active data folder uses the operator
  launcher. Backups contain workflow inputs/outputs, not model weights, SSH
  credentials or the whole research repository.
- External team connectors, collaboration, hosted accounts, wet-lab control and
  measured customer benefit are not implemented or established here.

## Assessment

**PASS for the bounded, preconfigured solo no-code workflow.** The critical path
can be completed through choices, fields and buttons. Technical details remain
available for audit without becoming prerequisites. This does not establish
that first-time external users can complete it unaided, or that installation and
remote infrastructure management are no-code. Those claims were not tested.

Evidence: [final gallery](../evidence/solo-product-20261115-v1/screens/),
[58 product/archive checks](../evidence/solo-product-20261115-v1/final-product-and-archive-v1-checks.json),
[24 fixed real-model cases](../evidence/solo-product-20261115-v1/real-acceptance-v1-summary.json),
[running interruption](../evidence/solo-product-20261115-v1/live-interruption-v2.json),
[owner quickstart](SOLO_PRODUCT_QUICKSTART_EN_TH.md).
