# GPU Sources and Review Scope

Checked 2026-12-07. Relevant official sections and command shapes were reviewed, but this plugin's templates were not run on NVIDIA/AMD GPUs. Latest documentation changes; prefer versions matching the installed toolchain. A guide is not an installed driver or hardware-validated backend.

## Workflow and measurement

- [CUDA Best Practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html): APOD, libraries, transfer costs, and occupancy tradeoffs.
- [Nsight Systems](https://docs.nvidia.com/nsight-systems/UserGuide/index.html): timeline/critical scopes; distinguish NVTX, APIs, and device execution.
- [Nsight Compute Profiling Guide](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html) / [CLI](https://docs.nvidia.com/nsight-compute/NsightComputeCli/index.html): sections/metrics, filtering, replay overhead.
- [HIP Performance](https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/performance_guidelines.html): ROCm optimization loop and resource tradeoffs.
- [rocprofv3](https://rocm.docs.amd.com/projects/rocprofiler-sdk/en/latest/how-to/using-rocprofv3.html): separate HIP/kernel/copy tracing; version-specific formats.
- [ROCm Compute Profiler](https://rocm.docs.amd.com/projects/rocprofiler-compute/en/latest/how-to/profile/mode.html): application replay, kernel serialization, unique output directories.

## Read according to the bottleneck

- [Global Memory Access in CUDA](https://developer.nvidia.com/blog/unlock-gpu-performance-global-memory-access-in-cuda/): explain traffic through coalescing/counters without copying example speedup ratios.
- [Roofline case study](https://developer.nvidia.com/blog/accelerating-hpc-applications-with-nsight-compute-roofline-analysis/): becoming compute-bound does not prove acceleration; measure runtime afterward.
- Event, diagnostics, and hardware references are listed in device guides; complete manuals/example kernels are not copied here.

## Scheduling and attention additions

On 2026-12-07, two user-supplied secondary discussions motivated [CUDA scheduling](cuda-scheduling.md) and [attention pipelines](attention-pipeline.md). Adopted mechanisms were cross-checked against their linked primary references. Original articles were not linked; Channel dumps/hardware experiments were not reproduced. Hardware proposals and fixed resource counts are not execution rules.
