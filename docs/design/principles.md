# Engineering principles

[OpenAI’s Harness Engineering](https://openai.com/index/harness-engineering/) informs how we keep knowledge discoverable and enforce boundaries in code. [Lauren Tan’s All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g) motivates designing mistakes out of interfaces and checking behavior at multiple levels.

## Before implementation

1. Sketch the data flow and identify who owns each mutation. Update the [architecture](../../ARCHITECTURE.md) before changing a boundary.
2. Make invalid states difficult to construct. For example, a future admission API should accept a request snapshot whose fields exclude execution outcomes.
3. Specify units, version compatibility, failure behavior and dependency direction at each boundary. Keep policy independent of backend details.
4. Keep the design proportional. Extract an interface when a real second consumer or test needs it. Keep the current model in one package.

## Feedback during development

5. Prefer deterministic checks to repeated warnings. Make a forbidden dependency fail with the import location and a suggested correction.
6. Reproduce the environment from the committed interpreter version and lockfile. Review dependency changes independently of performance claims.
7. Automate verification through the [same command](../../CONTRIBUTING.md) locally and in CI. Exercise the failure path of new checks.
8. When a mistake recurs, capture a reproducer, change the contract or add a check, then search for other instances. Record unresolved cases in [technical debt](../debt.md).

## Evidence at runtime

9. Make behavior observable. Keep inspection explicit today. Future request traces should correlate estimates, queue time, dispatch, resource use and outcomes by attempt without logging prompts.
10. Model critical state transitions before relying on concurrency or retries. Follow the [verification strategy](../verification/strategy.md) and state assumptions and bounds.
11. Measure performance against a named baseline using the [benchmark protocol](../roadmap.md#benchmark-protocol). Report regressions and uncertainty, including the cost of prediction.
