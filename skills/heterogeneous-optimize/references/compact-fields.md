# Compact Fields, Bit-Fields, and Bitmaps

Read when flags or small integer fields contribute materially to object size, cache traffic, or bandwidth. This is a candidate-selection guide, not a rule to rewrite every boolean. No workload speedup is established here.

## Find candidates

Inspect frequently traversed types and types with many live instances. Count instances and allocation sizes, identify actual field ranges and access frequencies, then measure layout on the deployment compiler/ABI. Ordinary bool size is implementation-dependent; common Linux x86-64 implementations use one byte. A one-bit member does not imply a one-bit object or a smaller allocation.

| Candidate | Potential benefit | Required counterchecks |
|---|---|---|
| Several flags in nodes, records, descriptors, or request metadata | Fewer bytes and cache lines per instance | Whole-object size/alignment, padding, shared writers, and address-taking callers |
| Read-mostly configuration or immutable metadata after publication | Dense storage with limited update overhead | Safe initialization/publication, actual scan frequency, and extraction costs |
| Small enums, states, or tagged metadata | Store only the required state domain | Every enumerator, sentinel, unknown/error state, ABI contract, and future extension policy |
| Bounded counts, lengths, offsets, or indices | Reduce metadata footprint | Proven maximum, intermediate arithmetic, signedness, overflow policy, and fallback for larger inputs |
| Large arrays of boolean properties or membership/visited sets | Dense bitmap; possibly process a machine word at a time | Indexing, tail bits, mutation ownership, sparse versus dense population, and conversion cost |
| Allocator, graph, hash-table, or scheduler metadata | Reduce frequently accessed metadata traffic | Alignment guarantees, special markers, probing/traversal behavior, and hot-write contention |
| Large object pools or contiguous batches near cache/TLB capacity | Smaller stride and fewer pages/cache lines | Actual allocator size class, resident working set, other hot fields, and size crossover |
| Host/device descriptors or transferred flags | Fewer transferred bytes | Explicit portable encoding, both endpoints' decoding costs, transfer granularity, and device concurrency |

Only compress values whose range follows from a maintained contract. For an unsigned domain, count the bits needed for its maximum including sentinels; for signed domains, preserve the full required negative and positive range. Do not narrow floating-point payloads or general pointers as an incidental bit-field optimization. Tagged pointers require a separate, target-specific representation proof and are not a default alternative.

## Choose a representation

- **Native C++ bit-fields:** consider for private in-process integral/enum members with compatible access patterns. Layout, alignment, and bit ordering depend on the implementation. There is no addressable bool object for each flag; callers needing member pointers, non-const references, byte buffers, or direct atomic access need redesign. Ordinary local variables and standalone arrays cannot simply acquire bit-field declarations.
- **Explicit unsigned flag words:** consider when several flags are tested or updated together, when masks are clearer, or when the representation needs explicit bit positions. Account for extraction, preservation of neighboring flags, and invalid bit patterns. Fixed masks alone do not define byte order or a portable external format.
- **Byte-sized fields or reordered fields:** compare as a simpler alternative. Narrowing integers, grouping compatible alignments, or moving cold fields can remove the same padding with cheaper independent writes. Do not apply packed-struct pragmas by default; unaligned access is a separate tradeoff.
- **Separate flag arrays/bitmaps:** compare when operations scan selected properties across many objects. Include indirection, index maintenance, conversion, and operations needing the full object. A bitmap is not automatically better for sparse sets. std::vector<bool> uses proxy-style element access and is not a drop-in replacement for a contiguous bool buffer or independently writable boolean elements.

## Concurrency gate

Identify which thread owns every candidate field, including read/write overlap, initialization, reset, and asynchronous consumers. Adjacent nonzero-width C++ bit-fields form one memory location. Conflicting unsynchronized accesses to different fields in that group can race even when different bits are intended; this includes reading one while another is written. Native bit-fields provide no atomicity guarantee, and volatile does not provide synchronization.

Prefer thread-owned groups, immutable published data, or existing synchronization when compacting. For deliberately shared flags, an explicit atomic unsigned word can provide atomic mask updates, but requires a justified memory order and may introduce serialization. A load followed by a store can lose another writer's update even if both accesses are atomic; use an operation/protocol that preserves the intended combined state. Do not assume the atomic word is lock-free on every target.

Separate memory locations and cache-line isolation are different requirements. A zero-width bit-field separator can split C++ memory locations without isolating cache lines. Packing fields or objects more tightly can worsen false sharing; adding padding can instead be correct for independently hot writers. Partition bitmap updates by storage word, not merely by logical bit. Check the container/runtime's concurrency contract as well.

## Compatibility and safety gate

Inventory public/FFI layouts, aggregate initialization, persistence, serialization, shared-memory consumers, debugging/reflection helpers, pointer/reference use, and compiler/ABI combinations before changing representation. Reordering members may also change construction/destruction order and aggregate initialization semantics. Existing external layouts need an explicit migration rather than silent repacking.

Do not use native bit-field layout as a portable wire, file, CPU/GPU interchange, or MMIO/register format. Define widths, masks, byte order, validation, and format version explicitly when interchange is required. Never infer hardware-register access safety from in-process layout rules.

Test all relevant flag combinations and state transitions, enum sentinels, range limits, reset/reuse, serialization round trips, and neighboring-field preservation. For counters, increments and intermediate expressions must be valid before the narrowed value is stored. Do not rely on truncation to preserve the original behavior. Padding/object bytes are not a semantic equality or hashing contract.

## Measure the complete tradeoff

1. Record before/after sizeof and alignof of the containing type, array stride, instance count, requested/allocation-class size, and live/peak memory as applicable. Use compiler layout reports or a supported layout inspection tool. Do not apply sizeof or offsetof to an individual bit-field.
2. Compare original layout, straightforward reordering/narrowing, and the most relevant packed representation as separate experiments. If object/allocation size is unchanged, investigate any benefit rather than attributing it to memory savings.
3. Inspect hotspot-generated code for extra extraction, read-modify-write sequences, dependencies, lost vectorization, and boundary-straddling accesses. Read-mostly scans and frequent independent writes can favor different layouts.
4. Measure representative single-thread and deployed multithread workloads, with both fixed item counts and clearly labeled memory-capacity comparisons. Include cache-resident and larger working sets, real write ratios, memory traffic, supported cache/TLB evidence, contention, and end-to-end latency/throughput. More items per cache line can help bandwidth and simultaneously hurt writer isolation.
5. Run suitable correctness and concurrency checks separately from release timings. Retain only reproducible end-to-end gains with the required semantics. A reported 45% improvement from another workload is a hypothesis prompt, not an expected outcome.

For GPU workloads, compare explicit packed buffers against the original layout using actual transfer transactions, coalescing, word ownership, unpacking cost, registers, and kernel/end-to-end times. Host and device compilers need not agree on native bit-field layout. These are experiments, not validated GPU templates.

## Sources and scope

C++ working-draft rules: [bit-fields](https://eel.is/c++draft/class.bit), [memory locations](https://eel.is/c++draft/intro.memory), and [conflicting accesses](https://eel.is/c++draft/intro.races). Representation tradeoffs and measurement procedures above are this skill's synthesis, informed by [Performance Hints](https://abseil.io/fast/hints) and the existing device/measurement guides. Checked 2026-12-08; validate behavior with the project's selected language standard, compiler, ABI, and target. No example implementation or measured target result is included.
