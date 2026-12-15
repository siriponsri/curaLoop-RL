# Phase 2 preflight for the EGFR L858R docking pilot

27 November 2026. **BLOCKED at local dependency admission.** The approved four-case pilot has zero docking attempts and zero research-model calls. The Orchestrator can review this checkpoint before requesting any change to the execution scope.

The four development references remain 2ITZ, 2ITT, 2ITU and 2ITV. The owner released local Windows preflight and conditional execution under the [Phase 1 protocol and limits](CANCER_CELL_DOCKING_PHASE1_REPORT_20261127.md). The Executor used GPT-6.2 Sol with medium reasoning for engineering and reporting. No experimental actor ran.

| Preflight item | Status | Observed evidence |
|---|---|---|
| Local storage capacity | PASS | The repository drive had more than 55 GB free. Peak pilot scratch usage was NOT_RUN because the pilot did not start. |
| AutoDock Vina and preparation | BLOCKED | No Vina command or binary surfaced on Windows PATH or in the scoped folders. The project virtual environment, two standard Windows Python installations, uv's Python and Ubuntu's system Python lacked a visible `vina` module. Native Windows and Ubuntu probes found no Meeko or Open Babel preparation path. Both local Docker named pipes were unavailable, leaving any cached image contents unverified. |
| Independent evaluator | BLOCKED | The project environment imported RDKit 2026.9.1 and exposed the in-frame, symmetry-aware `CalcRMS` API. The scoped source checks found no installed project evaluator that combines atom mapping, stereochemistry, clashes and replay. Evaluator construction, freeze and qualification were NOT_RUN. |
| Existing local CPU model | BLOCKED | No suitable runtime and weights pair surfaced on PATH, in scoped Windows and Ubuntu model paths, or in the existing project runtime directory. The historical Solo Product reference points to a remote Typhoon model. Model identity, runnable CPU configuration and throughput were NOT_RUN. |
| Filesystem and network isolation | NOT_RUN | The Docker Desktop engine was unavailable. Ubuntu was started once for a local inventory. An Ubuntu shell alone does not demonstrate separation of the evaluator files, repository and network. No experimental actor or sensitive files entered an isolation boundary. |

The discovery checks covered relevant local installation and cache paths without a whole-machine search. The Ubuntu probe started the existing distribution and did not stop it. Docker Desktop was not started. No tool or model was installed or downloaded. No structures, validation files or chemical definitions were transferred. No GPU, external inference, SSH or paid service was used.

## Pilot outcomes and resource receipt

Coordinate admission, pocket mapping, ligand and receptor preparation, AMP-PNP chemistry checks, evaluator calibration and freeze, docking in all three arms, controller revisions, pose scoring, replay and decision-opportunity analysis are all **NOT_RUN**. There are no per-case poses, RMSDs, feasibility timings or controller effect estimates. The pilot's effect is **NOT_ESTIMABLE**.

The [preflight evidence receipt](../evidence/egfr-l858r-phase2-20261127-v1/preflight-receipt.json) records the clock, cap, conservative administrative CPU charge, and zero experimental use. Detailed local probe receipts and the settled ledger are under `.local/egfr-l858r-phase2-20261127-v1/`. The recorded upper-bound charge covers the preflight window on the 12-logical-processor host. It is a ledger reservation. Measured whole-host and cross-runtime CPU usage was not collected.
