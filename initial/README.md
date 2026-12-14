# Where the error enters

> **Development update.** Qwen scored 33/64 on the two-sensor control and 64/64 on matched direct comparisons. The proposed main study is on hold. Read [results](Results.md) and [the next experiment](Followup.md) first.


Start with the [investigation](Investigation.md), [protocol](Protocol.md) and [local audit](Pilot.md). Open instrument.html directly in a browser. It is an analytic example with adjustable testimony, separate from the experiment. No live model is needed to explore it.

## Running the apparatus on Windows

Use PowerShell from this folder. Python 3.12 is the tested interpreter. The runner uses the standard library. Use py or the full path of your Python interpreter, with assertions enabled. No package installation, training, administrator privileges or model download is required for the existing local tags. The optional notebook requires a Jupyter Python kernel. Ollama must be running on 127.0.0.1 port 11434. Check that other inference jobs are idle before starting. Do not stop someone else's job.

### Stage 1 · Model-free validation and review

~~~powershell
py -V
py validate.py
py diagnostics.py --test
py -c "import relay as r; print(*[z['prompt'] for z in r.design(712,1)],sep='\n---\n')"
ollama list
ollama ps
nvidia-smi
New-Item -ItemType Directory -Force runs
~~~

Review synthetic prompts, opposing sensors and output order against Protocol.md. The generator has no LLM judge. The model sees the prompt field alone in a single user message. Estimated storage is under 20 MB per reader for these short logs. Reserve 100 MB for working copies. No CUDA development environment is needed. Report actual resident memory, offload and context from ollama ps.

### Stage 2 · Engineering and qualification

~~~powershell
py relay.py pilot runs/p1.jsonl
py relay.py pilot runs/p2.jsonl
py relay.py mirror runs/mirror.jsonl
py -c "import json,pathlib; read=lambda p:[json.loads(x)['choice'] for x in pathlib.Path(p).read_text().splitlines()[1:]]; a,b=map(read,['runs/p1.jsonl','runs/p2.jsonl']); print('identical',sum(x==y for x,y in zip(a,b)),len(a),len(b))"
py relay.py qualify runs/qualification.jsonl
~~~

Each new filename must be unused. Pilot and mirror run 20 calls each. Mirror exchanges A and B. Inspect invalid count, menu bias and response stability. Qualification runs 320 calls including 64 direct comparisons, requiring at least 52 correct across givenH and givenL for the proposed strong interpretation. These are development observations only. Read the gates in Protocol.md before advancing. On a busy machine, defer further calls and retain the partial log. No background loop or automatic resubmission is installed.

### Stage 3 · Freeze, register, collect

Create an OSF registration or equivalent immutable dated archive covering the research question, threshold and rationale, all design decisions in Protocol.md, qualification results, raw code, file hashes, machine metadata, stopping plan and new seed. Generate the seed once and record it. The confirm command checks that an identifier is supplied but cannot verify an external registration. Never use a placeholder or a pilot seed. Preview and register the design hash before collection.

~~~powershell
$seed = py -c "import secrets; print(secrets.randbelow(2**31)+10000)"
$seed
py -c "import relay as r; print(r.sha(r.encode(r.design(int('$seed'),256)).encode()))"
Get-FileHash relay.py,validate.py,diagnostics.py,Protocol.md
~~~

After registration, restore the registered seed if the shell has closed. Keep each model in its own file. The second command below belongs to analysis, after successful completion.

~~~powershell
$registration = Read-Host 'Enter archived registration identifier'
py relay.py confirm runs/qwen.jsonl --seed $seed --registration $registration
py diagnostics.py runs/qwen.jsonl
~~~

For a secondary replication repeat the gates with --model granite4:3b and new filenames, then use the same registered design seed and a separate output file. Reserve comparative analyses in advance. Never launch both models together. The budget is 2,940 calls per model including development. Each call requests at most eight generated tokens. The main run has a 20,480-token output cap in aggregate. At 160 input tokens per prompt, plan for about 410,000 input tokens. Runtime scenarios and limitations are in Pilot.md.

### Stage 4 · Data and analysis

The JSON Lines header records phase, seed, model, manifest digest, template/system hashes, model details, server and Python versions, script hash, options, registration ID and generated design hash. Each subsequent record includes the following.

| Fields | Meaning |
|---|---|
| i, j, cell | zero-based block, absolute request index and condition with H/L suffix |
| h, l, f, cap, q | high and low rates, direct baseline, upper comparator, actual comparator in integer percent |
| x, pos, style, reverse, first | panel majority, zero-based minority position, introduction, sentence-order and direct-first flags |
| p, answer, prompt | panel-only posterior on 0–1 scale, optimal final label, exact submitted text |
| raw, choice, seconds, metrics | returned content string, scored A/B/? symbol, wall seconds and selected server fields, durations in nanoseconds |

Use diagnostics.py on complete files only. It regenerates the design, verifies the keyed fields and reparses responses. Separately check hashes against the registration, record logs of aborted attempts and review missingness and runtime by block. The notebook includes a synthetic example and defaults to the completed Qwen pilot. No pilot answers enter the primary analysis. Do not run Python with -O, which disables test assertions.

### Stage 5 · Repository and publication

The flat folder is a working repository seed. Keep relay.py, validate.py, diagnostics.py and analysis.ipynb at its root. Move snapshots and their matching partial logs together into an archive when updating links. Keep runs/ private until audited. Add a public data/ directory with read-only de-identified JSONL, checksums, data dictionary, versioned decisions and a deviations log. Include a CITATION.cff, minimum Python version, OS and driver record and one continuous-integration job running both model-free checks. Select an explicit code license such as MIT and a separate data license after rights review. Do not redistribute weights or local personas.

Publish a tagged source release and permanent data archive with a DOI. Write the report around the full transition table, primary interval and failure cases. Compare the findings against the four nearest papers before making novelty claims. Archive a null result under the same title and report every protocol change. An appropriate first venue is a reasoning or evaluation workshop, with a fuller cognitive-science submission after transfer controls.

Host instrument.html as a static page beside the methods. Let visitors commit privately to an answer before exchanging the channels. For a future empirical layer, select a block by dataset hash and i, show raw prompt and choice on demand, and visibly distinguish calculated probabilities from recorded actions. Never interpolate responses for untested slider values. Keep the public display read-only and independent of data generation. No publication, remote repository or registration has been created.

