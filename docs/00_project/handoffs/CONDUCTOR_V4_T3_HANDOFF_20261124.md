# CuraLoop-RL Conductor v4 handoff for T3 Coding

24 November 2026, Bangkok. **Ready for transfer of planning context. Awaiting an owner decision on a fresh P1 redesign.** Start with the [resume prompt](RESUME_CONDUCTOR_V4_ON_T3_20261124.txt), [project memory](CONDUCTOR_V4_RESEARCH_MEMORY_20261124.md) and [input manifest](CONDUCTOR_V4_T3_INPUTS_20261124.json).

## Scope and checkout

The owner plans to continue in T3 Coding with one agent, using client-selected GPT-6.2 Sol at xhigh. No model configuration, T3 login, workspace copy, remote connection, intake or execution occurred in this handoff. Use Thai for conversation with the owner and English for repository documents.

The inspected Windows checkout is `C:/Users/User/Desktop/myProject/curaloop-rl`, branch `main`, with local HEAD `a8378f4d5398c6be9fc71957b8c25a8135bdf60c`. The working tree already has a modified root `HANDOFF.md` and untracked `docs/00_project/handoffs/` and `docs/owner/` content. Preserve these. A clean Git clone at the same SHA does not carry these local files. The live remote branch head was not checked for this handoff. In T3, locate an existing authorized checkout and reconcile its actual path, branch, revision and dirty state before using any old paths.

Read the root [AGENTS](../../../AGENTS.md), applicable RTK instructions and root [HANDOFF](../../../HANDOFF.md). The Windows RTK path actually read was `C:/Users/User/.codex/RTK.md`. The similarly named `C:/Users/User.codex/RTK.md` was missing during the original review. The root handoff dated 17 November remains intact as historical context. This additive file supplies current routing for Conductor v4.

## Current Goal and Phase

| Goal or phase | State as of this handoff |
|---|---|
| G0 / P0 | Design review and local P0 completed. A separate one-connection read-only `dr-train` inspection completed on 21 November. |
| G1–G2 | Incremental interface and evidence-workspace work remains proposed. The existing CuraLoop Solo v1 product is separate and its previous results remain retained. |
| G3 / G7 | Patent-to-Pilot file bridge and later live integration remain separate future work. Producer repo, research jobs and protected TEST are outside this handoff. |
| G4 / amended P1 | **Closed** at no-go from the fixed 160-target frame. On 22 November the optimistic bound fell to 95 before full eligibility. No reopened clock or unused allowance. |
| G4 / new P1 | Two redesigned acquisition options prepared. **No new execution release.** Owner selection and scope are pending. |
| G4 / P2 | **NOT_RUN.** It needs a confirmed P1 frame, fresh resource admission and authority applicable to the new frame. |
| G5 / P3–P4 and G6 / P5 | **NOT_AUTHORIZED.** No training, frozen comparison, publication or new manuscript followed from the prior work. |

The 20 November v4 review remains the design baseline. From there, the owner explicitly authorized only P0, then a distinct read-only inventory, then a bounded 14-day / 72 CPU core-hour / 8 allocated GPU-hour release for P1 and conditional P2. The P1 source amendment accepted exact ChEMBL 37 plus observable API checksums instead of needing a provider-disclosed software build number. The released route closed when the 96-group gate could no longer pass. Later explanation and the handoff request do not select A or B. [Review summary](../../owner/owner-note-20NOV2026/conductor-v4-sol-review/00_REVIEW_SUMMARY.md) · [P0 decision](../../owner/owner-note-20NOV2026/conductor-v4-p0-20261121/00_P0_CLOSEOUT_AND_DECISION.md) · [Separate remote inventory](../../owner/owner-note-20NOV2026/conductor-v4-dr-train-inventory-20261121/00_OWNER_DECISION.md).

## What P1 proved and what remains unknown

The approved code recorded ChEMBL 37 and matched live activity, target and assay schema fingerprints before and after the screen. It enumerated 5,869 human single-protein target identities and took a seed-fixed hash order for the first 160. The provider returned count metadata and activity-ID markers only. Of 97 screened targets, 65 failed decisive necessary conditions. There were 59 with fewer than four total IC50 rows, three with fewer than four exact-relation rows and three above the per-target 5,000-row cap. The upper bound is `32 + 63 = 95`; the 32 were preliminary survivors and 63 were unexamined. No full compound/assay/identity checks, independent groups, final split or actual IC50 values were produced. The result applies to the frozen reserve. [Final report](../../owner/owner-note-20NOV2026/conductor-v4-p1-20261122/02_P1_FINAL_OWNER_REPORT.md) · [Final receipt](../../owner/owner-note-20NOV2026/conductor-v4-p1-20261122/03_P1_FINAL_RECEIPT.json).

