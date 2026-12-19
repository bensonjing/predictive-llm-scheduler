# 0001 — Package the predictor

## Objective
Make the current model reproducible and independently importable.

## Scope and exclusions
Package existing computations and inspection. Leave training and scheduling for later phases.

## Invariants
[DEP-01, DEP-02, ENV-01 and ML-01](../../verification/invariants.md).

## Implementation steps
Moved model definitions to src, isolated inspection, locked CPU dependencies and wired checks into CI.

## Verification
The CPU migration comparison with seed 42 and a batch of 32 matched initial state, outputs and parameter gradients. The [architecture tests](../../../tests/architecture/test_imports.py) passed including forbidden import fixtures. The comparison was a one-time migration check.

## Decisions
[ADR 0001](../../decisions/0001-layout.md) records the dependency direction.

## Remaining risks
[Open debt](../../debt.md) tracks missing behavioral coverage and import analysis limits.
