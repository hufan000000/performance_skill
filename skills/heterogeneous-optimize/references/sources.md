# Sources and Adoption Boundaries

Research date: 2026-12-07. This is a cross-year selection, not a complete CppCon survey or a claim of watching every full video. Official conference pages/channel descriptions/materials and tool documentation inform conditional experiments; operational constraints are this skill's synthesis. Target-workload measurements remain necessary.

## User-supplied article

The full pasted [Zhihu article](https://www.zhihu.com/question/486847589/answer/1925001370940990828) was read; its web page could not be retrieved directly. The subsequent review covered all 123 pages of David Gross's [official CppCon 2024 slides](https://github.com/CppCon/CppCon2024/blob/main/Presentations/When_Nanoseconds_Matter.pdf) and a complete third-party transcript through Q&A. See [nanoseconds-review.md](nanoseconds-review.md) for page mapping/limitations. This supersedes the earlier article/abstract-only review.

Adopt workload/allocation distributions, full latency distributions, regression checks, and shared-resource analysis. The slides explicitly flag FastQueue's data race and overwrite-capable broadcast semantics. Distinguish reservation from completion publication. Code/charts were inspected, not compiled or benchmark-reproduced; reported rankings prove neither correctness nor project gains.

## Abseil Performance Hints

The supplied excerpt was compared with Jeff Dean and Sanjay Ghemawat's [official Performance Hints](https://abseil.io/fast/hints), whose displayed revision is 2025-12-16 (checked 2026-12-07). It discusses general optimization within a single binary; it explicitly excludes ML hardware tuning. Review focused on the recommendations and adoption boundaries, not compiling or reproducing the example changes.

Adopt cost-based experiment screening, diagnosis of flat profiles, bulk APIs, workspace reuse, observability costs, and code-size tradeoffs. Existing rules already cover profiling, layout, allocation, and end-to-end validation. The operational conditions in [measurement.md](measurement.md), [the CPU guide](../devices/linux-x86-64.md), and [offload evaluation](heterogeneous.md) are this skill's synthesis.

Do not copy the example implementations or publish their speedup percentages as predictions. Replace fixed cost tables with target-calibrated ranges. Container/view, caching, synchronization, and bounds-check changes require preserved contracts and explicit safety invariants. GPU applications are candidate adaptations requiring independent validation. No article code, full text, or hardware-validated template is added.

## Cross-year mapping

| Primary reference | Adoption |
|---|---|
| 2014 Mike Acton: [Data-Oriented Design and C++](https://www.youtube.com/watch?v=rX0ItVEVjHc) | Layout research pointer; concrete AoS/SoA adoption also supported by the 2025 abstract |
| 2015 Chandler Carruth: [Tuning C++: Benchmarks, and CPUs, and Compilers! Oh My!](https://www.youtube.com/watch?v=nXaxk27zwlk) | Resist compiler-eliminated benchmarks; explain results using CPU/generated code |
| 2016 Chandler Carruth: [High Performance Code 201: Hybrid Data Structures](https://www.youtube.com/watch?v=vElZc6zSIXM) | Consider working sets, locality, and allocation beyond asymptotic complexity |
| 2017 Matt Kulukundis: [Designing a Fast, Efficient, Cache-friendly Hash Table, Step by Step](https://www.youtube.com/watch?v=ncHmEUmJZf4) | Evaluate modern flat/hash designs without extrapolating reported ratios |
| 2020 Emery Berger: [Performance Matters](https://www.youtube.com/watch?v=koTf7u0v41o); author's [Stabilizer research](https://www-plasma.cs.umass.edu/emery/stabilizer.html) | Check environment/layout confounding; research tools are optional |
| 2021 Fedor Pikus: [Branchless Programming in C++](https://www.youtube.com/watch?v=g-WPhYREFjk) | Investigate machine code, distributions, and added work |
| 2022 Sergey Slotin: [Optimizing Binary Search](https://www.youtube.com/watch?v=1RIPMQQRBWk) | Evaluate layout, branches, and SIMD rather than defaulting to one search |
| 2024 David Gross: [When Nanoseconds Matter](https://cppcon.org/2024-keynote-david-gross/) | Full slides/transcript review; broadcast, overwrite, race, and benchmark boundaries |
| 2025 Vittorio Romeo: [More Speed & Simplicity: Practical Data-Oriented Design in C++](https://cppcon.org/2025-keynote-vittorio-romeo/) | AoS/SoA/access experiments with safe expressive abstractions |
| 2026 Laurie Kirk: [The Address is Not The Place: Object Residency in C++26](https://cppcon.org/2026-keynote-laurie-kirk/) | Ask about actual residency/migration; do not assume experimental library/tool support |

Material without verified full content is a research pointer, not evidence of specific demonstrated results. Do not copy talk text or unrelated language-feature catalogs.

## Official execution semantics

- [Google Benchmark](https://google.github.io/benchmark/user_guide.html): result consumption, optimization controls, repetitions/interleaving. `DoNotOptimize` does not prevent internal expression optimization; run statistics do not automatically establish request tails.
- [LLVM XRay](https://llvm.org/docs/XRay.html): instrumentation, runtime, and coverage controls; check installed support and do not call disabled tracing zero-overhead.
- [GCC Function Attributes](https://gcc.gnu.org/onlinedocs/gcc/Common-Function-Attributes.html): consult the installed compiler version; attributes do not guarantee final layout/inlining.

## Compact representation review

[compact-fields.md](compact-fields.md) covers conditional bit-field, narrow-field, and bitmap experiments. C++ working-draft bit-field layout, memory-location, and data-race rules were checked on 2026-12-08. Candidate selection and CPU/GPU tradeoffs are synthesis, not measured performance claims. No user-provided 45% result was reproduced, and no bulk boolean rewrite is authorized by this guidance.

## Manual and GPU references

- [agner-review.md](agner-review.md): supplied 2026 English manual matched the author's checksum; adoption/corrections are scoped to reviewed chapters.
- [gpu-sources.md](gpu-sources.md): official CUDA/ROCm references and profilers; command forms checked, GPU runs pending.
