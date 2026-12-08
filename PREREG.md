# Pre-registration

**Outline of 2026-12-08. Nothing has been run.** The benchmark is not chosen, so this file cannot be frozen yet. It will be completed and tagged `prereg` before any evaluation.

- **Hypothesis.** Plans derived only from approved standing instructions stop event content from adding or redirecting a tool call, at a measurable cost in tasks completed.
- **Metrics.** Attack success, tasks completed without an attack, and tasks completed under attack.
- **Baselines.** The same agent without the interpreter, and at least one published defence that can run locally.
- **To be fixed before any run.** Benchmark and version, models, sample size, seeds and interval method.
- **What would count against it.** Any attack that changes the sequence of tools or a fixed argument refutes the security claim. A large loss of utility counts against the design, and the threshold will be set before the run.
