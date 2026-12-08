# Attention, Softmax, and On-Chip Pipelines

Read for relevant operators only. Methods can transfer across backends; warp/bank/TMA/WGMMA/TMEM and matrix-instruction behavior must be checked for the target. A memory space named local need not have the same physical backing in CUDA and another DSL.

## Distinguish contracts

Standalone softmax must output all probabilities; fused attention can avoid materializing complete score/probability matrices. Reduce unnecessary inter-level traffic, then identify global, shared/LDS, register, or dedicated matrix-memory limits. Matrix multiplication does not automatically imply a Tensor Core bottleneck.

Inspect max, exp, sum, rescaling, conversion, layout movement, and synchronization per row/tile. Exponential/SFU throughput, reduction dependencies, and on-chip bandwidth may matter more than GEMM. Approximate exponentials or less rescaling require measured motivation, a bounded domain, and error checks. Never default to a paper's coefficients, peak ratios, or omitted-update conditions.

## Preserve online-softmax state

Let current-tile `s` already include the required scale/mask. Let `m/l/o` be the previous maximum, denominator, and unnormalized output for the same row. For a tile with valid values:

```text
m_new = max(m, max(s))
a = exp(m - m_new)
p = exp(s - m_new)
l_new = a*l + sum(p)
o_new = a*o + p*V_tile
final_output = o/l
```

These are mathematical invariants, not a directly executable kernel. Handle the first valid tile, all-masked tiles/rows, empty inputs, and nonfinite values according to the contract, avoiding `-inf - -inf`. Convert exponent scales consistently when using exp2. Do not normalize each tile independently and concatenate, or omit previous denominator/output rescaling. Alternative valid state representations still require equivalence reasoning.

Tiles of one row have state dependencies. Interleave independent rows or overlap independent movement/MMA with vector work, but do not assume Max -> Exp -> Sum -> Scale is dependency-free. Accumulation/final-normalization precision comes from the application contract.

## Resource and pipeline experiments

- **Banks:** different addresses in one bank can conflict; CUDA shared-memory reads of the same location can broadcast. Analyze actual instructions/transactions, element widths, and layouts rather than transferring scalar conflict ratios to ldmatrix/WGMMA. Padding/swizzle has costs; producer/consumer layouts must agree.
- **Resources:** larger tiles/stage counts/register allocations/SMEM-TMEM state change residency and parallelism. Record compiler resources, spills, traffic, and time. Larger SRAM, fewer registers, or higher occupancy alone is not success.
- **Buffer handoff:** define each slot's producer, readers, readiness, and last use. Async submission is not readiness; issuing MMA does not release its operands. Establish completion before reuse/release. Double buffering needs prologue, steady state, and epilogue; check future/event syntax for the backend/compiler version.
- **Scope:** standalone softmax can reuse reduction/movement methods, not fused attention's entire IO benefit. Collector reuse, register redistribution, or TMEM paths require target support and inspectable generated code.

## Primary references and scope

- [FlashAttention](https://arxiv.org/abs/2205.14135): IO-aware tiling between HBM and on-chip storage.
- [FlashAttention-3](https://arxiv.org/abs/2407.08608): asynchronous execution and matrix/softmax overlap.
- [FlashAttention-4 authors' article](https://blog.ai.princeton.edu/2026/03/12/flashattention-4-algorithm-and-kernel-pipelining-co-design-for-asymmetric-hardware-scaling/): non-matrix bottlenecks, FMA-assisted exponentials, and conditional rescaling. Relevant mechanisms were checked; performance was not reproduced.
- [CUDA Best Practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html): shared-memory banks/broadcast and resource tradeoffs.

The supplied material's dedicated Softmax Engine/state controller, collector cycle counts, and RISC-V RF-extension proposals are architecture ideas, not existing-device capabilities or software defaults. Its original register/ISA claims were not independently verified. No GPU measurements were performed.
