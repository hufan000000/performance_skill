# Agner Fog Manual: Review and Adoption

Reviewed 2026-12-07. The supplied English `optimizing_cpp.pdf` has 182 pages and a 2026-09-10 cover revision. Its SHA-256 matched the same-day download from [the author](https://www.agner.org/optimize/): `c5edd311cc9c6229c17865cc8563c0e113c8c8ae6eecbf0fdedad0286fa98215`. Chapter numbering differs from the original 2018 Chinese translation; do not mix references.

The review covered contents, version, copyright, and relevant chapters, especially sections 9.3-9.7, 10.7-10.9, 13.3, 14, and 17. It does not endorse every statement on all 182 pages. The original PDF remains local reference material, excluded from distribution. Do not copy the manual or its container implementations into the plugin.

## Adopt within the existing workflow

| Sections/pages | Adoption |
|---|---|
| 9.3-9.7, 83-93 | Use reports/generated code to identify aliasing, visibility, and loop dependencies. Validate LTO/PGO separately; do not add noalias assumptions indiscriminately |
| 10.7-10.9, 100-108 | Evaluate reserve/reuse with predictable size and contiguous matrix storage against access order. Preserve invalidation, lifetime, and memory constraints |
| 13.3, 121-124 | Automatic vectorization first; check dependencies, aliases, alignment, tails, calls, and numerical contracts. No out-of-bounds padding or false noalias promises |
| 14, 138-146 | CPU/OS capability dispatch, per-variant tests, baseline fallback. Separate functional verification from performance on intended targets |
| 17, 170-174 | Microbenchmark and application measurements; controlled cold-start/contention/large-working-set scenarios. First-call timing is not a worst-case proof |

These additions belong to CPU/measurement guidance, not a second main workflow.

## Do not adopt as defaults

- **Volatile and synchronization (9.6, p90):** volatile is not thread safety, atomicity, or a memory barrier, nor a universal guarantee against register use. [GCC Volatiles](https://gcc.gnu.org/onlinedocs/gcc/Volatiles.html) explains the lack of required ordering for ordinary accesses. Shared data needs a correct synchronization model.
- **Inlining guarantees (9.3, p87):** class-body definitions/inline do not guarantee every call is expanded or no out-of-line copy exists. Inspect reports/binaries; see [GCC Inline](https://gcc.gnu.org/onlinedocs/gcc/Inline.html).
- **Const and aliasing (9.6, p90):** a const access path does not prove an object cannot change through another alias/side effect or establish noalias. `__restrict__` is a compiler extension with prerequisites; see [GCC Restricted Pointers](https://gcc.gnu.org/onlinedocs/gcc/Restricted-Pointers.html).
- **Disabling exceptions/RTTI or relaxing floating point (9.5, pp88-89):** evaluate only against program/library contracts and measured benefits. Preserve NaN/Inf, errno, rounding, and determinism requirements; see [GCC Optimization Options](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html).
- **Historical comparisons/implementation details:** the 2026 cover does not mean every experiment was rerun in 2026. Page 83 compares GCC 12.1/Clang 12 and others. Vector growth examples on pp101/103 are not universal library growth factors. C strings, custom containers, alloca, or removing bounds checks are not generic defaults.
- **Timing/deployment flags:** nominal frequency does not convert all TSC ticks to core cycles. Debug symbols do not imply a Debug build. Frame pointers, PIE/PIC, linking, and exception support have deployment/observability tradeoffs; do not disable them together by default.

For deeper instruction/microarchitecture work, consult the corresponding manuals and target CPU documentation. This is not a GPU guide; x86 cache/branch/vector-width assumptions do not transfer directly.
