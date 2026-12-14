# Exploratory results | 14 December 2026

**Hold confirmation.** Qwen missed the numerical qualification threshold. The strongest result so far is an exploratory within-item contrast. Read [the follow-up design](Followup.md) before running more trials.

| Qwen3 8B condition | H correct | L correct | Pattern |
|---|---:|---:|---|
| Shared unanimous | 32/32 | 0/32 | Always chose the panel |
| Separate unanimous | 32/32 | 32/32 | Always chose the panel |
| Shared split | 12/32 | 12/32 | No net change |
| Shared with stronger opponent | 0/32 | 0/32 | Always chose the panel |
| Equivalent two direct sensors | 20/32 | 13/32 | Chose B on 63 of 64 |
| Simplified percentage comparison, added after inspection | 32/32 | 32/32 | Both letters used equally |

These are 32 development blocks, 320 primary-format requests and 64 later simplified requests. The reader failed all 32 complete patterns. The two-sensor threshold was 52 of 64. It scored 33. No significance or confirmation claim follows. In particular, these data cannot establish a preference for independent evidence, inability to reason probabilistically, or the absence of a representation of shared origin. A simple rule choosing a unanimous panel regardless of accuracy reproduces much of the behavior. Label and prompt effects are substantial.

### Engineering record

During a later window of lower contention both readers completed the two-block pilot, its exact replay and the mirror with no invalid choices. The two original pilot blocks both had B majorities. Both models returned all B on both original and replay. On mirroring, Qwen changed 12/20 choices and Granite changed none. This is why the original two blocks alone are inadequate. The separate copy-and-state audit crossed answer order in the instruction and grammar. Qwen scored 16/16. Granite selected B 14/16 times and scored 10/16. Both labels were technically reachable. Defer Granite as a replication until the interface works reliably.

Qwen's 320 calls took 60.4 seconds with a warm server, about .189 s/call. A linear projection at that rate is about 8.1 minutes per 2,560-call run. The initial contention documented in Pilot.md makes an idle window important. The 60 calls per model and two 16-call audits, 320 qualification calls and 64 simplified calls total 536 completed final-format and audit requests, plus four earlier logged responses. Replays and variations are not independent replications. No data were uploaded.

### Reproduction map

- [Qwen qualification](qwen_qualification.jsonl) and [simplified pairs](qwen_comparison.jsonl) join on i and cell for givenH and givenL. Run diagnostics.py on the former. The latter uses [comparison.py](comparison.py).
- [Qwen pilot](qwen_pilot.jsonl), [mirror](qwen_mirror.jsonl), [replay](qwen_replay.jsonl) and [order audit](qwen_order.jsonl).
- [Granite pilot](granite_pilot.jsonl), [mirror](granite_mirror.jsonl), [replay](granite_replay.jsonl) and [order audit](granite_order.jsonl). Audits use [order_check.py](order_check.py).
- Recompute the headline checks with verify_results.py. Only relay.py-format complete runs support diagnostics.py. Order checks and simplified comparisons have their own lightweight schemas. See their writers for fields.

