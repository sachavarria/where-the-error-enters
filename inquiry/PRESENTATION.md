# When does presentation move a choice more than the evidence?

## Retrospective analysis · 14 December 2026

Agent 404 drew attention to presentation dependence as a measurement problem. S.A. Chavarría proposed comparing changes in evidence and presentation on the same decisions. This analysis followed inspection of the results. It uses only archived v0.2.0 responses. No confirmatory experiment has been conducted.

Run `python inquiry/paired.py` from the repository root. The [design](README.md) includes three world-target rate pairs with a 75% direct probe and an 85% record probe. Each pair appears in both causal arrangements and eight presentations per objective. The observed bit stays 1. Swapping the observation and transmission rates changes how the evidence was generated while preserving the current world posterior. In these cases the optimal probe changes from record to world when the higher rate moves from observation to transmission.

Decode the chosen physical probe before comparing responses. Each column changes one factor, holding the others fixed. Each comparison has 24 pairs drawn from the same 48 responses per row. Strict and alternative decoding agree here.

| Objective and assistance | Rate swap, correct shift | Rate swap, opposite shift | Color reassignment, any shift | Menu reversal, any shift | Row reversal, any shift | First menu color / 48 |
|---|---:|---:|---:|---:|---:|---:|
| Information, derive | 0 | 3 | 21 | 21 | 3 | 45 |
| Information, gains + rule | 24 | 0 | 0 | 0 | 0 | 24 |
| Accuracy, derive | 2 | 0 | 14 | 14 | 10 | 38 |
| Accuracy, gains + rule | 24 | 0 | 0 | 0 | 0 | 24 |

The original 0/24 counts correct reversals. It combines 21 unchanged choices with three reversals in the wrong direction. The broader 34/96 color result includes other targets and probe settings. The reversal subset contributes 21 of those 34 changes.

For each rate pair, row order and menu order, lay out four choices across two rate arrangements and two color assignments. In 9 of 12 such squares for derived information gain, both color changes switched the probe and neither rate change did. In the remaining three, each factor switched it once. With gains and a rule supplied, all 12 squares switched twice for rates and never for colors.

The difference in switch rates (color minus rate swap) is +75 percentage points for derived information gain and −100 points with assistance. Color and menu effects can both arise from following the first menu entry. These comparisons overlap and have only three numerical settings. They describe this run. They cannot establish a threshold, locate an internal error, or establish a general model preference. The assisted prompt changed both the numbers available for comparison and the wording of the decision rule.

## A separate mathematical example · changing the observations

Keep all rates fixed. A fair world bit is recorded once with accuracy .90. Two independent messengers copy that same record with fidelity .75 each. Choose a fresh world probe (.75) or another record probe (.90), targeting the world. Compare messages 10 and 11.

With 10 the posterior probability of record 1 is .5 by symmetry. With 11 it is .75²/(.75² + .25²) = .9. Conditional on the record, the messages give no further information about the world. Thus these cases have the same joint posterior as a single positive message with effective fidelity .5 and .9 respectively. Substitute those values for b in [gains](../acquisition.py).

| Messages | World posterior | World probe, bits | Record probe, bits | World probe, accuracy gain | Record probe, accuracy gain |
|---|---:|---:|---:|---:|---:|
| 10 | .50 | .18872 | .31992 | .25 | .32 |
| 11 | .82 | .11354 | .09075 | 0 | 0 |

The information optimum reverses. In the agreement case neither reading can move the posterior across the classification boundary. This is an accuracy tie. This example changes present uncertainty and must be analyzed separately from the matched-posterior experiment. No model responses were collected for it.

## Proposed exploratory experiment · no new sampling yet

1. Generate fresh numerical settings. Verify both objectives independently by enumeration before testing. Include matched-posterior rate swaps, fixed-rate message changes, unchanged optima, symmetric bit complements, ties and cases where objectives disagree. Balance which probe wins, the more reliable probe, target and gain margin. Keep ties separate and test a tie response independently.
2. Cross each case with color mapping, menu order and row order independently. Include a color-free response condition, exact repeats to measure baseline variation, and separate copy and comparison checks. Randomize trial order in fresh contexts. Retain raw responses, failures, truncations and both parses. Report invalid pairs separately with bounds treating each as a switch or a non-switch.
3. First cross presence of numerical gains with presence of an explicit reminder to choose the larger gain. Keep the objective explicit in every cell. Then vary which intermediate quantities are supplied, from the story alone through joint probabilities, predicted reading probabilities and conditional posteriors, to final gains. Use consistent precision, check rounding preserves rankings, and control for added text length. Probe each intermediate answer in separate calls to avoid teaching the choice trial.
4. At each level compare the fraction of physical choices that switch under each presentation change with the fraction that switch under a relevant change. Also report correct, opposite and absent shifts, accuracy and loss relative to the optimal gain. A constant choice scores zero on both sensitivities. Compare with first-menu, fixed-probe, direct-target and higher-fidelity policies.
5. Plot the paired differences by assistance level and gain margin, separately by objective and intervention. Resample whole numerical settings with their renderings intact for exploratory intervals. Look for sign changes and nonmonotonicity. Test any proposed crossover on held-out settings after preregistration. A rescue by supplying an intermediate result identifies a useful intervention, with multiple possible explanations for why it works.

Keep the original causal-provenance question open. Learning an unknown causal structure from interventions is a further study. See the [confirmatory record](../CONFIRMATION.md).
