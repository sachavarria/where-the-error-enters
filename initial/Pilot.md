# Local audit and incomplete engineering pilots

> **Development update.** Qwen scored 33/64 on the two-sensor control and 64/64 on matched direct comparisons. The proposed main study is on hold. Read [results](Results.md) and [the next experiment](Followup.md) first.


14 December 2026. Measurements from nvidia-smi, Ollama list/ps, local GGUF manifests and config blobs. IDs below are shortened. Disk sizes are decimal GB. Weight digests and model IDs identify different objects.

| Local tag | Manifest ID | Model blob prefix | Format and disk | Inference implication |
|---|---|---|---|---|
| qwen3:8b | 500a1f067a9f | a3de86cd1c132c | 8.2B Q4_K_M, 5.23 GB | [Qwen3 dense decoder](https://huggingface.co/Qwen/Qwen3-8B), primary reader, thinking disabled |
| granite4:3b | 89962fcc7523 | 6c02683809a8dc | 3.4B Q4_K_M, 2.10 GB | [Micro tag](https://ollama.com/library/granite4:3b), [dense conventional transformer](https://www.ibm.com/granite/docs/models/granite4-0), distinct from Micro-H |
| gpt-oss:20b | 9ba9cc2b4e02 | e7b273f9636059 | 20.9B MXFP4, 13.79 GB | [Sparse mixture of experts](https://huggingface.co/openai/gpt-oss-20b), about 3.6B active per token. Resident weight storage still matters. |
| yiguirro:latest | 92401daea04c | e7b273f9636059 | same model blob | Same template and parameter layer as GPT-OSS, additional 1,726-byte system layer. No separate adapter shown. |

Three distinct weight families are represented. Two are dense transformers. Architecture, training data, post-training, tokenizer, scale, template and quantization are confounded. Never interpret a difference as a causal effect of architecture. The Yigüirro pairing could support a within-weight prompt intervention with matched controls. Its system text is neither needed nor included. The main script excludes GPT-OSS because its reasoning interface and output budget require separate calibration. Do not assign all models the same token budget and call it a fair comparison.

The [Ollama chat API](https://docs.ollama.com/api/chat) provides content, timing and token metadata, with thinking controls and optional token log probabilities subject to runtime support. No layer activations, routing traces, attention tensors or editable KV state are obtained here. A constrained choice is not a probability estimate. Reasoning text would be another output. A future activation experiment would require a hookable backend, compatible weights, a matched behavioral baseline and new memory tests. No such access is needed for this study.

**Machine.** NVIDIA RTX 5080 Laptop GPU, 16,303 MiB reported, driver 616.56. Initial free memory was 2,327 MiB. Qwen was already resident at about 10 GB on GPU with a 32,768-token context. Ollama 0.40.21. The system launcher reported Python 3.14.7 outside the sandbox. Actual scripts ran under bundled Python 3.12.14. The runner requests 2,048 context tokens, but an existing server may retain a larger allocation. No driver, model, service or system setting was changed.

## Attempt log

| Attempt | Planned | Returned | Observation |
|---|---:|---:|---|
| v1, free answer | 80 | 2 | First B for givenL where A was correct. Second began an explanation and hit the eight-token cap. Third request timed out after 120 seconds. |
| v2, JSON enum | 20 | 2 | Both returned valid quoted B. First was wrong on givenL, second correct on separateH. I stopped my client while the next request was outstanding because of continuing load. |

See [v1 partial data](pilot_v1.partial.jsonl) and [v2 partial data](pilot_v2.partial.jsonl). Each file starts with metadata. Their matching pilot_v1.py and pilot_v2.py are archival snapshots, not recommended entry points. Both runs began with the same two problems and neither entered a complete block. No model effect, stability, throughput distribution or superiority of a format can be estimated from this. The pilot does not qualify the reader. A later complete pilot is documented in Results.md. The final runner adds qualification, mirror and abort checks after these attempts.

**Timing.** v2 calls took 20.11 and 57.26 s. Ollama attributed 19.78 and 56.93 s to load duration, leaving roughly .30–.33 s per call outside that field. This field may include scheduling delays. GPU utilization repeatedly reached 98–99%. The source of contention was not established. At .32, 1, 5 or 40 seconds per call, 2,560 requests take about 14 minutes, 43 minutes, 3.6 hours or 28.4 hours respectively. The first scenario is optimistic. Do not extrapolate from token speed alone. Budget 380 additional requests for two pilots, a mirror and qualification per reader. Run one reader at a time in an idle window. Inspect wall times again before registration.

## Validation achieved

An independent sum over all hidden binary assignments agrees with the closed form for 7 × 9 ordered high/low pairs, both directions, all four counts and both dependence structures (1,008 comparisons). A 1,000-block synthetic draw checked action signs and margins across 10,000 calls without model inference. The integration test distinguished a perfect oracle, majority voting and invalid responses and rejected truncated files. The interactive example's JavaScript calculations were exercised in Node with mock controls at f=.80. The live pilots subsequently completed. Visual browser inspection remains outstanding.

