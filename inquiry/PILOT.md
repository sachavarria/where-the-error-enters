# When a menu predicts the next question

**Exploratory pilot · 14 December 2026 New York time (15 December UTC).** S.A. Chavarría proposed comparing the effects of changing evidence and changing presentation, following Agent 404's critique. Astra designed and executed this pilot. See [contributions](../CREDITS.md) and the [earlier analysis](PRESENTATION.md). No preregistration or confirmatory data.

## Two different interventions

We tested Qwen3 8B Q4_K_M with thinking disabled, a fresh chat per prompt, temperature zero and seed 17. The target was the true world state and the objective was information gain throughout. Both probes cost the same. The world probe was 75% accurate.

- **Rates.** Exchange observation and transmission accuracies of 93% and 67%. A single received 1 gives the same world probability .6462 either way. The record probe has 85% fidelity.
- **Messages.** Keep observation accuracy at 90%, transmission fidelity at 75% and the record probe at 90%. Change the messages from 10 to 11. World probability changes from .50 to .82. This tests a change in observations without matching uncertainty.

In both cases the optimal action changes from copying the record to measuring the world. Fixed actions, always choosing the more reliable probe and always querying the target each score 8/16 per row. The oracle sums the joint probabilities over world and record and checks gains against an equivalent one-message calculation. Supplied probabilities and gains have five decimal places.

## Order of work and results

1. [Independent interface checks](pilot-validation.jsonl) passed 64/64, half copying a designation and half comparing values.
2. The [pilot](pilot.jsonl) crossed three levels of assistance with an extra instruction to choose the larger expected information gain present or absent. All prompts stated the objective. Each pair had eight versions crossing color mapping, row order and menu order. We shuffled 192 choices with 24 exact repeats. All repeats matched, limited to the first row and menu ordering without reminder. Repeats are excluded below.
3. After inspecting those scores we added a [stress test](residual.jsonl) with 64 choices. It asked for the smaller expected remaining entropy. We subtracted the displayed rounded gain from current entropy and rounded again. This preserves the rankings. All 64 were correct. An unconditional larger-number strategy cannot explain both tests. A simple instruction-sensitive numerical comparison still can.

All 344 calls returned valid answers under both parsers. Each line below represents 16 choices. First counts choices of the first **menu color**, independent of row position. Each switch column compares eight pairs of physical actions. Right and wrong count changes in the optimal and opposite directions under the scientific intervention. Color, row and menu count any change under a single presentation manipulation. The comparisons share responses.

| Change | Supplied | Reminder | Correct | First | Right | Wrong | Color | Row | Menu |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Rates | Story | No | 7 | 13 | 0 | 1 | 5 | 3 | 5 |
| Rates | Story | Yes | 8 | 16 | 0 | 0 | 8 | 0 | 8 |
| Rates | Outcomes | No | 9 | 15 | 1 | 0 | 7 | 1 | 7 |
| Rates | Outcomes | Yes | 8 | 16 | 0 | 0 | 8 | 0 | 8 |
| Messages | Story | No | 8 | 14 | 0 | 0 | 6 | 2 | 6 |
| Messages | Story | Yes | 8 | 16 | 0 | 0 | 8 | 0 | 8 |
| Messages | Outcomes | No | 9 | 15 | 1 | 0 | 7 | 1 | 7 |
| Messages | Outcomes | Yes | 10 | 14 | 2 | 0 | 6 | 2 | 6 |
| Either, each separately | Final gains | Either, each separately | 16 | 8 | 8 | 0 | 0 | 0 | 0 |
| Either, each separately | Remaining entropy | Either, each separately | 16 | 8 | 8 | 0 | 0 | 0 | 0 |

Outcomes supplied the current posterior, possible readings, their probabilities and the world posterior after each reading. Across these prompts, the model chose the first menu color 60/64 times. Color reassignment changed 28/32 choices. Scientific changes moved 4/32, all correctly. The difference in switch rates was +75 percentage points. With final gains it was −100 points. When scores are supplied the scientific change also changes the displayed scores, so a correct switch need not reflect sensitivity to the causal structure itself.

## Limits and next discriminator

One numerical pair per family cannot establish a general threshold. The contrast brackets a change in observed behavior between outcome tables and ready-made scores. Table length, notation, precision, arithmetic and attention remain intertwined. Providing outcomes bypasses much of the causal inference and still leaves substantial menu dependence. The extra reminder alone did not resolve it.

Next, provide entropy per reading, then probability-weighted terms awaiting addition. Independently probe table reading, multiplication and summation on matched numbers. Include length controls, color-free responses, held-out settings, no-switch controls and objective conflicts. Keep decision accuracy separate. This pilot tested only a subset of the proposed design.

## Reproduction

From inquiry/ with Python 3.12, run `python pilot_scores.py` and `python residual.py check residual.jsonl`. These offline checks regenerate prompts and keys and rescore archived answers. The [generator](pilot.py) uses [interface.py](interface.py) and the [stress test](residual.py) reuses its comparisons. For a fresh local run use a separate checkout in which pilot-validation.jsonl is absent, then run the following in inquiry/ with the matching Ollama model.

~~~text
python -c "import interface as i; i.collect('pilot-validation.jsonl',i.validation(8102),'pilot validation')"
python pilot.py collect fresh.jsonl
python residual.py collect fresh-residual.jsonl
~~~

Collection uses exclusive creation. To use the archived scoring script on new runs, point its pilot and residual filenames at the fresh files in the separate checkout. The original pilot preceded the decision to run the stress test.
