# Material risks and open items

| Item | Evidence/uncertainty | Resolution before dependent work |
|---|---|---|
| Local state differs from GitHub | Windows checkout/RTK and uncommitted files are uninspected | Read actual paths and reconcile; no overwrite |
| PTP jobs may change state | Pinned checkpoint reports AM-7 active; no live process observation | Read latest owner checkpoint; never infer job completion from age |
| Source-integrity scope | PTP native validation concerns source spans/fields | Preserve scope labels and separate scientific evaluator |
| Filtered projection hashes | Existing exports can filter fields while retaining original provenance hashes | Separate projection integrity from native validation |
| Export purpose | Existing read/export surfaces default to local_research | Require an explicit reviewed field/purpose projection |
| Existing HTTP service authority | Inspected PTP service lacks handler authentication; host configuration can be changed | Keep first bridge offline; curate/authenticate before remote use |
| Model licence path | A live PTP Scout path and product licensing intent need reconciliation | Resolve the actual model/adapter path before reuse; no commercial-rights inference |
| Scientific identity | Patent mentions, salts/stereo, targets and assays can mismatch | Explicit link status and contextual evidence obligations |
| Circular reward | A runtime gate or predictor can reward its own output | Independent oracle and all-arm equivalent information |
| Insufficient sequential value | Deterministic order or bandit may already solve the task | Bounded readiness decision; no invented complexity to justify RL |
| Cohort independence | Proposed groups may collapse under compound/target/document links | Build dependency graph before split; retain stop/fail outcome |
| Resource estimates | Proposed caps are unmeasured; model/tool latency may dominate | Measured bounded preflight before final freeze; no automatic cap increase |
| Upstream changes | MCP, tools and source releases evolve | Pin versions/snapshots and expose incompatibility |
| Novelty overlap | Existing scientific agents, RL orchestration and patent extraction overlap strongly | Full-text comparison of the exact method before a paper claim |

These are concrete implementation/evaluation dependencies. They are not reasons to stop all useful design work. The approved-file bridge and static contracts can be prepared while live service, dataset or experimental requirements remain unresolved.
