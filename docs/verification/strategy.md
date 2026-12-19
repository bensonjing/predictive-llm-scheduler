# Verification strategy

The [registry](invariants.md) owns property statements and current evidence. The [workflow](../../CONTRIBUTING.md) runs checks on a CPU. A passing suite says nothing about unimplemented components.

| Method | Present scope and next use |
| --- | --- |
| Static analysis | Ruff, mypy and [AST rules](../../tests/architecture/test_imports.py) check style, typed interfaces and direct static imports. Dynamic imports and tensor semantics need separate review. |
| Unit and integration | The CPU smoke test exercises autograd. Add layer tests and model integration cases as those contracts mature. |
| Property-based testing | Hypothesis is installed for future generated tensor shapes and transition sequences. Preserve minimized failing examples as regression tests. |
| Runtime checks | [Inspection](../../scripts/inspect_model.py) prints example gradients and state. Future workers should assert transition preconditions and emit correlated queue, retry and resource metrics. Monitoring samples real executions. |
| Model checking | In Phase 4, explore bounded TLA+ transitions with TLC. Save model revision, configuration, state counts, fairness constraints and counterexamples. |
| Mathematical proof | Consider inductive proofs for critical unbounded safety claims once contracts stabilize. Specify initial conditions, preservation for each action and a reproducible proof checker invocation. No proof exists today. |

## From model to execution

Model admission, reservation, dispatch, completion, timeout, retry and worker loss as discrete actions. Check SCH-01 through SCH-04 on every reachable state. For SCH-05 assume eventual failure detection and weak fairness of continuously enabled recovery. For SCH-06 assume a fitting worker eventually remains available, the request stays eligible and its dispatch action is weakly fair. Also remove fairness and simulate permanent unavailability to expose where progress depends on assumptions.

Map each implementation event to an action and project snapshots onto request ID, attempt, owner, reservation and terminal outcome. Replay model traces against a deterministic worker double. Check projected state after every step, allowing documented internal stuttering. In the reverse direction validate recorded transitions against the model. Keep failing traces as fixtures. Revisit the mapping whenever a protocol changes. Bounded exploration and trace agreement do not prove the implementation correct.
