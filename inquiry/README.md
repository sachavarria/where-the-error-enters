# Choosing where to look · exploratory experiment 1

**14 December 2026. No preregistration or confirmation.** This is a one-step choice between experiments. The model did not execute its choice, receive the reading or update afterward. The question was whether its selected action would be optimal under the specified distribution.

## Instrument validation before testing

Earlier constrained answers collapsed onto individual letters. We changed the interface to unconstrained, case-sensitive Blue or Gold, with a single fresh chat message, no JSON grammar, thinking disabled and 24 output tokens. The local Qwen3 8B Q4_K_M digest matches the earlier diagnostic record. Temperature 0, inference seed 17, context request 2,048. Label assignment, row order and menu order vary independently. The strict score strips surrounding whitespace and requires normal termination. A second parser tolerates case, terminal punctuation and optional bold markers. It never searches an unfinished answer for a color.

Before the main calls, [interface.py](interface.py) required ≥95% strict validity and ≥90% correct separately within each task, color, row and menu category. In [64 validation trials](validation.jsonl), copying the READY designation scored 32/32 and choosing the larger supplied gain scored 32/32. The generator shuffled with seed 4201. Copy checks include exact repeats. This validates a basic way to express decisions. It does not validate unsupplied reasoning or rule out label effects in harder settings.

## Design

Use the binary observation → fixed record → transmitted bit model in [the derivation](../ACQUISITION.md). All prompts condition on receiving 1. Query the world directly with accuracy u, or the existing record with fidelity v. The two objectives are expected entropy reduction about the named target and expected improvement in the probability of a correct final classification. The baseline probability is constant across actions, so maximizing final accuracy maximizes the improvement.

- Three high/low channel pairs in percent (95,70), (90,65), (94,62). Exchange their positions. The world posteriors within pairs are .68, .635 and .6056 respectively. The record posterior changes with transmission fidelity. **Only the world comparisons are matched in present uncertainty.**
- Cross the two probe settings (75,85) and (85,75), world versus record targets and both objectives. Eight renderings per condition independently exchange color, row and menu. This yields 384 calls. The same actions and all extraneous presentation choices are held fixed within each reversal pair.
- Add two intentionally selected world cases where the objectives disagree, (a,b,u,v) = (90,90,83,97) and (80,90,75,99) percent. These 32 calls are reported separately. A search over channel and probe rates found these cases before model testing. Neither represents a random sample of tasks.
- [study.py](study.py) permuted all 416 prompts with seed 8045. The oracle in [acquisition.py](../acquisition.py) computes both scores. [verify.py](verify.py) independently enumerates fair states and independent error draws using exact rational masses, then computes information by entropy difference. All keys and numerical gains agree within 10⁻¹². Ties below 10⁻⁹ are retained and excluded from unique-action accuracy. The prompt forces a choice, so tie detection is unmeasured.

## Exploratory observations

All 416 [raw choices](choices.jsonl) completed and parsed identically under both scores. In the factorial set, 48 of 192 accuracy requests were ties. Mean loss relative to the best action on unique cases was .04255 bits for information gain and .01905 probability units for decision accuracy. Repeated renderings are paired controls, not independent replicates.

| Policy | Information gain, correct / 192 | Accuracy improvement, correct / 144 |
|---|---:|---:|
| Qwen | 118 | 114 |
| Always measure the world | 96 | 96 |
| Always read the witness | 96 | 48 |
| Always query the requested target directly | 144 | 96 |
| Choose the higher displayed instrument fidelity | 144 | 120 |
| Always first row or always Blue | 96 | 72 |

Accuracy alone gives an optimistic impression. A policy choosing the higher instrument percentage outscored Qwen on both columns. The comparison does not identify which strategy generated an individual response.

### Matched world reversals

When u=.75 and v=.85, the optimal action moves from witness to world as the higher fidelity moves from observation to transmission. A fixed strategy can achieve one correct answer in every pair. The stronger criterion is to get both right.

| Choice with stronger observation → choice with stronger transmission | Information | Accuracy |
|---|---:|---:|
| Witness → world, correct switch | 0 | 2 |
| World → witness, reverse switch | 3 | 0 |
| World twice | 9 | 8 |
| Witness twice | 12 | 14 |

These 24 comparisons per objective represent **three numerical contrasts × eight renderings**. In the information arm the analogous record-target switches at u=.85 and v=.75 scored 0/24, with a changing record posterior. For the two extra objective-conflict cases, information favors the world and accuracy favors the record. Qwen chose optimally in 5/16 and 13/16 respectively, getting both objectives right in 2/16 matched presentations. For example, at .90/.90/.83/.97 the world probe buys about .05286 more bits, yet the record probe improves expected accuracy by .046 more.

### Interface limits and post hoc control

On the 192 information prompts, changing only the color assignment changed the physical action in 34/96 pairs. Reversing only the menu did so in 34/96, and reversing rows in 14/96. In the accuracy arm, including ties, the counts were 30, 30 and 32 respectively. Thus the new interface resolved output compliance on these trials. It did **not** establish presentation invariance.

After seeing those results we added [transfer.py](transfer.py), giving the full stories plus both oracle gains rounded to five decimals and an explicit instruction to select the larger one. Qwen answered all [368 non-tied controls](supplied.jsonl) correctly. This intervention supplies the hard calculation and states a comparison rule. It cannot localize the failure to causal inference, arithmetic, attention or an inaccessible capacity. No model-internal states were measured.

## Reproduction and next decision

From this directory run the offline checks with Python 3.12.

~~~text
python verify.py
python interface.py analyze validation.jsonl
python study.py analyze choices.jsonl
python transfer.py analyze supplied.jsonl
~~~

For optional live replication replace analyze by collect and give each run an unused output path. The study runner checks the archived validation file in this directory. Independently check fresh validation on the current service before replication. Use a fresh checkout with the archived files copied aside if replacing the validation input. Each logged file contains a metadata header and sequential requests with prompt, answer, both parses, timing, finish status and token counts. In choices, t=0 denotes world and t=1 record. metric=1 denotes information and 2 accuracy. values, labels and optimal follow probe order world then record. Null denotes a tie. flip, row and menu are binary reversals. No unreturned attempts were discarded in this round.

The next useful comparison is a staged task supplying likelihoods, then possible outcomes and their probabilities, then gains, on disjoint parameter sets. Counterbalance the syntax of the channel descriptions and test color-free responses. Do not promote the current contrasts into a confirmatory claim. First demonstrate stable decisions under equivalent presentations or explicitly make sensitivity to rendering the estimand.
