# GPU Measurement and Diagnosis

Use with the relevant device guide. Guidance was checked against official documentation, not validated on target GPUs. Check installed versions and supported capabilities before running commands.

## Define three scopes

1. **End-to-end:** input availability to downstream-consumable output, including required host preparation, transfers, compute, and completion waits. Async submission is not completion.
2. **Device region:** time a selected region using runtime events. Events in one stream cover that stream's ordered work; define dependencies/completion explicitly across streams. Do not sum overlaps or claim one stream's events cover all work.
3. **Profiler capture:** timelines diagnose idle gaps, submissions, copies, and synchronization; counters explain hotspots. Capture may replay work, serialize execution, clear caches, or alter clocks. Remeasure gains in normal execution without the profiler.

Separate cold context initialization, JIT, library algorithm selection, and steady state. Complete warmup and reset inputs consistently. Retain required initialization in startup metrics. Do not synchronize the whole device after every launch merely to simplify timing and thereby change concurrency.

## Choose one experiment from evidence

| Evidence | Candidate and counterchecks |
|---|---|
| GPU waiting for host or many tiny kernels | Reduce preparation/submission overhead; evaluate batching, graphs, or fusion. Graphs reduce submission costs; kernel fusion reduces intermediate traffic. Include construction costs, precision, and register pressure |
| Host-device transfers on critical path | Fewer round trips, residency, coalesced small transfers; verify pinned-memory, async-API, dependency, and hardware conditions before claiming overlap |
| Actual traffic greatly exceeds useful bytes | Check coalescing, strides, layout, tails, and alignment before adding padding |
| Repeated global loads with reusable data | Evaluate tiling/shared memory/LDS; check synchronization, bank conflicts, and residency costs |
| Insufficient parallelism or resource limits | Bounded block/workgroup/tile search; inspect registers, spills, scratchpad, and imbalance. Occupancy/utilization are not independent success criteria |
| Compute, branch, or atomic hotspot | Evaluate libraries, contract-compatible precision, divergence reduction, or hierarchical reduction without removing necessary synchronization |

For multitask workloads, separate queueing and device execution; compare isolated and deployed concurrent loads. More streams, resident CTAs, or stages may increase contention. Attention/softmax also needs exp, reduction, conversion, and state-update analysis; HBM bandwidth or Tensor Core utilization alone is insufficient. Read [attention-pipeline.md](attention-pipeline.md) when relevant.

Match Roofline precision, operation-count conventions, and memory level. Do not combine bytes from one level with another level's peak. Being below a roof does not identify a unique cause.

## Correctness and reporting

Check launch errors and asynchronous completion errors. Cover small inputs, non-tile-aligned tails, boundary sizes, synchronization, and buffer lifetimes. Specify error/determinism requirements; reduction order, FMA, fast math, and lower precision require separate checks. Instrumented/sanitized timings are not release gains.

Report baseline/candidate end-to-end metrics, relevant event timings, transfer volume, peak device memory, precision, and input scale. For multi-GPU work, also check topology, P2P support, and collective costs. Unified addressing, high utilization, and theoretical FLOPS do not prove successful offload.

Sources: device guides and [GPU sources](gpu-sources.md).
