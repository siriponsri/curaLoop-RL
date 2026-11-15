# Solo Product v1: final owner report

Date: 15 November 2026. Base: main at
`b19f295d6240498b0080f3366232a2638ef20797`.

## Decision

**SOLO_V1_READY for the bounded, preconfigured, single-owner Windows workflow.**
The core journey is operable without writing code. A real local application,
real model responses, actual RDKit calculations, saved work, cancellation,
interrupted-job recovery, verified exports, backup/restoration and owner
documentation were delivered. Publication, external-user value and clinical
readiness are not established by this engineering release.

This report is frozen before Git delivery. The final delivered commit and
verified origin/main SHA are recorded separately in the local Git receipt and
the owner delivery message, avoiding a self-referential commit hash.

## The product and the data

The workflow is **Compound Library QC & Physicochemical Triage**:

1. Choose a real compound sample or an IDs/SMILES CSV.
2. Set numeric limits directly, or explicitly ask the bounded AI assistant.
3. Review readable limits and units; explicitly approve computation.
4. Run actual local RDKit calculations and deterministic filters.
5. Inspect row accounting and 2D structures; download the verified report/files.
6. Reopen saved work, back it up or restore a separate verified copy.

Primary source: **MoleculeNet HIV / NCI DTP AIDS Antiviral Screen**. The product
projects only compound identifiers and canonical structures from an existing
outcome-blind 1,200-row historical subset; its fixed 50-row prefix is the quick
sample. These are not official leaderboard splits. Dataset attribution and the
TDC CC BY 4.0 statement are included with the exact public files.

Additional acceptance source: **NCATS Tox21 Challenge 2014 AhR / PubChem AID
743122**, 600 already-exposed development structures. That projection remains
local-only. Existing local-use review does not establish raw redistribution or
commercial clearance. No assay labels were used in the new workflow. Scientific
populations, assay values and efficacy were not synthesized; technical-fault
tests are explicitly altered copies of real inputs.

| Source and limits | Real input | Valid | Rejected | Within limits |
|---|---:|---:|---:|---:|
| HIV, MW 500 / LogP 5 / TPSA 140 | 1,200 | 1,200 | 0 | 873 |
| HIV, MW 450 / LogP 4 / TPSA 110 | 1,200 | 1,200 | 0 | 641 |
| HIV50, MW 350 / LogP 3 / TPSA 90 | 50 | 50 | 0 | 22 |
| HIV50, MW 600 / LogP 6 / TPSA 150 | 50 | 50 | 0 | 33 |
| Tox21 AhR, MW 400 / LogP 3.5 / TPSA 100 | 600 | 600 | 0 | 347 |
| HIV50 technical copy, first ID blank, default limits | 50 | 49 | 1 | 30 |

MW is g/mol, LogP is dimensionless and TPSA is square angstroms. These counts
mean passing descriptor filters, not biological hits, safety or efficacy.

## Evidence delivered

| Milestone | Actual result | Status |
|---|---|---|
| Baseline and contract | Existing 22 selected checks; real-source hashes; frozen 24-case matrix and descriptor oracles; real complete-request calibration | PASS |
| Runtime controls | Actual CPU and wall probes terminated their owned containers; bounded retained-model lifecycle separated from expired research ledgers | PASS |
| Product completion | Explicit plan review/clarification; real RDKit and structures; saved jobs; source-aware reports; safe cancellation and versioned artifact checks | PASS |
| Fixed model acceptance | 24/24 cases, including all 12 actionable paired EN/TH cases; 20 actual model attempts in this matrix | PASS |
| Lifecycle | A live server was interrupted using its owned process handle; no implicit inference replay; explicit new model session/resume completed attempt 2 | PASS |
| Regression checks | 58 product/archive Python checks; 32 frontend checks; typecheck, lint and production build | PASS |
| No-code walkthrough | Actual model plan, readable review, calculation, search/drawing, UI download, UI restore and saved-result reopen | PASS, developer-run |
| EN/TH and mobile | Final desktop and 390-pixel Thai layout; no page overflow; final workflow and C Workspace console logs had zero errors/warnings | PASS for observed layouts |
| Fresh-folder delivery | New folder/new venv using 8,313 verified retained installed files; final source/build startup, actual 1,200-row RDKit run, archive routes and restart | PASS on the same Windows host |
| Manual | Five-page English PDF with genuine screenshots; all five rendered pages inspected | PASS |
| Preservation | All 343 protected byte identities, closed ledgers and outcomes | PASS |
| Remote closeout | All nine model-session roots plus the three-file inventory root returned/reread and independently confirmed absent; no new inference | PASS |

The model candidate was the retained Typhoon 2.1 Gemma3 12B Q4_K_M, not a new
download. There were **25 total product-goal model attempts**: **24 retained
real responses and one interrupted/unknown attempt**. The unknown attempt was
not replaced by a fabricated result or silently replayed. Twenty responses
belong to the fixed acceptance matrix; calibration, lifecycle and the two browser
runs are separate evidence. Two scope refusals and two malformed-input cases
made no model calls. EN/TH translations are paired variants of 12 scenarios,
not 24 independent scientific samples.

