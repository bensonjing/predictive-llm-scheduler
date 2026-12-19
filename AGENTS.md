# Repository map

Study whether workload prediction improves LLM inference scheduling.

- Before nontrivial changes read [architecture](ARCHITECTURE.md), [principles](docs/design/principles.md) and relevant designs in the [index](docs/index.md). Consult the [roadmap](docs/roadmap.md) before expanding scope.
- Keep the predictor independent of entry points, training, policy and execution. Preserve numerical behavior. Leave core ML and infrastructure exercises, including their correctness solutions, to the maintainer unless explicitly requested.
- Follow the [plan format](docs/plans/README.md) for multi-step changes. Update active plans as work proceeds and archive completed plans. Record deferred work in [debt](docs/debt.md).
- When boundaries change update the architecture and import checks. Record significant decisions in numbered [ADRs](docs/decisions/0001-layout.md). Preserve history and explicitly link superseding decisions in both directions.
- Update the [invariant registry](docs/verification/invariants.md) when guarantees change and [verification strategy](docs/verification/strategy.md) when enforcement changes. Link evidence before promoting status.
- Install with `uv sync --locked`. Run `uv run --locked python scripts/verify.py`. See [individual commands](CONTRIBUTING.md).
- Reproduce failures, fix their cause and rerun. Turn recurring errors into contracts or regression checks. Report unresolved failures and avoid suppressions.
- Done means checks pass, docs match code, plans and evidence are current, and the diff contains only intended public material.
