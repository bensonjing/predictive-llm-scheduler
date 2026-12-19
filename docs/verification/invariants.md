# Invariant registry

Keep IDs stable and retire obsolete rows with a link to their replacement. Each row states the scope of its evidence. Re-run linked tests with the [verification command](../../CONTRIBUTING.md). If evidence stops applying, downgrade the status in the same change.

- **Proposed** means the contract is intended and enforcement is pending.
- **Implemented** requires a link to enforcement code. Independent checks remain outstanding.
- **Tested** requires a passing linked executable check for the stated cases.
- **Model-checked** requires a linked model and run record with bounds, assumptions and tool version.
- **Formally proven** requires a linked proof, assumptions and reproducible proof check.

Model evidence covers the model only. Record separate implementation evidence when relevant. See the [strategy](strategy.md) for conformance.

| ID | Guarantee | Rationale | Owner | Enforcement | Test or specification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| DEP-01 | Static predictor imports stay within the predictor and approved libraries | Preserve standalone inference | Predictor | AST allowlist | [test_source_dependencies and negative cases](../../tests/architecture/test_imports.py) | Tested |
| DEP-02 | Production modules have no static imports of tests | Keep deployment independent of fixtures | Source tree | AST import scan | [test_source_dependencies and test_production_test_import](../../tests/architecture/test_imports.py) | Tested |
| ENV-01 | CPU autograd gives the expected gradient on the fixed quadratic example | Detect a broken tensor environment | CPU environment | Pytest comparison | [test_cpu_autograd](../../tests/unit/test_environment.py) | Tested |
| ML-01 | Scale is registered as a buffer on construction | Keep scale outside trainable parameters | CustomLinear | [register_buffer](../../src/predictive_scheduler/predictor/layers.py) | Dedicated registration test pending | Implemented |
| DATA-01 | Admission features exclude future outcomes | Prevent target leakage | Feature pipeline | Planned schema separation | Planned leakage fixtures | Proposed |
| KV-01 | Cached keys and values are isolated by request | Prevent cross-request contamination | Engine | Planned cache ownership checks | Planned interleaving tests | Proposed |
| SCH-01 | At most one active owner per request | Avoid conflicting assignments | Scheduler | Planned attempt fencing | Planned TLA+ ownership check | Proposed |
| SCH-02 | Reserved capacity stays between zero and available budget | Prevent overcommit | Allocator | Planned atomic reservation accounting | Planned TLA+ capacity check | Proposed |
| SCH-03 | Every accepted ID remains tracked until an explicit terminal outcome | Detect silent loss | Request ledger | Planned transition accounting | Planned TLA+ conservation check | Proposed |
| SCH-04 | Only the current attempt can commit completion and a terminal result is immutable | Avoid duplicate effects on retry | Attempt ledger | Planned attempt and terminal guards | Planned TLA+ retry check and stale response replay | Proposed |
| SCH-05 | After detected worker loss each affected attempt eventually recovers or terminates under fair recovery | Avoid stranded work | Recovery controller | Planned reconciliation | Planned TLA+ worker failure traces | Proposed |
| SCH-06 | Continuously eligible work eventually dispatches under the stated fairness and capacity assumptions | Detect starvation | Scheduling policy | Planned progress monitoring | Planned TLA+ temporal check | Proposed |
