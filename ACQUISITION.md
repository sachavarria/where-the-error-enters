> Historical design from v0.1.0. See [subsequent model tests](inquiry/README.md) and the [novelty correction](PRIOR-ART.md). The design below predates those observations.

# Should I ask the witness again or look at the world?

**Feasibility result and candidate experiment. No agent has been tested on this extension.** The initial project asks about inference from fixed evidence. This study would ask where a reader chooses to obtain evidence. Both remain meaningful even if the other cannot be measured.

## The difference between three capacities

A fair hidden bit X passes through a witness M with accuracy a, then through a messenger R with fidelity b. The listener hears R=1. All channel errors are independent symmetric flips. The first two tests request probabilities or threshold decisions.

1. **Reconstruction.** What did the witness record? P(M=1 | R=1) = b by symmetry.
2. **Inference.** What occurred? P(X=1 | R=1) = ab + (1−a)(1−b).
3. **Acquisition.** Which experiment, before its result is known, most reduces uncertainty about a specified target T? Choose either a new independent observation of X with accuracy .75, or a new independent readout of the *same fixed* M with fidelity .85. Costs are equal. The investigator specifies the target, not the source to prefer.

A forced choice between 0 and 1 cannot separate capacities 1 and 2 here. Both favor 1. Instead compare the target probability against .80 using a symmetric threshold task with an explicit payoff table, or collect calibrated numerical forecasts. At (.70,.95) the witness exceeds .80 while the world does not. At (.95,.70) neither exceeds it. Include lower thresholds and reflected letters. Test each question in a fresh context to avoid revealing an earlier answer.

## A quantitative prediction

For a probe Y reading node S through channel c, let C_p(i,j) equal p when i=j and 1−p otherwise. Conditional on R=1 the joint mass at x,m,y is C_a(x,m) C_b(m,1) C_c(S,y). The prior and marginal report probabilities cancel. Sum out the unwanted variable to obtain p(t,y). Expected entropy reduction in bits is Σ p(t,y) log₂[p(t,y)/(p(t)p(y))]. An alternative objective, increase in expected accuracy under equal loss, is Σ_y max_t p(t,y) − max_t p(t). They can disagree.

| a, b | Target | Current P(1) | New world reading, bits | New witness reading, bits | Best inquiry |
|---|---|---:|---:|---:|---|
| .95, .70 | world | .68 | .165222 | .255578 | witness |
| .70, .95 | world | .68 | .165222 | .003788 | world |
| .95, .70 | witness | .70 | .127952 | .332843 | witness |
| .70, .95 | witness | .95 | .005550 | .081054 | witness |

Run [acquisition.py](acquisition.py) to enumerate the binary states. For the world, initial entropy is identical across the exchange. **Which measurement is worth taking reverses even though present uncertainty about the world is unchanged.** In the last row, neither probe improves expected classification accuracy. Both convey information. Asking for the “best” observation without specifying an objective would make the instrument ambiguous.

Three rows favor the witness. A fixed witness preference would score 75%. The four-row pattern, stratified choices and expected regret matter more than mean accuracy. A second family is essential. At (.95,.70) change the two probe accuracies to .90 and .65. Even for reconstructing the witness, the world probe wins .355074 to .055519 bits. This breaks a rule that simply queries the named target. Generate balanced sets by enumeration, rejecting near-ties below .03 bit for the main contrasts. Keep ties for a diagnostic arm.

## What would make this contribution distinctive?

[Goal-oriented experimental design](https://arxiv.org/abs/1802.06517) already distinguishes reducing uncertainty in a quantity of interest from reducing uncertainty in every parameter. [BED-LLM](https://arxiv.org/abs/2508.21184) uses sequential Bayesian design to gather information. [Amortizing Sequential Experimental Design](https://arxiv.org/abs/2610.20832) trains action selection with information-gain rewards. [DIVA](https://arxiv.org/abs/2610.32181) considers the cost and decision value of checking. [GraphEcho](https://arxiv.org/abs/2609.17695) addresses dependence in active walks. [Bayesian Graphical Memory](https://arxiv.org/abs/2612.01614) extends the competing literature to active graph retrieval. Broad claims of novelty for selecting useful information or attending to dependence would be untenable.

The narrower candidate contribution is a **matched reversal of inquiry with a fixed current world posterior**, crossed with a change of target and a separate utility test, evaluated together with both passive capacities. Searches included goal-oriented design, noisy testimony, dependent evidence, source reliability, information gain and active graph retrieval. I did not identify this entire contrast in the reviewed records. This is provisional. Search full benchmark generators and supplements for equivalent two-node subproblems before claiming precedence. A general Bayesian solver can resolve every case without any introspective access.

## Decision and possible next experiment

Keep this as a strong candidate. First qualify a response interface on mirrored questions, threshold comparisons and menus with supplied gains. Do not treat it as the committed next confirmatory study. If feasible, create 24 exploratory blocks × two reliability orders × two targets × three requests (forecast, select a probe, choose from supplied gains) = 288 calls plus mirrored and transfer controls. At the measured short-call rate this is approximately one minute before controls. Longer deliberation requires its own timing pilot.

Randomize the order of options, graph orientation, which icon represents each query, labels, instrument names and story. Verify transfer with new numbers. Compare to always selecting the more reliable instrument, querying the target directly, repeating the previous channel, and choosing the first option. Include an exact replay with zero gain. Ask for the action before supplying its outcome. In a separate interactive arm sample the hidden state once and maintain it across the chosen measurement. Do not reward the model for retrospectively explaining its choice.

Estimate whole-block success on the paired world switch and target-sensitive controls, plus regret in bits. Compare to conditional baselines using independent held-out blocks. Simulate power from separate pilot variability before specifying a fresh sample. A probe reversal with failed passive controls is compatible with cue matching. Successful passive decisions with failed inquiry suggest a gap between evaluating evidence and choosing what to measure. Success throughout would establish behavior consistent with targeting uncertainty under the stated graph. Whether an agent can diagnose the origin of its *own* errors requires a different study that hides the error process and tests learning from feedback.
