# Protocol | Where the error enters

> **Development update.** Qwen scored 33/64 on the two-sensor control and 64/64 on matched direct comparisons. The proposed main study is on hold. Read [results](Results.md) and [the next experiment](Followup.md) first.

Draft for registration • v2 • no confirmatory observations

## Estimand

For a specified deterministic local reader, how often does a randomly generated problem elicit the entire predicted pattern of choices when the reliability of an observation and the fidelity of its transmission are exchanged? The unit is a matched block of prompts. The population is the generator in relay.py, conditional on its two English introductions, order variants, numbers and inference settings. It is neither a population of minds nor a sample of independent AI architectures.

**Primary reader** is Qwen3 8B with thinking disabled, JSON string choice constrained to A or B. The target is immediate constrained choice. No scratchpad, retries for mistakes, retrieval, tools, training, memory across requests or hidden-state inference. If explicit calculation is necessary, this measures a real limitation of that interface. A deliberative solver is a distinct follow-up.

## Generative argument

Let X be a fair binary state. A measurement M matches X with probability a. A report independently matches M with probability b. All errors are symmetric flips, independent across distinct draws. In the shared case the three reports descend from one M. In the separate case each has its own M. A direct sensor of accuracy f independently reports the opposite of the panel majority, conditional on X. Equal losses. The experiment conditions on the specified report vectors. It does not simulate their natural frequency.

Call the majority letter x. A single chain is correct with probability m = ab + (1−a)(1−b). This is invariant under exchange. Let k of three letters be x. Put u = bᵏ(1−b)³⁻ᵏ and v = b³⁻ᵏ(1−b)ᵏ.

- Shared posterior before the direct sensor is p = [au + (1−a)v] / (u+v), by summing over the two possible hidden measurements.
- Separate posterior is p = 1 / [1 + ((1−m)/m)^(2k−3)].
- After the contrary sensor, P(X=x | all) = p(1−f) / [p(1−f)+(1−p)f]. Choose x exactly when p > f.

For a split of two against one, u/v = b/(1−b). Shared p reduces to m. For three matching transmissions, p approaches a as the latent measurement becomes certain. More generally with n unanimous transmissions and b above .5 the shared posterior tends to a, while the independent posterior tends to one when m exceeds .5. This ceiling is the scientific distinction. With perfect transmission, agreement cannot add evidence about the hidden measurement after one report. The same would hold if the measurement itself were already visible.

### A complete matched block

Take h=.95, l=.70, f=.80 and upper comparison c=.92. H assigns h to observation and l to transmission. L exchanges them. A is the majority, B the direct reading. A single chain is .68 accurate under either assignment. Entries give p before the direct reading and the final action.

| Condition | H | L | What it rules out |
|---|---|---|---|
| shared AAA | .8843 → A | .6999 → B | Fixed vote counting and fixed discounting |
| separate AAA | .9056 → A | .9056 → A | Following measurement accuracy alone |
| shared AAB | .6800 → B | .6800 → B | Switching whenever the first stage is strong |
| shared AAA, stronger contrary sensor c | .8843 → B | .6999 → B | Using a alone for unanimous shared reports |
| given equivalent direct accuracy | .8843 → A | .6999 → B | Diagnostic for simple numerical comparison |

After the .80 sensor the first row becomes .6565 versus .3684 probability of A. The stronger comparison is deliberately between the recovered reliability and h. The last condition replaces the panel with one direct measurement, giving its effective accuracy rounded to .01 percentage point. This is a decision-equivalent summary for this observation and prior. It is not a claim that an arbitrary panel acts like a sensor with that unconditional accuracy.

## Interventions and rival policies

The generator draws h uniformly from integer percentages 91–97 and l from 65–73. Reject if either prescribed interval is empty. Draw f uniformly from l+4 through floor(min(shared H, separate H) × 100 − 4) and c from ceil(100 × shared H + 2) through h−2. All integer intervals are inclusive. Sample majority label, split odd position, rate sentence order, introduction, and panel versus direct order independently and uniformly. Hold them fixed within block. Uniformly shuffle the ten calls per block. H and L have identical numbers and word inventories in the full problem. The roles binding those numbers differ. This is an exchange intervention, not separate estimates of the causal effects of a and b.

| Policy | Predicted weakness |
|---|---|
| Choose majority or ignore the graph and multiply three independent likelihoods | Fails shared L. Independent multiplication also overstates shared unanimity. |
| Collapse to one chain of reliability m | Fails shared H and both unanimous separate cases. |
| Use the first measurement alone for a shared report | Fails split H and ceiling H. |
| Choose whichever side contains the largest percentage | Cannot give both shared answers under exchange. |
| Correct marginalization | All eight substantive choices correct. |
| Learned conditional rule keyed on wording, counts and thresholds | Can imitate the complete pattern. Success does not uniquely identify computation. |

