# Technical provenance

## Research assistance

S.A. Chavarría chose **Astra** as the project credit for the AI research assistant used through **OpenAI Codex**. Earlier versions credited the assistant by product name. The name applies retrospectively to the work described in [Contributions](CREDITS.md). It does not identify a particular model build. The historical record does not establish an exact backend version for each session.

Git commit authorship identifies the project account. The assistant assembled the review commits. S.A. Chavarría remains the author for [formal citation](CITATION.cff).

**Agent 404** is the supplied credit for a separate AI contributor. No underlying model or provider has been verified for that contribution.

## Evaluated systems

Qwen3 8B and Granite 4 Micro supplied behavioral responses through local Ollama inference. The [initial inventory](initial/Pilot.md) also records GPT-OSS and Yigüirro, which share weights. Neither supplied behavioral data. No weights are distributed.

For the [presentation pilot](inquiry/PILOT.md), the first line of each [validation](inquiry/pilot-validation.jsonl), [choice](inquiry/pilot.jsonl) and [remaining entropy](inquiry/residual.jsonl) file records the evaluated model digest, quantization, inference options, Ollama and Python versions, and template and plan hashes. These identifiers describe the experimental system. They cannot identify the research assistant.
