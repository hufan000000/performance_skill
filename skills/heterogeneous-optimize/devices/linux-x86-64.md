# Linux x86-64 CPU

## Environment and measurement

Record CPU model, available ISA, kernel, compiler, thread count, container quotas, affinity, and other effective constraints. Use `uname -a`, `lscpu`, and build output as appropriate. Visible host cores are not necessarily usable resources.

Reuse project benchmarks. For C/C++, retain production optimization settings and `-g`; do not compare release performance using Debug or sanitizer builds. Run sanitizers separately for correctness when useful.

Command templates; replace application and arguments:

```sh
perf stat -r 5 -- ./app <args>
perf record -g -- ./app <args>
perf report
```

Make inputs, output files, cache state, and external state repeatable. Measure services under representative requests rather than treating startup as steady state. Select stack unwinding appropriate to the binary/tool; missing stacks do not mean missing hotspots.

Add cycles, instructions, branch, and cache events only as needed after checking PMU support and valid counts. Inspect multiplexing, lost samples, and virtualization limits. IPC/cache-miss rates support hypotheses, not unique root causes. CPU samples omit off-CPU waits; combine them with stage, scheduling, lock, or I/O measurements.

For CPU-bound work with suitable PMU support, start with supported top-down categories: frontend/backend limits, speculation loss, and retiring. Then investigate relevant events. Do not copy metric names across Intel/AMD/generations. Match sampling and counting scopes when excluding initialization. External attach/fork/exec has startup latency and cannot guarantee coverage of short regions; rare nanosecond events may need region timing. See [the original case review](../references/nanoseconds-review.md).

## Choose changes from evidence

| Evidence | First experiments |
|---|---|
| Repeated computation or excessive complexity | Algorithms, reuse, batching, mature libraries |
| Allocation, copying, or poor locality | Fewer allocations/copies, contiguous layout, smaller working sets, sequential access |
| Lock contention or scheduling overhead | Less shared writing, larger tasks, thread-count tuning, false-sharing checks |
| I/O/network waits | Coalesce requests, buffer, reduce round trips, then evaluate pipelining |
| Compute hotspot not vectorized | Compiler reports, aliasing, and loop dependencies before explicit SIMD |

Evaluate optimization levels, LTO, and PGO as separate experiments rather than enabling them together. PGO workloads must represent deployment. Inspect generated code only for relevant hotspots.

For failed vectorization, inspect reports, aliasing, dependencies, call boundaries, alignment, and floating-point constraints. Use `__restrict__`/alignment assumptions only when true. Cover empty inputs, vector tails, unaligned addresses, overflow, and precision; never handle tails through out-of-bounds loads. Provide test controls for supported multiversioned implementations and baseline fallback. Dispatch must check CPU and OS state support, with thread-safe initialization. See [manual review](../references/agner-review.md).

## API, storage, and specialization experiments

Use these when profiling identifies repeated boundary or storage costs; preserve public contracts and keep implementation changes within existing encapsulation where practical.

- **Bulk operations:** amortize repeated dispatch, locking, validation, decoding, or allocation. Check partial failures, ordering, cancellation, backpressure, lock hold time, and batch latency; locking once for a large batch may worsen contention.
- **Caller-supplied workspace and views:** reuse bounded scratch storage or already-computed metadata when ownership and concurrent reuse are explicit. Non-owning views require valid lifetimes, correct extents, and async completion ownership; they do not by themselves remove an existing copy. Do not introduce a dependency or change a public API solely to use a preferred view/container type.
- **Preallocation, caching, and inlined storage:** size from observed distributions, include high-water memory retention and initialization/destruction costs, and define cache invalidation. Inlined capacity enlarges every object; reserve and reuse are not unconditional wins. Preserve address/iterator guarantees and check integer range and alignment before compacting layouts.
- **Specialization and code size:** specialize a proven common case with an equivalent fallback. Compare runtime and generated text size, especially for templates, unrolling, and inlining. Share type-independent implementation or move cold paths out of line when evidence supports it; consider build time and instruction-cache pressure rather than treating more specialization as inherently faster.
- **Safe fast paths:** validate untrusted inputs at a defined boundary and document the invariants that subsequent code relies on. Remove redundant checks only when those invariants prove safety for every path and mutation. A checksum, a debug assertion, or successful earlier inputs does not establish bounds or lifetime safety. Index byte lookup tables through a nonnegative byte representation and prove the index range; verify empty inputs and the complete byte domain where relevant. Remove internal synchronization only when every caller's ownership/synchronization contract remains valid.