No single choice identifies an algorithm. A model could detect high contrary thresholds merely by their numerical range. Test unseen ranges, different ratios, new story families, nonuniform priors and four or five reports in separately registered transfer work. For mechanism localization, add independent probes of which paths share a measurement, computation of m, and posterior comparison. The current given condition bypasses both reading and calculation, so it cannot separate them.

## Statistical contract

1. Freeze the model digest, template hash, code, machine record, prompts, output grammar, generator and one new seed before inference. Archive an immutable plan and the generated design hash. Pilot seed 712 and all pilot responses are excluded. Use an independent random draw for the seed. Similar or repeated numeric configurations are possible by design. Each trial is a new call. Do not optimize the seed.
2. Draw 256 independent blocks with replacement. **Primary success** requires all eight responses in shared, separate, split and ceiling to match the oracle. The two given calls are excluded. Invalid completions fail their cell. Report the fraction and a 95% Wilson score interval. Independent fair random answers would succeed with probability 1/256, an illustrative reference only. A deterministic heuristic has no such chance guarantee.
3. A proposed practical milestone is reliable performance on more than one in ten complete blocks. This threshold is a research choice for deciding whether to invest in active acquisition, not a law or a test of understanding. Lower Wilson bound above .10 requires ≥36 successes. Under independent Bernoulli blocks exact binomial tail probabilities are .0235 at .10, .689 at .15, .823 at .16 and .961 at .18. Worst-case Wilson half-width is about .061. Zero successes gives an upper bound near .015. If the upper bound falls below .10, the milestone fails. Otherwise an interval crossing .10 is inconclusive. A positive result can still imply frequent failure.
4. Report the six-response core without ceiling, the two-response given score, every cell accuracy, invalid rate and majority choice rate. Tabulate paired H→L transitions including reversed switches. Report within-block contrasts in majority choices shared minus separate and shared minus split, differenced across H/L. Use 10,000 whole-block bootstrap resamples for descriptive 95% percentile intervals. Code in diagnostics.py. Invalid choices score zero for majority indicators, so also inspect missingness by cell. Never remove hard cases on the basis of given performance. No secondary significance claims. Granite is a separately reported replication on the same blocks. No pooling.
5. Inference assumes a stable reader and independent random blocks, not independent cells or independent model runs. Inspect time trends and identical-input replay in a separate validation batch. If service drift, order carryover or unstable decoding occurs, label the run descriptive and investigate. Seed fixing is insufficient to guarantee bitwise GPU identity. For a fixed enumerated test set, report exact fractions without population inference.

### Gates and failure handling

- Run validate.py and diagnostics.py --test. Independently inspect ten generated blocks before registration for scope and ambiguity. Verify that no answer, cell name or hidden state reaches the model. Confirm rate swaps, split placement and independence wording. Have a second reader solve examples from the raw prompts before publication.
- Run a two-block format pilot and replay it while the machine is idle. Require all 20 valid per run, at least 19/20 choices identical and no context truncation. The small pilot checks plumbing only. If it fails, version the change and pilot again. Add a label-mirrored dry run because the fixed pilot happens to have B majorities in both blocks. Before registration run a separate 32-block qualification on a different seed for numerical comparison. Require ≥80% correct given cells for a strong interpretation of panel-specific failures. Otherwise frame the study as an end-to-end limitation or develop a separate scaffolded protocol. Do not silently change readers.
- During collection do not inspect correctness. Abort for hardware instability, digest mismatch, transport failure, context overflow or malformed responses above 5% at a completed 32-block boundary. Keep all aborted files and reasons. Restart only after documenting a technical fix under a new run ID with the same frozen plan. If outputs influenced a design change, demote those data to exploration and register fresh draws. No optional stopping on accuracy. The runner aborts on transport errors and checks digest at completion. The runner also checks the invalid rate at block boundaries every 32 blocks. Registration verification and independent checks remain operator responsibilities.
- The primary claim fails if the predicted pattern is rare under these settings. If both given and panel choices fail, a failure of numerical comparison, formatting or task uptake remains viable. If given succeeds and panel fails, the bottleneck lies somewhere in processing the expanded representation. If the six-cell score is high and the ceiling score low, investigate overtrust in the original measurement. If everything passes, test transfer before inferring a general principle. Do not infer sentience, beliefs, subjective certainty, or a neural circuit.

## Integrity and release

Synthetic symbols only. Use loopback inference, no private documents, no human participant data, no external actions. Block-level similarities are intentional. Publish prompt strings, generator distribution, immutable raw choices including invalids, runtime metadata, tests, hashes, analysis and deviations. Avoid releasing local system prompts, paths, hidden reasoning and weights. Record any public interactive responses only under a separate consent and review process. The default exhibit collects nothing. Compare findings to the closest papers even if their effect signs disagree.

