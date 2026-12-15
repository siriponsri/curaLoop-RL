# Conductor v4

## Extensible scientific agents with a future Patent-to-Pilot bridge

**Design package · 20 November 2026 · English repository documentation**

Conductor is a scientist-facing GUI agent workspace for connecting tools, coordinating work and reviewing evidence. Drug discovery is its first research domain. Patent-to-Pilot remains a separate application and research programme connected through an explicit, versioned evidence interface.

**Package status: DESIGN_READY_FOR_OWNER_REVIEW. Runtime integration, new data acquisition and scientific experiments are NOT_RUN.** Schema/fixture validation in this package is document and contract checking only.

The recommended design keeps the existing CuraLoop application and deterministic scientific workers, reuses MCP infrastructure and selected scientific connectors, and adds a small learned controller only where real sequential decisions justify it. The first Patent-to-Pilot connection exchanges approved evidence exports. Live search and job actions are later increments with their own execution authority.

### Start here

1. Read [START_HERE.md](START_HERE.md), [GOAL.md](GOAL.md) and [PLAN.md](PLAN.md).
2. Review [the current repository evidence](docs/01_REPOSITORY_BASELINE.md) and [the patent audit](docs/02_PATENT_REPOSITORY_AUDIT.md).
3. Inspect [architecture](docs/04_ARCHITECTURE.md), [the bridge](docs/06_PATENT_BRIDGE.md), [contracts](docs/07_CONTRACTS_AND_INVARIANTS.md) and their schemas/examples.
4. Review [the proposed research protocol](docs/09_RESEARCH_PROTOCOL.md), [evaluation/resources](docs/10_EVALUATION_AND_RESOURCES.md), [the scientific contract](docs/21_SCIENTIFIC_CONTRACT.md), [future patent data/literature](docs/11_RELATED_WORK_AND_DATA.md), and [the consolidated owner decisions](docs/16_OWNER_DECISIONS.md).
5. Continue using [START_NEW_SESSION_PROMPT.md](START_NEW_SESSION_PROMPT.md). The prompt preserves current project instructions, closed CuraLoop accounts and Patent-to-Pilot's separately protected work.

The [end-to-end product scenario](docs/22_END_TO_END_PRODUCT_SCENARIO.md) shows how a future pilot decision brief can connect to the evidence workspace without adding a second study.

The standalone HTML dossier contains the complete narrative documents and diagrams. The ZIP also contains contracts, illustrative examples, planning configuration, source records, bibliography, validation tooling and checksums. [FILE_INDEX.md](FILE_INDEX.md) is the full inventory.

### Observed repository snapshots

| Repository | Observed default branch SHA | Meaning |
|---|---|---|
| [CuraLoop-RL](https://github.com/siriponsri/curaLoop-RL) | `a8378f4d5398c6be9fc71957b8c25a8135bdf60c` | Solo Product v1 delivered; old experimental accounts closed |
| [patent-to-pilot](https://github.com/siriponsri/patent-to-pilot) | `cca33abba5572c773ee0754c3bef9e9493e63198` | Current checkpoint reported AM-7 work active; protected TEST remains sealed |

These are remote source snapshots, not an inspection of the owner's current Windows working trees or a live observation of dr-train processes. The next session must reconcile local uncommitted work and the newest applicable checkpoints before editing.

### Integration location

Place the extracted package in a new proposal directory, for example `C:\Users\User\Desktop\myProject\curaloop-rl\docs\proposals\conductor-v4-20261120\`. Keep the ZIP's internal hierarchy intact. Do not copy its GOAL/PLAN over repository-root files automatically. Use [the migration guide](docs/15_MIGRATION_AND_REUSE.md) to prepare an explicit documentation patch after reconciliation.

No deployment, remote commit, job launch, model/dataset download, experiment, manuscript or external message is performed or authorized by opening this package.
