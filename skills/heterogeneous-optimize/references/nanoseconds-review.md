# When Nanoseconds Matter: Full Review and Boundaries

Reviewed 2026-12-07. Traceability for low-latency CPU, queue, and measurement guidance; not required reading for every experiment.

## Sources and coverage

- [CppCon introduction](https://cppcon.org/2024-keynote-david-gross/) and [official video](https://www.youtube.com/watch?v=sX2nF1fW7kI). The talk occurred in 2024; public-video publication is a different date.
- [Official full PDF](https://github.com/CppCon/CppCon2024/blob/main/Presentations/When_Nanoseconds_Matter.pdf): all 123 physical pages were downloaded, text-extracted/read, and rendered for visual review, with key code/charts enlarged. SHA-256: `cd74aff1bc11b771ac893040a33d146dee749bdbc3eb1768850449ce77237427`.
- [Full transcript](https://podcast.josherich.me/podcast/when-nanoseconds-matter-ultrafast-trading-systems-in-c-david-gross-cppcon-2024): read from opening through final Q&A. It is third-party transcription with terminology/negation errors, not a speaker-approved transcript or proof of frame-by-frame video viewing. Cross-check technical constraints against slides and standards/tool documentation.

The official video page exposed an English automatic-caption track, but its endpoint returned no content during this review. The third-party transcript is not relabeled as official captions or the speaker's manuscript.

References below use **physical PDF pages**. Footer numbers skip pages; physical page 88 has footer 91. Original files/transcript/renders remain local temporary review artifacts, excluded from distribution.

## Full talk structure and adopted guidance

| PDF pages | Reviewed topic | Skill consequence |
|---|---|---|
| 1-10 | Background, market risk, hardware/software division | Derive latency budgets from business requirements, not trading examples |
| 11-41 | Order books, stable iterators, allocation disturbance, vector movement/reversal | Record operation/allocation distributions; preserve address/invalidation contracts |
| 42-50 | Post-initialization capture, top-down classification, branches, scoped PMU counts | Coarse diagnosis before detailed events; matched capture scopes and target-specific metrics |
| 51-60 | Access layout, linear search, hot/cold instructions, statically visible calls | Simple algorithms may win; decide from sizes/distributions/generated code |
| 61-72 | Userspace networking, local fan-out, shared-memory protocol | Costs motivate experiments; preserve versioning/deployment/failure handling |
| 73-90 | Bounded single-writer/multi-reader broadcast, variable messages, nonblocking writer, explicit data race | Broadcast differs from work distribution; overwrite differs from reliable delivery; no copying racy examples |
| 91-102 | Comparisons, counter/layout experiments, direct serialization, NUMA ideas | Compare equal semantics; reduce synchronization traffic/copies while preserving ownership |
| 103-111 | Rare actions inside busy polling, tracing, XRay, regression audits | Sample share differs from business importance; scope/overhead/regression checks |
| 112-123 | Shared working sets across workers, conclusions/references | Recheck deployed concurrency rather than extrapolating single-process results |

## Corrections and additions to the secondary article

1. **Queue semantics:** all readers receive the same messages. This is not a work-stealing/task-distribution queue. Producers do not wait; slow readers may be overwritten. The example detects overflow and fails rather than guaranteeing durable delivery. Pages 73-90.
2. **Counters:** both are producer-written and consumer-read, unlike conventional producer-tail/consumer-head ownership. Cached write counters reserve potential overwrite ranges; completed data is still published separately. Pages 84, 93-96.
3. **Language-level race:** page 88 explicitly marks ordinary copy/overwrite conflicts. Discarding/terminating afterward does not remove the C++ data race. [P1478R5](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/p1478r5.html) discusses atomic byte copying; it does not prove the API exists in the installed library. Atomic reads alone do not fix conflicting ordinary writes.
4. **Alignment:** cache-line counter isolation and payload alignment are different experiments. Do not pad every message to a cache line. Pages 84, 95, with additional oral explanation.
5. **Benchmark conditions:** pages 89-90 specify EPYC 9474F, low-latency tuning, 73-byte messages, and an 8 MB queue. Page 97 compares reader counts; no implementation wins universally. These are examples, not promised project speedups.
6. **Q&A boundaries:** the transcript discusses hybrid search, mixed SoA/SIMD results, durability, and shared-memory risks. The queue is not a persistent log and does not establish superiority to RabbitMQ/Linux message queues.

Exclude trading-specific knowledge, fixed nanosecond budgets, full illustrative implementations, and system-tuning recipes. Executable conclusions are incorporated into the CPU and measurement guides.
