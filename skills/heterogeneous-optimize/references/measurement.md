# Measurement Reliability and Regression

Read when creating/reviewing benchmarks or interpreting fine-grained/tail latency. Reuse project tooling before introducing a framework.

## Estimate before an expensive experiment

Count the work a candidate can remove: calls, allocations, bytes moved, round trips, or synchronization points. Use measured target costs where available; otherwise state plausible ranges, units, provenance, and assumptions. Historical latency tables identify cost categories, not current device constants. Separate dependent latency from sustained bandwidth; do not assume all memory references reach DRAM or add overlapping costs twice.

Estimate the affected fraction of the actual end-to-end metric and the costs introduced by the change. Even eliminating a serial stage cannot save more than its contribution under the stated model. Treat cache behavior, concurrency, and contention as assumptions to check. Use estimates to select or reject experiments; confirm retained changes with measurements rather than publishing estimates as achieved speedups.

## When the profile has no dominant hotspot

First check profile scope, stack coverage, sampling quality, and workload representativeness. A flat CPU profile can reflect distributed overhead or missing waits; it does not prove that optimization is exhausted.

Inspect inclusive cost in higher-level callers and loops without double-counting nested samples. Look for repeated per-item setup, decoding, validation, conversions, allocations, or calls into unnecessarily general routines. Collect allocation counts/bytes, lock/wait evidence, or relevant supported PMU profiles when CPU samples cannot distinguish hypotheses. Allocation count and live/peak bytes answer different questions.

Prefer removing repeated work across a call chain or introducing a contract-compatible bulk operation. If only small independent opportunities remain, use stable benchmarks and track cumulative end-to-end results. Do not add percentage improvements together or assume separately measured gains compose.

## Confirm the measured operation

- Define whether setup, allocation, input generation, processing, completion waits, and cleanup belong to the metric. Scoped steady-state profiling may exclude preparation; end-to-end results must retain required costs. Match timer and PMU/sample scopes.
- Consume results and check constant folding, loop hoisting, and dead-code elimination. Google Benchmark's `DoNotOptimize`/`ClobberMemory` can help, but do not guarantee that expressions themselves remain unoptimized. Inspect suspicious generated code; do not blanket-add volatile to emulate normal execution.
- Accumulate sufficient work for tiny operations and quantify timer, tracing, and counter-read overhead. Batch averages are not per-request tail latency.
- Busy polling can dominate samples while rare, short actions determine business latency. Count occurrences and measure individual durations; selectively trace essential information and offload output to a separate consumer. Low sample share does not imply low business importance; instrumenting everything has a cost.

## Representative inputs

Cover relevant sizes, successful/failed lookups, skew, insertion/deletion positions, object sizes, and operation mixes. Fix seeds for reproduction without testing only a favorable arrangement.

Distinguish freshly compact allocation, long-running allocator state, and warm/cold working sets. Model allocation disturbance from evidence rather than inventing conditions favorable to one candidate. Test small, cache-boundary, and production-scale inputs to find crossover points; one winning size is not a universal default.

## Latency and statistics

Record sample counts, independent repetitions, and variability/distributions. Tail metrics such as P99 require sufficient per-operation observations: quantiles of a few whole-process runs are not request P99. State arrival model, offered load, and queueing coverage. Do not let a load generator slow its arrival rate with the service and hide queueing latency.

Alternate/randomly interleave A/B runs under matched conditions. For near-noise gains, increase independent repetitions and investigate layout, background load, frequency, and other confounders. Do not cherry-pick best runs or discard unfavorable observations. Internal iterations are not independent experiments. Report throughput and response latency separately.

A slow first call demonstrates one cold/startup condition, not a worst-case bound. Design controlled cold-start, contention, and large-input scenarios for the target. A maximum observed in finite samples is not a guaranteed worst-case execution time. Recheck microbenchmark winners inside the relevant callers and real working set.

## Measure observability costs

When logging, metrics, or tracing appear on the measured path, compare representative disabled, enabled, and sampled configurations. Include argument evaluation/formatting, clock reads, sampling decisions, shared counters, histogram updates, and output handling; disabled output alone does not prove zero work.

Consider cheaper aggregation, deferred formatting, or sampling only when diagnostic coverage and required audit/error information remain adequate. Record the sampling scheme and its effect on rare-event and tail visibility. Cache enablement or configuration only for an interval whose update semantics allow it. Validate the retained change under the deployed observability settings.

## Retain regression evidence

Save revision, inputs/seeds, build/dependency versions, target environment, commands, and raw results. Set regression tolerances from noise and business goals on stable runners; recalibrate after hardware/toolchain changes. Do not judge small cross-machine differences directly. Without a stable runner, deliver a reproducible benchmark rather than a noisy CI gate.

Tool semantics and sources: [sources.md](sources.md).
