# Linux NVIDIA CUDA

For CUDA applications and hotspot kernels. Analyze actual library/generated kernels in framework projects before rewriting them manually. Use [GPU measurement](../references/gpu-measurement.md). This guide has not been validated on hardware.

## Environment and baseline

Record GPU model/UUID, compute capability, memory, driver, toolkit, libraries/tools, compilation targets, and visible-device mapping. Distinguish quotas, MIG/MPS, and other workloads; CUDA ordinals need not equal monitoring-tool ordinals. The CUDA version in `nvidia-smi` does not replace `nvcc --version` or actual runtime/library versions.

Use release builds; C/C++ may retain `-lineinfo` for source correlation, but do not benchmark device-debug `-G` builds as release. Evaluate suitable mature implementations such as cuBLAS, cuFFT, or CCCL as baselines.

## Timeline before kernel details

Check installed `nsys --version`, `ncu --version`, and help. Replace application/arguments and use unique report names:

```sh
nsys profile --trace=cuda,nvtx --sample=none --cpuctxsw=none -o baseline_timeline ./app <args>
nsys stats baseline_timeline.nsys-rep
ncu --set basic --kernel-name 'regex:HOT_KERNEL' --launch-count 1 -o baseline_kernel ./app <args>
```

Inspect CPU preparation, GPU idle time, transfers, synchronization, and actual overlap first. Summed kernel durations are not the critical path; a host NVTX region does not automatically imply GPU completion.

For submission-to-execution delays, distinguish host overhead, stream/event dependencies, context/work-queue contention, and CTA residency before blaming warp or compute-unit throughput. See [scheduling](../references/cuda-scheduling.md). For attention/softmax dataflow and multi-engine overlap, read [pipeline guidance](../references/attention-pipeline.md).

Select a real hotspot invocation/range rather than the first cold kernel. Add supported MemoryWorkloadAnalysis, Occupancy, Roofline, or other sections according to the question. Query available sections/metrics rather than collecting everything. Confirm replay safety and attribution for concurrent dependencies or external side effects. Counter collection does not replace end-to-end timing in normal execution.

## CUDA-specific validation

- For single-stream regions, use timing-enabled CUDA events: record start, work, and stop, wait for stop completion, then call `cudaEventElapsedTime` (ms). Define coverage/dependencies explicitly across streams/devices.
- Compare coalescing, shared-memory reuse, blocks, fewer launches, or libraries according to evidence. Higher occupancy may not help; register limits can cause spills.
- Preserve cross-stream dependencies and buffer lifetimes. Check default-stream behavior, async-copy and pinned-memory conditions against the runtime. Observe unified-memory faults/migration rather than assuming no transfers.
- Treat Tensor Cores, lower precision, and fast math as separate experiments requiring hardware support and an acceptable precision contract. Compile for deployment capabilities.
- For memory/synchronization changes, consider `compute-sanitizer --tool memcheck ./app <args>` and relevant racecheck/synccheck runs. Racecheck primarily detects shared-memory hazards, not every global race. Inspect reports; set a nonzero error exit code when integrating checks if necessary.

If counters are unavailable, retain timeline/event evidence and state gaps. Do not automatically change driver permissions, clocks, power, or GPU operating modes.

## Official references

- [CUDA Best Practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html): APOD, libraries, movement, and resource tradeoffs.
- [Nsight Systems](https://docs.nvidia.com/nsight-systems/UserGuide/index.html): timeline, NVTX, and capture commands.
- [Nsight Compute CLI](https://docs.nvidia.com/nsight-compute/NsightComputeCli/index.html) / [Profiling Guide](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html): filtering, counters, replay, and overhead.
- [CUDA Events](https://docs.nvidia.com/cuda/cuda-runtime-api/cuda_runtime_api/group__CUDART__EVENT.html) / [Compute Sanitizer](https://docs.nvidia.com/compute-sanitizer/ComputeSanitizer/index.html): completion timing and correctness-check scope.
