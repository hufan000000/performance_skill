# Heterogeneous Workloads and Offload Evaluation

Map actual dataflow: input -> host preparation -> device transfer -> device compute -> synchronization/return -> downstream consumption. Separate one-time initialization, compilation, and allocation from steady state.

Evaluate offload using end-to-end time, not only kernel time:

```text
offload cost = host preparation + required transfers + submission
             + device compute + required synchronization + postprocessing
```

This sum applies to serial stages. For pipelines/overlap, measure the actual critical path and steady-state throughput without double-counting overlapping intervals or assuming submission means completion.

Match inputs, output semantics, precision, batch size, and completion boundaries. Use supported device completion/event mechanisms; host submission duration is not device execution duration. Report kernel, transfer, and end-to-end results separately.

Evaluate fewer round trips, device-resident data, batching, and reusable buffers first. Larger batches may help throughput while harming latency. Respect the primary metric and account for capacity, shared bandwidth, contention, and small-input fixed costs.

Apply the same cost-screening method to host preparation, launch counts, layout conversion, and device allocation. Consider bulk submission, reusable workspace, and device-resident data only with explicit buffer ownership, stream dependencies, concurrent-use rules, and peak-memory limits. Precomputed metadata must remain valid for the matched shape/layout/configuration; scratch buffers cannot be reused while asynchronous consumers still access them. Check graph/fusion construction and specialization costs against expected reuse.

These are adaptations of general software principles, not GPU results established by the Performance Hints article. Validate them with device timelines and end-to-end measurements using the relevant device guide.

With tiered memory or unified addressing, record actual residency, accessors, migration triggers, and migration volume. A shared address/pointer proves neither zero copying nor zero migration. Validate residency/overlap with runtime evidence. Include layout conversion costs and bandwidth shared by host, devices, and other tasks. Research pointers are in [sources.md](sources.md); experimental libraries and simulated hardware are not deployment support.

Without a guide, toolchain, or hardware, deliver candidate hotspots, data volume, precision/capacity requirements, cost hypotheses, and a validation plan. Theoretical peaks and CPU microbenchmarks do not prove offload benefits.
