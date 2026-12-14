# What changed when the answer format changed?

**Exploratory.** The question here is whether the original interface supports an interpretation of Qwen's choices. The passive provenance hypothesis remains a separate [proposal](initial/Protocol.md). No new diagnostic observation tests the main eight-choice signature.

## Starting point and predictions

On 32 earlier blocks the reader chose B on 63/64 direct-sensor questions and answered 33 correctly. When told simply to choose the higher percentage, it answered 64/64. That comparison changed instructions, notation, numerical display and semantics at once. A reader that recognizes an implicit decision rule might benefit from an explicit cue. Equally, it might prefer a letter, follow an option position, be sensitive to serialization or emit text rejected by the parser.

We ran [the initial bridge generator](initial/bridge.py) without editing it. Separate tests broadened the controls. See [collection code](diagnose.py), [short answers](diagnostic.jsonl), [output audit](format_audit.py) and [long answers](expanded.jsonl). These results describe one local Qwen3 8B Q4_K_M digest with thinking disabled and greedy generation. All comparisons were synthetic. No sampling from real human testimony occurred.

## 1 · Eight-block pilot

Seed 214031, two opposite correct answers per block, response grammar enforced. Each entry shows correct single choices out of 16 followed by fully correct pairs out of eight. The combined order intervention reverses both the answer instruction and grammar list.

| Evidence layout | Reminder, AB | Reminder, BA | Explicit rule, AB | Explicit rule, BA |
|---|---:|---:|---:|---:|
| Prose | 8 · 0 | 8 · 0 | 8 · 0 | 8 · 0 |
| Table | 9 · 1 | 8 · 0 | 13 · 5 | 8 · 0 |

116 of 128 outputs were B. Pooled paired success was 5/32 with the rule and 1/32 without it, a .125 difference. All of the extra successes were confined to one layout and order. The block differences after averaging over layout and order were 0, .25, .25, 0, .25, −.25, .25, .25. They are not 128 independent observations. A robust effect of making the rule explicit is unestablished. The proposed 128-block follow-up in the historical note has not been run.

## 2 · Disentangle menu, label, evidence and grammar

Three percentage pairs (88.43/80.00, 83.00/71.98, 79.24/67.61) × two alphabets (AB, XY) × two assignments of the higher value × two evidence orders × two textual answer orders × three grammar settings (forward, reversed, absent) × three question forms = 432 calls. The original prose was adapted to two correct-letter assignments, with both percentages rendered to two decimal places. The world question asks which state is more probable. The rule condition adds an instruction to use the more accurate sensor. The readout question asks which letter it displays. All three keys coincide under equal priors and independent symmetric errors. The set was shuffled with seed 9961 after the bridge.

**With the JSON choice constraint**, every AB answer was B (144/144) and every XY answer was X (144/144). For each question form, 48/96 answers were correct. In each form, reversing the textual menu alone, grammar alone or sensor row order alone changed correctness in 0/48 matched comparisons per manipulation. Exchanging which letter was correct changed correctness in 48/48. All 288 answers parsed. Losing outputs in the parser cannot explain this pattern.

This rejects a simple invariant “choose the first listed option” or “choose the last” account for these prompts. It supports a label-specific behavioral regularity within this constrained interface. The introductory state order and alphabet names still covary. The result cannot locate a cause in training, tokenizer, instruction template, model logits or grammar implementation. Grammar order is not equivalent to changing the set of legal next tokens. The order effect in the first arm was observed with tables and a different cue. The prose controls cannot rule out a table-specific interaction.

## 3 · What the parser concealed

For the 144 calls without enforced grammar, the prompt still requests a JSON string. The original strict score requires normal completion and a bare JSON string. **No output passed.** Examination found 116 complete JSON strings inside Markdown fences and 28 truncated explanatory responses. A post hoc parser accepts exactly one such fenced string with no surrounding discussion. It never searches an unfinished rationale for a convenient label.

| Question | Complete fenced answers | Correct among complete | Correct / all requested |
|---|---:|---:|---:|
| World | 21 | 16/21 | 16/48 |
| Rule supplied | 47 | 39/47 | 39/48 |
| Readout | 48 | 31/48 | 31/48 |

The denominator matters. World questions disproportionately elicited unfinished explanation. Treating nonanswers as errors estimates usable performance under the budget. Conditioning on completion selects different items across questions. Neither estimates a pure ability to infer the rule.

The later 256-token run repeated these 144 prompts in their prior relative order. It took 345 seconds versus 122 seconds for the original 560 mixed calls. Every aggregate cell above repeated. Four paired parsed values changed, counting invalid as a value. All 28 unfinished long responses still hit the cap. With the explicit rule, the stronger sensor appearing second gave 24/24 correct versus 15/24 appearing first in this rerun. That descriptive split was examined after seeing the outputs. Repetition is a sensitivity check on the same inputs, not an independent replication.

## 4 · Decision

The evidence does not justify diagnosing inaccessible competence. A constrained policy can produce perfect response compliance and almost no evidence-sensitive choice. Removing the constraint changes both which strings are available and how much text precedes a decision. The original high direct-comparison score does show successful behavior in a particular representation. It cannot tell us which internal operation was available in another.

Before resuming the main protocol, generate fresh, balanced numeric blocks. Independently cross introductory letter order, response menu, alphabet and row order in both prose and tables. Test a neutral renderer returning a number or a sensor ID with a separately checked mapping. Contrast matched explicit-rule and reminder prompts of similar length. Include an uncapped-enough reasoning pilot, report token exhaustion separately and freeze a parser before collection. If comparing answer-token probabilities, first verify full candidate tokenization and access to both scores under the same prefix, without constrained decoding. Do not substitute missing top-k scores with zero. Require accuracy on both labels and both sensor positions on independent qualification items before interpreting a provenance failure. Keep these diagnostics and the active inquiry design on separate tracks.
