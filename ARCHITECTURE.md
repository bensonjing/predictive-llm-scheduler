# Predictive scheduling architecture

The experiment asks when a workload estimate earns back its cost in queueing time, throughput or utilization. Keep the predictor independently runnable. Production serving, cluster management and autonomous policy updates are outside the current scope.

## Current code

```mermaid
flowchart LR
  Inspection --> WorkloadPredictor
  WorkloadPredictor --> CustomLinear
  WorkloadPredictor --> PyTorch
  CustomLinear --> PyTorch
```

Arrows denote imports. The [inspection script](scripts/inspect_model.py) owns sample inputs and the backward pass. The [model](src/predictive_scheduler/predictor/model.py) maps 128 features through widths 256 and 64 with ReLU to one scalar. Its [middle layer](src/predictive_scheduler/predictor/layers.py) owns trainable weights and bias plus a scale buffer. The scalar has no calibrated workload meaning yet. No service or shared mutable store exists.

## Proposed data flow

```mermaid
flowchart LR
  Request --> Features --> Predictor --> Policy
  Request --> Policy
  Capacity --> Policy --> Dispatch --> Worker --> Backend
  Worker --> Results --> Training --> Artifact --> Predictor
  Features --> Training
  Worker --> Capacity
```

Arrows show data movement. Only the predictor has code. The lower feedback path runs offline.

- **Inputs.** Freeze features at admission. Join results by request ID offline for labels. Never expose observed completion time or generated length as input to that same prediction.
- **Training and serving.** Training owns preprocessing fits, parameters and optimizer state. Serving loads a compatible immutable artifact and feature schema. Record both versions with estimates.
- **Prediction and policy.** A predictor returns an estimate with units. A policy can ignore it and use a conventional baseline. Only the scheduler owns admission, queues, reservations and attempt identity.
- **Execution.** Workers consume dispatches and return attempt-tagged outcomes. A backend owns model execution and KV memory. A worker cannot reassign a request or commit a terminal scheduler transition.
- **Composition.** Wire implementations at the application edge. Policies consume value contracts independent of PyTorch and backend drivers. Introduce contracts with their first consumers. Replay identical inputs against alternate predictors, policies and backends using test doubles.

## Change points

The [registry](docs/verification/invariants.md) defines guarantees and evidence. Follow [ADR 0001](docs/decisions/0001-layout.md) for import direction. Extend [boundary tests](tests/architecture/test_imports.py) when adding data, scheduling or runtime packages.

Add tests/integration for real component interactions, tests/properties for generated cases, benchmarks for runnable measurements and specs for executable models when those exist. See the [roadmap](docs/roadmap.md) for sequencing.
