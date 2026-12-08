# Linux AMD ROCm/HIP

For ROCm/HIP workloads on AMD GPUs. Use [GPU measurement](../references/gpu-measurement.md). Guidance was checked against official documentation but has not been hardware-tested. Similar CUDA/HIP APIs do not justify copying NVIDIA performance parameters.

## Environment and baseline

Record model, gfx architecture, actual wavefront size, memory, driver, ROCm/HIP, libraries/profilers, targets, and visible-device mapping. Cross-check `rocminfo`, `amd-smi static`, `hipcc --version`, and runtime information. Record CPU host, GPU target, and container constraints separately.

Verify GPU/tool compatibility for installed versions. CDNA/RDNA execution and memory details differ; hardcode neither CUDA's 32 nor a universal AMD wave size of 64. Use release builds and evaluate suitable rocBLAS/hipBLAS, rocFFT/hipFFT, or rocPRIM implementations first.

## Timeline and kernel analysis

Check `rocprofv3 --help` and `rocprof-compute profile --help` locally. Do not mix historical rocprof/Omniperf options with newer tools.

```sh
rocprofv3 --hip-trace --kernel-trace --memory-copy-trace -- ./app <args>
rocprof-compute profile --name baseline_kernel_run1 -- ./app <args>
```

The first command traces host APIs, kernels, and copies; `--hip-trace` alone does not guarantee the latter two. Export/view supported timeline formats for the installed version; do not hardcode changing filenames or assume CSV defaults. Add ROCTx regions if useful.

Use the second command or appropriate filters only after finding hotspots. Keep unique report directories rather than overwriting previous evidence. Inspect available Roofline, memory, LDS, VGPR/SGPR, spill, and wave-residency metrics.

`rocprof-compute` may rerun applications and serialize same-GPU kernels across streams during counter collection. Confirm input reset, side-effect safety, and concurrent dependencies. Profiled durations do not represent uninstrumented parallel benefits. Check version-specific collection for multiprocess/MPI workloads.

## HIP-specific validation

- Use timing-enabled HIP events for single-stream regions, wait for the stop event, then call `hipEventElapsedTime` (ms). Define cross-stream/device coverage; end-to-end host timing still needs an explicit completion boundary.
- Evaluate workgroup/block size, LDS tiles, registers, and actual wave size together. Do not copy CUDA parameters; occupancy gains may sacrifice registers/locality.
- First reduce round trips, unnecessary global traffic, and atomic contention. Then evaluate LDS reuse, coalescing, stream overlap, graphs, or fusion. Async APIs/more streams do not guarantee overlap or acceleration.
- Preserve barrier participation, atomic scopes/order, and buffer lifetimes. Check launch returns and asynchronous completion errors. Use diagnostics supported by the target/version rather than assuming host ASan/TSan covers device code.
- Treat matrix instructions, mixed precision, and fast math as contract-dependent experiments. Test non-tile-aligned boundaries and numerical errors.

State unsupported tools/permissions/counter evidence and retain available timings/traces. Do not automatically change sysfs permissions, performance levels, clocks, or user groups to enable collection.

## Official references

- [HIP Performance](https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/performance_guidelines.html) / [Hardware Implementation](https://rocm.docs.amd.com/projects/HIP/en/latest/understand/hardware_implementation.html): execution model and resource judgments.
- [rocprofv3](https://rocm.docs.amd.com/projects/rocprofiler-sdk/en/latest/how-to/using-rocprofv3.html) / [Compute Profiler](https://rocm.docs.amd.com/projects/rocprofiler-compute/en/latest/how-to/profile/mode.html): traces, counters, replay, and serialization.
- [Async Execution](https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/hip_runtime_api/asynchronous.html) / [Events](https://rocm.docs.amd.com/projects/HIP/en/latest/reference/hip_runtime_api/modules/event_management.html) / [Debugging](https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/debugging.html): synchronization, timing, and diagnostics.
