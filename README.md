# Predictive LLM Scheduler

Can workload estimates improve inference latency, throughput and resource utilization compared with conventional queues once the cost of prediction is included?

This experiment starts with an untrained PyTorch MLP and a CPU inspection script. It has no workload dataset, training pipeline, inference engine, scheduling policy or performance results. See the [architecture](ARCHITECTURE.md) and [seven-phase roadmap](docs/roadmap.md).

## Try the model

Install [uv](https://docs.astral.sh/uv/) 0.12.3 on x86-64 Windows or Linux. From the repository root run

```sh
uv sync --locked
uv run --locked python scripts/inspect_model.py
uv run --locked python scripts/verify.py
```

Inspection prints layer state, sample outputs and gradient statistics for random inputs. The scalar output has no assigned physical units. For individual checks see [Contributing](CONTRIBUTING.md). Start with the [documentation index](docs/index.md) for design decisions and verification evidence.