The initial calibration was capacity evidence, not a final-candidate or current
artifact-reopen claim. Its intermediate validator/source snapshot is retained.
The fixed acceptance and final release use the recorded installed product
validator; the original legacy validator was preserved byte-for-byte.

## No-code UX assessment

The primary path no longer requires raw CSV editing, JSON plan interpretation,
container commands or research-ledger knowledge. It uses named real examples,
plain execution choices, scientific definitions, readable limits, explicit
approval and task-oriented downloads. Technical details are collapsed.
Research archive notices are separated from current compound analysis.

Browser restoration opens a separate read-only copy with a visible banner and
workspace selector. It never overwrites active work or starts AI. Full restore
into a new active data folder remains an advanced operator operation. Starting
and stopping the existing configured product has double-click launchers.

[Detailed user journey review](SOLO_PRODUCT_NO_CODE_JOURNEY_REVIEW_20261115.md).
This is a developer assessment, not evidence from recruited users or an
independent expert panel.

## Failures retained and corrected

1. **Windows backup file locking:** SQLite connection context managers did not
   close the destination file handle. Temporary-directory cleanup failed. The
   destination/read-only restore connections now close explicitly. Original
   failing checks remain; backup/restore regressions and the real UI path passed.
2. **Validator compatibility:** adding source presentation to a whole-file
   hashed validator would invalidate old bundles. The original validator was
   restored byte-for-byte. A separate installed product validator and hash-based
   dispatcher preserve both contracts; unknown versions refuse access.
3. **Aborted lifecycle probe:** a timing gap left preparation pending; the
   Windows guard later recorded a wall-cap stop. No model call or container
   lease was recorded in that session. Its three persistent files were returned,
   reread and cleaned. The exact cause of the timing gap is unestablished;
   operating-system suspension was not proved. A separately identified probe
   subsequently passed actual in-flight interruption and explicit resume.
4. **Delivery receipt compatibility:** the first closeout helper incorrectly
   required a newer verification receipt from the older calibration session.
   It stopped before deleting the inventory root. The continuation verified the
   original returned-file manifest and original cleanup/absence receipts, then
   performed fresh rereads/absence checks. No historical receipt was rewritten.
5. **UI observations:** intermediate animation-target warnings and a stale
   archive-selection 404 were retained. Missing animation targets are skipped,
   irrelevant archive notices do not appear in the molecular workflow, and the
   final inspected workflow/C Workspace logs were clear.

Generated-command quoting errors caught before dispatch are also retained as
administrative failures. They were not model or scientific attempts. Product
work remained within the three recorded consolidated repair/verification cycles.

## Resource accounting

Approved envelope: fresh 24 CPU-hours plus six allocated GPU-hours over 120
elapsed hours, maximum four combined CPU equivalents and one GPU. Start:
15 November 2026 08:03:28 Bangkok; deadline: 20 November 2026 08:03:28 Bangkok.
All prior accounts remain closed. No paid API, model/base/scientific download,
public deployment, external write or manuscript was used.

The final [delivery audit](../evidence/solo-product-20261115-v1/delivery-audit-v1.json)
and [resource accounting](../evidence/solo-product-20261115-v1/resource-accounting-v1.json)
record retained ceilings, failures, partial measurements and closure. Retained
reservations are not measured CPU consumption. Local Windows-job measurements,
remote container observations and allocated lease wall times do not establish
whole-host aggregate CPU. Unmetered administration was booked, not called zero.
Unused allowance closes with this goal and does not authorize background work.

## Deliverables and operation

- **Start-Solo-Product.cmd** and **Stop-Solo-Product.cmd** in the repository.
- [English owner PDF](../manual/CuraLoop-Solo-Product-v1-Guide-EN.pdf).
- [EN/TH quickstart](SOLO_PRODUCT_QUICKSTART_EN_TH.md).
- [Real source files and provenance](../../examples/solo-product-real/README.md).
- [Evidence index and screenshots](../evidence/solo-product-20261115-v1/README.md).
- `requirements-solo-product-lock.txt`: observed installed versions, not proof
  of a fresh online resolver installation.
- Local-only release folder and source ZIP are listed in the delivery audit.
  The installed dependency copy is for this host; model weights and private
  Tox21/CF1/research rows are not bundled into the public source package.

At closeout, test-owned localhost/model services are stopped. The owner starts
a new bounded model session explicitly when needed. Source code remains MIT;
that does not grant rights to every dataset or model used by earlier studies.

## Not run and not claimed

- Fresh operating-system installation, cross-platform support or fresh online
  dependency resolution.
- External-user usability, independent expert validation, customer pilot or
  wet-lab validation.
- New agent-versus-baseline research, agent superiority, clinical benefit,
  laboratory savings or ESE/JSS readiness.
- Live external team integrations, hosted accounts or public deployment.
- New access to final16, private CF1 rows or hidden outcomes; no old frozen
  result or ledger was changed.

**Owner decision required to use this delivery: none.** Start the local product
when convenient. Any next research, new model/data, hosted service or commercial
data-use decision is separate from this completed product work order.
