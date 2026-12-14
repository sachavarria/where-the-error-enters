# Reproducing the record

Use Python 3.12 (tested 3.12.14), UTF-8 and a shell in the repository root. There are no third-party packages for the computational scripts. No network, Ollama or GPU is needed for the audit. Do not use Python -O. The original notebook is optional and needs Jupyter with a Python kernel. The standalone HTML requires a browser with JavaScript enabled. Git attributes disable newline normalization because run headers contain exact source hashes.

~~~powershell
py -3.12 audit.py
py -3.12 acquisition.py
py -3.12 diagnose.py analyze diagnostic.jsonl
py -3.12 format_audit.py analyze expanded.jsonl
~~~

Use python or python3 in place of py -3.12 if appropriate. Run the historical [commands](initial/README.md) from initial/. The historical scripts contain a proposed confirm mode. **Do not run confirmation on the current design.** Registration strings are not externally verified by the runner.

## Fresh exploratory replication

Use an idle local Ollama server on loopback port 11434 with qwen3:8b installed. Check the digest against the first JSON line before comparing runs. The tested Ollama version was 0.40.21, NVIDIA RTX 5080 Laptop GPU, 16,303 MiB. Only one model was requested per call. The new experiment makes 560 requests and the separate output-budget check makes 144. The latter can take several minutes because some completions use the full allowance. The initial timing record shows how severely other workloads can affect wall time. No weights are bundled.

~~~powershell
New-Item -ItemType Directory -Force runs
py -3.12 diagnose.py collect runs/new.jsonl
py -3.12 format_audit.py collect runs/long.jsonl
py -3.12 -c "import format_audit as f; f.report('runs/new.jsonl'); f.report('runs/long.jsonl')"
~~~

The second command's automatic report compares the new long run with the archived short run. The final command pairs the two new runs. Collection opens files exclusively and fails if the filename exists. The programs use one fresh user message per request with no stored conversation, temperature 0, seed 17, thinking disabled and context request 2,048. A seed does not guarantee deterministic inference across backends. Keep all raw rows and record failures before retrying. Never merge a partial file into a fresh run.

## Record dictionary

Every JSONL file has one header. The initial [schema and procedures](initial/README.md) cover relay.py. The short order audit records expected key, displayed order, grammar order and wording style. The simplified audit joins to qualification on i and cell. For archived pilot snapshots use their matching parser. The partial files intentionally fail the complete-run validator.

- diagnostic.jsonl contains the original 128-row bridge arm followed by 432 controls. The header identifies the environment, inference options, relay and runner digests and full plan hash. j is serial order and i is a block index within arm. Bridge cells encode H or L, rule and table are binary and enum is also the displayed order. Controls use correct as the zero-based index in alphabet of the correct label, high_row as the zero-based position of the more reliable sensor, menu=1 for reverse textual option order, enum for grammar order or null for unforced output, and question for the task wording. Raw is the returned content string. Metrics include the finish reason, UTC time and token counts. The only model input derived from each row is prompt plus the optional format constraint.
- expanded.jsonl reuses the 144 unforced prompts in the same relative order, with 256 generated tokens allowed. Join by exact prompt and row sequence. reason, tokens and created are server outputs. Seconds are client wall time. Strict and wrapper-aware scores are computed from raw content. Do not interpret an incomplete answer as a vote.
- Hashes cover released bytes and record integrity within this package. They do not authenticate the provider or establish when a hypothesis was conceived. Full server traffic, private reasoning, system texts and weights were never part of the released observations. Verify any newly collected logs for local paths and personal metadata before sharing.

## Audit boundaries

The offline audit checks exact historical file hashes, matching source IDs, answer-key regeneration, parsing, row counts, selected aggregates, relative documentation links and two independent ways of computing expected information. The historical numerical checks include 1,008 latent-state comparisons and 10,000 generated rows. The initial 256-block power calculation is conditional on independent generator draws and a fixed policy. Its 10% milestone was a proposed research decision. It was never a validated diagnostic of reasoning. The pilot Wilson intervals printed by historical scripts have no confirmatory standing. An experiment on three numerical pairs has three numerical pairs, however many times their formatting changes.

## Inquiry extension

Run python verify.py in inquiry/ to regenerate the experimental keys, compare both response parsers and evaluate fixed strategies and paired transitions. See [the trial dictionary and live replication instructions](inquiry/README.md). The root audit includes this test. Only model-free verification is required to inspect the release.
