# Phase 1 decision for the Thai lung cancer pilot

27 November 2026. Public metadata review complete. Four development references identified. Coordinate admission, redocking, controller evaluation and cellular testing are pending. The owner requested lung or colorectal cancer and excluded breast cancer.

## Why start with lung cancer?

IARC estimates 23,871 new lung cancer cases in Thailand in 2024, second across both sexes. Colorectal cancer is also common (20,870 cases). These national totals include all subtypes. Lung cancer offers a specific first test: the H3255 non-small-cell lung cancer line carries EGFR L858R, and four experimentally determined human EGFR kinase-domain structures carry the same substitution. Colorectal cancer remains an alternative for a separately scoped study. [IARC Thailand fact sheet, GLOBOCAN 2024](https://gco.iarc.who.int/media/globocan/factsheets/populations/764-thailand-fact-sheet.pdf)

H3255 supplies the cellular rationale. A primary study examined gefitinib response, apoptosis and phosphorylation in this line. The crystal structures come from recombinant protein. Yun and colleagues measured mutant kinase kinetics and inhibitor binding separately. The experimental pose is the pilot endpoint. Cell response serves as background only. No patient-specific response, Thai variant frequency or cellular activity for the other compounds is inferred. [H3255 primary study](https://pubmed.ncbi.nlm.nih.gov/15492241/) and [structural and biochemical study](https://pubmed.ncbi.nlm.nih.gov/17349580/)

## Four development cases

| Reference | Construct | Bound reference | Role |
|---|---|---|---|
| [2ITZ](https://www.rcsb.org/structure/2ITZ) | Human EGFR kinase domain, L858R | Gefitinib | ATP-site inhibitor with matched cellular literature |
| [2ITT](https://www.rcsb.org/structure/2ITT) | Human EGFR kinase domain, L858R | AEE788 | Second inhibitor chemistry |
| [2ITU](https://www.rcsb.org/structure/2ITU) | Human EGFR kinase domain, L858R | AFN941 | Staurosporine-family inhibitor |
| [2ITV](https://www.rcsb.org/structure/2ITV) | Human EGFR kinase domain, L858R | AMP-PNP | ATP analogue and preparation stress case. Report separately from inhibitor cases |

All four are X-ray complexes from one publication, one target variant and one binding pocket. Treat them as one development group. Check construct boundaries, reference chain, ligand occupancy, alternate conformations, missing pocket atoms and metal coordination before accepting coordinates. Freeze charge and metal treatment for AMP-PNP before docking. If its chemistry cannot be represented with the selected tools, record the exclusion and return the four-case gate for review. No substitution after scores. PDB archive data use CC0. Cite each deposition and the primary papers. Link public literature and IARC statistics with attribution. [wwPDB usage policy](https://www.wwpdb.org/about/usage-policies)

## Blinded development protocol

1. Keep this report and PDB identifiers outside controller inputs. An offline preparer separates each deposited reference ligand into an evaluator-only directory. Hand the controller an anonymized receptor and an independently generated conformer from a stereochemistry-preserving chemical descriptor. Remove native coordinates, accession labels and reference-derived alignments from tool-visible files and logs. Deny access to the evaluator, repository and network. Check filesystem isolation before any model call. Public examples may already be familiar to a model.
2. For each receptor use the same box for all arms, centered on the centroid of the receptor alpha carbons at canonical EGFR positions 745, 790, 793 and 855, with proposed sides of 28 angstroms. Freeze the mapping and box before opening reference ligands. Stop if residues are missing or the box is unsuitable. Using the ligand-bound receptor limits inference to known-site redocking.
3. Match Vina version, ligand preparation, seed schedule, pocket knowledge, action menu and call ceilings for one-shot planning, an adaptive expert script and the feedback-guided controller. Use the same model for both model arms. Seal the submitted top pose before scoring. Score symmetry-aware heavy-atom RMSD in the receptor frame (threshold 2 angstroms), stereochemistry, clashes and replayable artifacts. Freeze the exact evaluator configuration before each development series. Show failures and abstentions in the assigned denominator. Report three inhibitors individually and the nucleotide separately.
4. Log each attempted development policy change before running it, including the predicted benefit, observed repairs, regressions and costs. Allow at most two revisions. Advance to comparison design only if artifacts replay and at least one actual decision could change a case outcome. Reserve other independent groups for any later generalization claim.

## Proposed phase 2 release

Owner decision pending. Use the project owner's local Windows machine, with an isolated job directory and fresh ledger. Estimate 1-3 days and 4-10 CPU core-hours. Proposed hard limits are 3 elapsed days, 12 CPU core-hours, two simultaneous CPU equivalents, 500 MiB scratch and 50 MiB inbound transfer for the four public structures, validation metadata and chemical definitions. First check installed Vina, evaluator, local inference and isolation within two CPU core-hours of the total. Stop if dependencies or an appropriate existing local model are unavailable. Identify and pin the actual model before inference. No model download, software installation, GPU, remote compute or paid spend under this proposal.

Cap docking at four calls per case per arm (48 initial calls), plus two CuraLoop revisions of up to 16 each (80 total). Cap local inference at 52 calls (four one-shot plans plus four decisions per case for each of three CuraLoop versions). Count failed attempts and stop at the first exhausted limit. Phase 2 requires explicit release. The historical ChEMBL P1 B account is separate.
