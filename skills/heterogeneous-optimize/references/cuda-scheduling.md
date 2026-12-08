# CUDA Submission and Concurrent Scheduling

Read only for multiple streams, context/process contention, submission overhead, or GPU queueing. Use public APIs and timelines as evidence. Channel, TSG, and Runlist are backend implementation concepts, not stable cross-generation CUDA interfaces.

## Identify the blocked layer

| Layer | Evidence to distinguish | Candidate actions |
|---|---|---|
| Host preparation/submission | API time, locks/synchronization, launch frequency, CPU state | Batch, graphs, less repeated preparation; preserve required dependencies |
| Stream/context/work queue | Submission-to-start delay, event/default-stream dependencies, other processes | Map dependencies first; compare submission order and bounded stream counts |
| CTA residency/assignment | Registers, shared memory, block/cluster resources, and active workload | Compare tile/block/resources; measure both isolated efficiency and concurrent throughput |
| Execution inside a kernel | Issue, dependencies, accesses, reductions, compute pipelines | Optimize kernel hotspots rather than substituting host queue parameters |

One stream is ordered. Different streams allow concurrency but guarantee neither overlap nor implicit producer-consumer ordering. Express cross-stream dependencies using correct events; avoid unnecessary whole-device synchronization.

## Connections, processes, and boundaries

Streams are software sequences, not one-to-one hardware queues. Shared queues can introduce serialization. `CUDA_DEVICE_MAX_CONNECTIONS` controls related connection/work-queue configuration, not the stream-count limit. Change it only as a hypothesis supported by a timeline, before launching an independent process. Compare with the original configuration using end-to-end latency, throughput, and memory. Check version-specific values/defaults/scope; do not hardcode 8 or assume larger is better.

Record contexts, processes, MPS/MIG, partitions, and other tenants. Traditional independent-context compute and MPS cooperative submission are different baselines; separate engines and execution modes also matter. Do not generalize to one process running at any instant, or describe MPS as necessarily merging all clients into one ordinary context/TSG. Evaluate sharing/isolation against installed driver/deployment documentation; kernel optimization does not authorize unrelated service changes.

Match inputs, work, and completion boundaries when comparing one task, independent streams, and real multiprocess loads. Report request latency, aggregate throughput, and tails separately. Timeline overlap is not automatically an end-to-end gain. ON_ENG snapshots, utilization, or theoretical concurrency alone do not prove simultaneous kernel execution.

## Sources and exclusions

- [NVIDIA MPS Architecture](https://docs.nvidia.com/deploy/mps/620/architecture.html): streams, work queues, and context concurrency; verify installed-version mechanisms.
- [CUDA Environment Variables](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/environment-variables.html) / [MPS connections](https://docs.nvidia.com/deploy/topics/topic_5_2_4.html): connection settings and false work-queue dependencies.
- User-supplied secondary material discussed GPU channel-to-runlist scheduling without a traceable original article, environment, or dump. It was not a full original-source review. Do not treat 2047/2048 channels, 128 channels/TSG, fixed runlist formats, or register encodings as universal hardware specifications. No BAR0/PRAMIN or runlist-modification workflow is included.
