---
name: heterogeneous-optimize
description: Diagnose and optimize Linux application performance with measured baselines and end-to-end validation. Reuse validated device-specific operator templates with bounded parameters for elementwise, reduction, norm, and attention. Includes x86-64 CPU, NVIDIA CUDA, and AMD ROCm/HIP workflows. Device-specific results require a compatible target environment.
---

# Heterogeneous Performance Optimization

Improve real workloads within correctness, precision, compatibility, and resource constraints. Default to Linux x86-64. Do not assume other devices, tools, or remote execution are available.

## Select the relevant guide

Identify the execution environment, deployment device, language, and build system. Record the host and target separately.

- Linux x86-64 CPU: read [devices/linux-x86-64.md](devices/linux-x86-64.md). C/C++ compiler options apply only to those languages; use the project's tools for other languages.
- NVIDIA CUDA: read [devices/linux-nvidia-cuda.md](devices/linux-nvidia-cuda.md) and [references/gpu-measurement.md](references/gpu-measurement.md).
- Multiple streams, process contention, or delays after submission: read [references/cuda-scheduling.md](references/cuda-scheduling.md) when relevant. For attention, softmax, or fused pipelines, read [references/attention-pipeline.md](references/attention-pipeline.md). CUDA hardware details do not transfer directly to other backends.
- AMD ROCm/HIP: read [devices/linux-amd-rocm.md](devices/linux-amd-rocm.md) and [references/gpu-measurement.md](references/gpu-measurement.md).
- Multiple devices or offload evaluation: also read [references/heterogeneous.md](references/heterogeneous.md).
- Estimating optimization value, diagnosing a flat profile, creating/reviewing benchmarks, or interpreting nanosecond/tail-latency results: read [references/measurement.md](references/measurement.md).
- Other devices/runtimes without a guide: analyze dataflow and potential benefits, but state implementation and measurement gaps. Check version-matched official documentation for device commands/APIs rather than importing another backend's assumptions.
- Compacting flags, small metadata fields, or bitmaps: read [references/compact-fields.md](references/compact-fields.md), including the concurrency and external-layout gates.
- Adding device support: follow [references/add-device.md](references/add-device.md) and update this routing.

Load only references relevant to the task. For client-specific entry points, see [references/agent-interfaces.md](references/agent-interfaces.md).

## Reuse device-specific operator templates first

For concrete operators, follow [references/operator-templates.md](references/operator-templates.md) and inspect the [template index](assets/templates/index.json). Match device/toolchain, operator semantics, dtype/accumulation precision, shape domain, layout/stride, and aliasing conditions. Keep a validated template's skeleton fixed; fill only permitted slots and select from bounded configurations. On a miss, use the optimization loop below. The same device model alone is insufficient.

When an optimization on the same device produces a reusable implementation validated for correctness and performance, add its template, applicability boundaries, and evidence to the writable skill repository, then update the index. Unvalidated code is a candidate, not an optimized template. Family patterns are in [references/operator-families.md](references/operator-families.md).

Performance Hints, CppCon, and tool-documentation evidence, including limitations, is recorded in [references/sources.md](references/sources.md). Read it when tracing or extending guidance.

## Optimization loop

1. **Define the target:** infer representative inputs, concurrency, primary metric, and constraints from scripts, deployment configuration, and existing benchmarks. Record scale, operation mix, hit rate, and access skew that could change algorithm choice; prefer actual workload data. Ask for missing critical inputs; label other assumptions.
2. **Establish a baseline:** save revision, build options, environment, inputs, and commands. Use production optimization settings, repeat measurements, and report distribution/variability. Separate startup, steady-state, and cold-cache scenarios as needed. Resolve unstable measurements before changing code.
3. **Locate the bottleneck:** measure end-to-end first, then distinguish compute, memory, I/O, scheduling, locks, transfers, and synchronization using profiling, stage timing, or wait analysis. CPU sample proportions are not automatically end-to-end time proportions. If no leaf dominates, use the flat-profile branch in [measurement.md](references/measurement.md).
4. **Implement one hypothesis:** state evidence -> change -> expected cost reduction. Before a substantial rewrite, estimate operation counts, traffic, and fixed costs using target-relevant ranges; use this to rank experiments, not claim gains. Prioritize less work, then data movement/layout, compiler optimization, parallelism, and instruction-level changes. Apply low-level techniques only to relevant hotspots.
5. **Compare and validate:** verify results and boundaries first, then interleave baseline/candidate runs under matched conditions. Microbenchmarks explain mechanisms; end-to-end results decide retention. Check memory, tail latency, representative cases, and deployment compatibility.
6. **Keep or revert:** require reproducible gains above noise. Retain successful changes with rerunnable benchmarks, environments, and results; follow existing performance-CI rules. Revert only this experiment's changes, preserving user work. Do not claim success with insufficient evidence. Stop when the target is met or added complexity outweighs further gains.

Floating-point reassociation, approximations, overflow behavior, synchronization, consistency, and output contracts are correctness constraints. Never change them silently for speed.

## Results

Report evidence, change/rationale, environment/reproduction commands, baseline/candidate metrics and variability, correctness/secondary metrics, and keep/revert/pending status. Calculate time reduction and throughput gain separately, stating units and sample counts.

Without target access, deliver reproduction commands and pending checks. Local compilation, static reasoning, and simulation are not measured target-device gains. If tools are unavailable, state the evidence gap and use available alternatives; do not automatically change global permissions or system performance settings.
