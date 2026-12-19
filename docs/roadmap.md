# Technical roadmap

Phase 1 is in progress. The [architecture inventory](../ARCHITECTURE.md#current-code) describes what runs today. Every deliverable below is planned unless explicitly identified as implemented. Advance a phase only with linked evidence for its exit criteria. Record scope changes in an ADR.

## Benchmark protocol

For each comparison commit a runnable command, revision, dependency lock, hardware and thread settings, model and input versions, seeds and workload distribution. Fix warm-up, repetitions and measurement windows before measuring. Retain raw samples or a reproducible generator, report dispersion and tail sample counts, and account for failures. Compare on identical inputs and resource budgets. A negative result can complete a phase.

## Phase 1 — Workload prediction and ML foundations

- **Depends on** no prior phase.
- **Objective** Estimate a defined workload quantity using only information available at admission.
- **Deliverables** The layer, MLP and manual inspection exist. Add a feature schema, labeled splits, training and a versioned artifact.
- **Architecture** Separate offline label construction and fitting from serving transforms and prediction.
- **Verification** Check parameter registration, gradients, split isolation, leakage and artifact reload parity.
- **Benchmark** Compare held-out absolute error with a training-set median and time CPU prediction by batch size.
- **Exit** A clean checkout can reproduce the split, fit, reload and report error and inference overhead.

## Phase 2 — Transformer implementation

- **Depends on** Phase 1 tensor checks and measurement conventions.
- **Objective** Supply a small causal reference model for controlled inference workloads.
- **Deliverables** Decoder blocks, a small GPT configuration and deterministic example sequences.
- **Architecture** Keep token computation independent of prediction and execution policy.
- **Verification** Check masks, shapes and prefix independence from later tokens against reference cases.
- **Benchmark** Record uncached forward latency and tokens per second across sequence lengths and batch sizes.
- **Exit** Reference outputs reproduce within declared tolerances and a baseline curve is archived.

## Phase 3 — Inference engine and KV caching

- **Depends on** Phase 2 uncached reference.
- **Objective** Reuse attention state without mixing requests.
- **Deliverables** Prefill, incremental decode, cache lifecycle and completion events.
- **Architecture** The engine owns per-request KV storage behind an execution boundary.
- **Verification** Check cached logits against full recomputation, interleaved isolation and cleanup on cancellation.
- **Benchmark** Compare time to first token, inter-token latency and peak bytes with caching on and off.
- **Exit** Parity holds for the published cases and repeated termination returns cache usage to baseline.

## Phase 4 — Distributed predictive scheduling

- **Depends on** Phase 1 estimates and Phase 3 worker events.
- **Objective** Test whether prediction improves scheduling under variable demand.
- **Deliverables** A conventional queue baseline, predictive policy, worker protocol, replay traces and TLA+ model.
- **Architecture** Centralize assignment and reservation transitions while workers own execution.
- **Verification** Exercise the [scheduler properties](verification/invariants.md) with bounded exploration, trace conformance and failure injection.
- **Benchmark** Replay identical arrivals against FIFO and predictive policies. Report p50/p95/p99 latency, throughput, utilization and prediction cost by load.
- **Exit** Publish comparison data, model bounds and fairness assumptions. Resolve counterexamples in scope and demonstrate recovery traces.

## Phase 5 — GPU optimization

- **Depends on** Phase 3 reference behavior and Phase 4 workload traces.
- **Objective** Identify and reduce measured execution bottlenecks.
- **Deliverables** Profiles, an optimized backend and a reference fallback.
- **Architecture** Keep device-specific memory and kernels behind the backend contract.
- **Verification** Compare outputs by precision, stress allocation limits and exercise fallback.
- **Benchmark** Compare synchronized timings, peak device memory and throughput on the same GPU and driver.
- **Exit** Reproduce the profile and document the workload range where each backend is preferable.

## Phase 6 — Agent execution and intelligent model routing

- **Depends on** Phase 4 dispatch semantics and Phase 5 backend profiles.
- **Objective** Choose models for multi-step tasks within quality, latency and cost budgets.
- **Deliverables** Task traces, routing policy, budget accounting and fallback behavior.
- **Architecture** Route above scheduling. Keep task state separate from worker attempt state.
- **Verification** Replay failures, duplicate responses, exhausted budgets and unavailable models.
- **Benchmark** Compare task success, end-to-end tail latency and cost per success against fixed routing.
- **Exit** Reproduce routing decisions on a fixed suite and account for every attempt and budget transition.

## Phase 7 — Evaluation infrastructure

- **Depends on** Phase 1–6 measurements, traces and baselines.
- **Objective** Detect regressions and evaluate candidate changes offline.
- **Deliverables** Versioned evaluation sets, experiment manifests, comparison reports and regression gates.
- **Architecture** Read immutable traces outside the serving path. Require review before promoting any learned change.
- **Verification** Check split provenance, metric calculations, replay determinism and known regression detection.
- **Benchmark** Measure evaluation cost and variance across seeds and compare baselines across workload mixes.
- **Exit** A clean run regenerates the report and distinguishes a seeded regression from an unchanged control.
