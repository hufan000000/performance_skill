# Adding Device Support

Add a real guide under `devices/`, such as `linux-nvidia-cuda.md` or `linux-amd-rocm.md`, and update the SKILL.md routing. Reuse the common loop rather than duplicating it.

Provide enough information to run and interpret experiments:

1. Scope: OS, model/architecture, runtime, language, and validated tool versions.
2. Discovery: host versus target, visible devices, container/quota constraints, and permissions.
3. Baseline/analysis: reproducible commands, profiler, timing scope, async-completion semantics, and overhead.
4. Evidence-to-action mapping: device-specific hypotheses rather than a generic tricks catalog.
5. Correctness/compatibility: precision, lifetimes, synchronization, capability detection, and fallback conditions.
6. Validation: representative correctness/end-to-end comparisons and untested scope.

Check device APIs/version constraints against current official documentation and retain relevant source links. Mark hardware support validated only after actual toolchain/device checks; examples or documentation are not an implemented backend.

Capture reusable operator results using [operator-templates.md](operator-templates.md). Device guides hold common constraints; templates hold fixed skeletons, slots, bounded configurations, and measured applicability. Do not copy individual kernels into device guides.
