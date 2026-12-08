# Fixed Operator-Family Patterns

These are template design conventions, not measured device implementations. Classify actual semantics first, then select a device template. Keep the skeleton fixed and fill constrained expressions, types, indices, and configurations. Registration/matching: [operator-templates.md](operator-templates.md).

| Family | Fixed pattern | Permitted slots | Invariants |
|---|---|---|---|
| elementwise | Nonoverlapping partition -> load -> per-element expression -> tail protection -> store | Inputs/expression, dtype, valid broadcasting indices, validated vector configurations | Explicit output ownership; no assumed in-place/overlap safety; cross-element dependencies need another pattern |
| reduction | Outer-row/block partition -> local accumulation -> fixed tree/hierarchical merge -> store | Axis, map/combine, identity, accumulation/output types, configurations | Identity matches masks/empty sets; floating-point merge order matters; do not reorder nonassociative operations; multistage scratch/completion dependencies explicit |
| norm | Row partition -> statistics -> fixed merge -> normalization/affine transform -> store | LayerNorm/RMSNorm subtype, axes, epsilon, optional gamma/beta, dtype/configuration | Distinct formulas; fixed variance algorithm and epsilon placement; Welford/two-pass approaches are separate skeleton variants |
| attention | Q/K/V tiles -> mask/scale -> online state -> PV/rescale -> final normalization | Supported masks/layouts/head relationships, scale, dtype, allowed tile/stage choices | Specify causal/GQA/MQA, lengths/head dimensions, forward/backward, dropout/RNG; implement only the validated subset |

Standalone softmax is a reduction/normalization pipeline subtype, not a full attention template. See [attention-pipeline.md](attention-pipeline.md). Fusion expressions may be slots, but new dependencies, scratch, RNG, or synchronization require reclassification/a skeleton variant.

## Few evidence-backed variants per device

Partition applicability using measured crossover points: short/medium/long reductions, contiguous/noncontiguous layouts, and sufficient/insufficient outer parallelism. Avoid duplicating code for every exact shape. Specialize only for explained, reproducible differences.

CPU skeletons may fix outer parallelism + inner SIMD + reduction tree; GPU/NPU skeletons may fix mapping + global/local movement + reduction/compute + synchronization. Shared algorithmic intent does not imply identical thread, vector-width, memory, or barrier semantics. Choose parameters only from the relevant device's validated configurations.

Generate an inspectable instance, then check target code/resources. Template reuse does not waive correctness checks; successful instantiation without a device is not hardware validation.
