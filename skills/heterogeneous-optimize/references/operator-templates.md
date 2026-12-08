# Device Operator Template Reuse and Capture

For repeated operator development, reuse on the same device, or explicit template-capture tasks. Family patterns: [operator-families.md](operator-families.md). Templates are code assets with contracts/evidence, not lists of tricks.

## Match and fill bounded slots

1. Filter the [index](../assets/templates/index.json) by device key and family. No entries means no available template; do not claim a match.
2. Check semantics/signature: input count is only a clue. Also match expression, axes, mask/epsilon/scale meanings, precision, in-place/aliasing, layout/stride/broadcasting, empty inputs, and boundaries. Normalize shape to outer rows/reduction width or equivalent dimensions; check domain relationships.
3. Device name alone is insufficient. Check architecture/ISA, validated runtime/compiler/library versions, visible resources/partitions, and required capabilities. Separate compatible execution from measured performance. Unknown/unmet prerequisites prevent automatic selection.
4. Read only selected manifests/code/needed evidence. Choose overlapping matches from comparable workload evidence. Without comparable results, test a few compatible candidates rather than guessing fastest from names/revisions.
5. Fill only allowed expressions, legal indices, input/output/accumulation types, and shape/stride parameters. Select tile/row/unroll/stage settings from bounded allowed configurations. Record template id/revision/source hash, slot values, and configuration. Preserve the call interface.
6. Keep mapping, transfers/synchronization, reduction order, lifetimes, and tail protection fixed. Structural edits, wider domains, or new knobs create a candidate revision and return to the optimization loop; reuse must not disguise an unbounded rewrite.
7. Compile and check representative/boundary correctness after instantiation. Compare actual performance against the existing baseline. Historical evidence is not a measurement of this input. Record necessary fallback explicitly; never silently change semantics/implementation.

For dynamic shapes, check prerequisites at runtime and dispatch to validated branches/fallback. Do not hardcode one example into a general interface. Selection depends on workload/device properties, never input answers, evaluation phase, or hidden-test characteristics.

## Asset layout and index

Use `assets/templates/<device-key>/<family>/<template-id>/`. Create directories only for actual candidates or validated implementations, not imaginary device-code placeholders.

| Asset | Required information |
|---|---|
| `manifest.json` | id, revision, status, device/toolchain prerequisites, operator contract/domain, slots, bounded configurations, fixed skeleton, source/validation paths |
| Actual source | Instantiable `.co`, `.cu`, C++, or target-language code; manifest defines placeholder syntax/replacement; never evaluate arbitrary replacement strings |
| Correctness checks/cases | Independent reference/oracle, dtype/error contract, representative/boundary cases, reproduction commands/results |
| Performance evidence | Baseline, source/tool versions, device/environment, inputs/configuration, timing scope, repeated results/noise, resources, applicability, known regressions |

Index `schema_version` is 1. Each `templates` entry needs at least `id`, `revision`, `device_key`, `family`, `status`, and `manifest` (relative to the index directory). Families are elementwise/reduction/norm/attention; extend only when needed. Matching details belong in the manifest; the index provides discovery, not performance proof.

A manifest must specify model/architecture/capabilities; validated OS/language/compiler/runtime/library versions; I/O, layout/strides, aliasing/alignment, shape domain, special values; accumulation/output rounding; allowed slots/constraints; legal knob combinations rather than arbitrary Cartesian products; fixed synchronization/ownership invariants; out-of-domain fallback; source hash/validation records. File organization may follow project tooling, but 'ran on my machine' does not replace this information.

## Lifecycle and invalidation

- `candidate`: unverified code, static/model checks only, or incomplete performance validation. Suitable for experiments, not default optimized-template selection.
- `validated`: instantiated code passed relevant correctness checks on recorded real hardware/toolchain and showed repeatable above-noise gains for its declared workloads/metrics while meeting precision/resource constraints. Bind source hash, configuration, and evidence.
- `retired`: known incorrect, incompatible, or regressed. Retain reasons/replacements; exclude from automatic matching.

After successful reusable optimization on the same device, capture a template without private business data and update the index. Cover only verified configurations/domains; a few examples do not establish unlimited shapes. Changes to source, semantics, compiler/driver, device, or key configurations make new combinations pending validation rather than inheriting evidence. Retain old revisions and negative results.

Capture into the writable skill-source repository. If unavailable, deliver a mergeable template/index package rather than modifying unrelated installation directories. Without a runnable target, provide a candidate/validation plan, never a fabricated validated entry.

The index is currently empty: CPU/CUDA/ROCm guides are not device templates. The earlier GCU softmax had static review and unresolved boundaries; it is not registered as optimized.