P1 made 152 screen attempts with all response bodies independently checked, and 159 source attempts total after including initial admission. It retained 872,323 response bytes overall. The screen measured 277.344 wall seconds and 1.390625 worker CPU seconds. The full P1 account retained five conservative local CPU core-hours including administration. P1 used zero GPU hours, model calls, SSH or new model bytes. The source service build and current runtime availability remain unknown. The previous `dr-train` receipt of exact model/image identities and an idle RTX 2080 Ti does not reserve it for later execution. [P1 resource receipt](../../owner/owner-note-20NOV2026/conductor-v4-p1-20261122/03_P1_FINAL_RECEIPT.json) · [Runtime snapshot](../../owner/owner-note-20NOV2026/conductor-v4-dr-train-inventory-20261121/01_INVENTORY_RECEIPT.json).

## Decision to put in front of the owner

| Option | Change in acquisition | P1 expected time and CPU | P1 proposed cap and key risk |
|---|---|---|---|
| A | Hash-order a fresh fixed reserve of up to 640 candidates and use only the official live API. | 5–9 days, 24–38 CPU core-hours. | 10 days and 40 CPU core-hours. Many candidates may lack enough records, and lineage/exposure may reduce group yield further. |
| B, recommended | Run a metadata-only census on the retained official ChEMBL 37 SQLite archive, hash-order up to 320 screen-positive IDs, and qualify the selected scope through the live API. | 4–7 days, 18–34 CPU core-hours. | Eight days and 40 CPU core-hours, with a two-day/eight-hour early gate included. Requires authorized access, local full-hash reread and fresh scratch/transfer admission. Feasible group count remains unknown. |

Both proposed options keep the same 96 independent groups, four qualifying compound dossiers per target and 48/16/32 allocation, zero GPU/model use in P1, and the proposed API ceilings of 12,000 attempts, 4 GiB response bodies, 250,000 retrieved activity rows and 5,000 rows per target. B additionally proposes explicit accounting for the wider internal metadata census, up to 6 GiB staged from existing local bytes, up to 1 GiB evidence return, 48 GiB extra remote scratch, 8 GiB new local files and 32 GiB active RAM across the run. These are proposed ceilings. The first gate is part of B, with no automatic substitute source, lower threshold or extension. [Full redesign and stop conditions](../../owner/owner-note-20NOV2026/conductor-v4-p1-redesign-20261122/00_P1_REDESIGN_OPTIONS.md).

In B, use no actual potency magnitude as a screening rank. The metadata screen cannot certify four eligible distinct compounds or the graph. At qualification, preserve exact-relation and censoring, units, duplicate and validity flags, direct assay confidence and joins. Keep the four-dossier selection rule fixed. Collapse dependency links and propagate the prior exposure quarantine before placing 32 eligible groups in final. If the bound becomes impossible, stop and give the owner the measured result. [Scientific contract](../../owner/owner-note-20NOV2026/docs/21_SCIENTIFIC_CONTRACT.md).

## What the next environment needs

1. **Decision packet.** The root instructions, these new handoff files, the scientific and evaluation plans, and the prior owner reports/receipts can support a plain-Thai decision. Some paths are still untracked in Windows. The [input manifest](CONDUCTOR_V4_T3_INPUTS_20261124.json) supplies paths, byte sizes and hashes. Import only through an owner-authorized route, and report any missing file by name. If T3 has only this handoff plus the compact result, continue decision planning at that evidence depth.
2. **Local proof if independently needed.** The prior `.local/conductor-v4-p1-p2-20261122/` is Git-ignored and contains the original freeze, screen source, target/request ledgers, wire response bodies, recount and settlement. Use the final public-readable receipt for the decision; actual private/local rereads need an authorized owner-side route. The supported inspection command is read-only Git state plus file/digest checks. No telemetry, labels or protected payloads need to be transferred.
3. **Option B input only after approval.** The existing archive `.local/chembl-taskfirst-dqr-20261107-v1/source/chembl_37_sqlite.tar.gz` was present by file metadata on 24 November, size 5,764,252,857 bytes. The prior published archive digest pin is `33c203740555f96067710cdfc1c3c55d890660e5908ec5cbf5817492c290d281`. The earlier extracted SQLite member was 30,480,314,368 bytes with a separate digest. No archive bytes were rehashed or extracted in this handoff. Do not redownload it, place it in Git, assume it is visible in T3, or stage it without fresh transfer authority. [Historical archive identity](../../evidence/chembl-taskfirst-dqr-20261107-v1/source-reuse-v1.json) · [Historical member inventory](../../evidence/chembl-taskfirst-dqr-20261107-v1/source-environment-v1.json).
4. **Boundaries.** Keep final16, private CF1, hidden outcomes, protected PTP TEST, prior ledgers and frozen validators closed. Do not transfer credentials, SSH configuration, model weights, private scientific rows or raw research logs as part of a docs handoff. Prior read-only SSH is historical. Require fresh authorization for new archive work, source acquisition, remote transfers, inference, training, GPU use, paid services, publication or a Git push.

## Exact first action in T3

Read the instructions, reconcile the available decision packet against the manifest, and summarize A/B in Thai. If the owner has selected and concretely released one route in T3, follow that actual scope with a fresh ledger, preserved boundaries and the finite readiness gates. Otherwise, the open decision remains A, B, or hold. If the source archive or workspace access is missing, identify the exact owner-provided input and continue only independent planning. The Windows session has no active jobs to transfer.
