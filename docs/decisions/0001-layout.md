# ADR 0001 — Isolate model code in a source package

Accepted

## Context

A reusable predictor must import without constructing example tensors or running a backward pass. Future policy comparisons need to swap models without changing worker code.

## Decision

Install the src package with uv. Put inspection under scripts and keep imports directed from scripts to predictor to tensor libraries. Restrict direct predictor dependencies with an explicit allowlist. Add data, scheduling and runtime packages only with real consumers.

## Consequences

Installation is required before inspection. New predictor dependencies need review and a corresponding rule change. The [architecture](../../ARCHITECTURE.md) owns the current component map and the [registry](../verification/invariants.md) owns enforcement status.