## Conditional hotspot experiments

These are candidates, not global rewrite rules. Sources are in [sources.md](../references/sources.md).

- **Containers/search:** check ordering, stable addresses, iterator invalidation, and mutation requirements before comparing contiguous, node, flat, or hybrid structures. Test actual sizes, hit rates, and operation positions. Linear search, binary search, and reversed storage have different crossover points; do not replace every map with a vector.
- **Layout:** compare AoS/SoA, hot/cold fields, or compact indices for batch operations accessing selected fields. For flags, narrow enums/integers, bit-fields, and bitmaps, read [compact-fields.md](../references/compact-fields.md) to screen layout, range, concurrency, and ABI constraints before changing representation. Include conversion, other-field access, and maintenance costs. Prefer existing libraries; specialized algorithms need explicit domains, boundary tests, and maintainable benefits.
- **Branches/dependencies:** compare branched/branchless versions when misprediction has measured cost. Branchless code may add work, traffic, or dependency chains. No source-level `if` does not imply no machine-code branches; CMOV does not guarantee speed.
- **Instruction working set/abstractions:** investigate inlining growth, indirect calls, type erasure, and cold code only in relevant hotspots. `[[likely]]`/`[[unlikely]]` are hints, not layout guarantees; check compiler-specific `cold`/`noinline`. Validate PGO and manual hints separately. Do not globally remove `std::function`, virtual calls, or safe abstractions.
- **Concurrency/shared resources:** specify SPSC/SPMC/MPSC/MPMC, ownership, capacity/backpressure, ordering, and delivery semantics. Lock-free does not imply low latency. Verify memory order, visibility, lifetimes, and tail latency when caching counters or batching publication. Weigh padding/alignment gains against footprint growth.
- **Whole-machine interference:** compare isolated and deployed concurrent loads when relevant; check shared LLC, bandwidth, NUMA, and SMT. Multicore slowdown is not automatically L3 contention. Preserve failure handling, isolation, and deployment constraints when evaluating shared-memory IPC or kernel bypass.

If perf cannot explain call frequency/timing, consider scoped timing or Clang XRay. XRay needs supported tooling/runtime and an instrumented build. Confirm actual function coverage and measure tracing-disabled/enabled overhead separately. Consider PAPI only if already available or region counters justify the dependency.

Broadcast queues and queues delivering each message to one consumer are not interchangeable by throughput rank. In the talk's FastQueue, both shared counters are producer-written reservation/completion positions; slow readers can be overwritten. Cached reservations are not delayed completion publication. The slides explicitly identify races between ordinary memcpy reads and overwrites: later checks, retries, termination, or extra fences do not legalize conflicting nonatomic accesses. Do not transplant the illustrative implementation; require justified ownership/synchronization.

## x86 constraints

- Target the deployment ISA; do not distribute `-march=native` binaries blindly. Keep and test baseline fallback for multiversioning.
- Wider SIMD need not improve end-to-end performance; consider size, tails, bandwidth, and CPU behavior.
- Do not enable `-ffast-math` by default, rely on undefined behavior, or replace compiler optimizations with shifts/tables/assembly by intuition.
- Prefer reliable benchmarks or monotonic clocks. TSC ticks are not actual core cycles and must not be converted using nominal CPU frequency.
- Pin single-thread microbenchmarks only to available CPUs; retain sufficient cores for multithread work. Record load, frequency, and thermal state. Do not automatically change governor, SMT, NUMA, or clear system caches.
