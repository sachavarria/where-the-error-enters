# Where the error enters

> **Development update.** Qwen scored 33/64 on the two-sensor control and 64/64 on matched direct comparisons. The proposed main study is on hold. Read [results](Results.md) and [the next experiment](Followup.md) first.

### An experimental study of what agreement can tell a language model
Independent research prospectus • 14 December 2026 • Evidence review and design, version 1

**Three messengers agree. All of them heard the same witness. Can their agreement tell you anything new?** Yes, if you did not hear the witness and each messenger could independently mishear. Agreement can recover what the witness said. It cannot repair what the witness saw.

This distinction gives us two opposing mistakes to look for. An artificial reader may count every repetition as a fresh observation. It may also discard useful information by counting each original source exactly once. Both policies can look excellent in selected environments. An experiment should make each one fail in public, on cases whose answers we know.

[Protocol and inference](Protocol.md) · [Local operation](README.md) · [Pilot record](Pilot.md) · [Interactive example](instrument.html)

## I. How the territory narrowed

This is a targeted critical review, not a systematic census or meta-analysis. I searched public scholarly web indexes, publisher and conference records, arXiv and author manuscripts through the date above. Searches combined LLM or language model with prospective memory, supersession, hysteresis, associative reversal, outcome devaluation, persona, conventions, cultural transmission, graph serialization, information seeking and dependence. The second pass followed the strongest threats to originality through correlation neglect, illusion of consensus, source independence, noisy relays, Bayesian networks and broadcasting on trees. I prioritized experiments with a manipulable alternative explanation and local analogues. I used abstracts where full text was unavailable, inspected designs or relevant passages for close competitors, and did not reproduce published estimates. Links identify the evidential basis of each claim. Recent arXiv records are provisional. Index gaps, alternate terminology and publication lag preclude a priority guarantee.

### Knowledge of a relation and use of that relation can separate

In [Whalen, Griffiths & Buchsbaum](https://doi.org/10.1111/cogs.12485), the history by which advisers come to know something matters to social inference. [Enke & Zimmermann](https://academic.oup.com/restud/article-abstract/86/1/313/4772809) find that people can overweight correlated signals. [Yousif, Aboody & Keil](https://doi.org/10.1177/0956797619856844) document persuasive apparent consensus even when sources repeat one origin. A tempting inference is that people simply count speakers.

That generalization fails an adversarial reading. [Connor Desai, Xie & Hayes](https://www.sciencedirect.com/science/article/pii/S0010027722000117) found important sensitivity to how clearly the dependence was specified. In [four follow-up experiments](https://doi.org/10.3758/s13421-025-01831-9), independent consensus carried more weight. [The Limits of Repetition](https://doi.org/10.1111/cogs.70266) further qualifies the effect under repeated exposure. These studies differ in presentation and learning opportunities. Averaging their conclusions into a universal bias would erase the very variation that needs explaining.

[Stanciu & Ruggeri](https://escholarship.org/uc/item/0s04g04x) manipulated consensus and source diversity in an advice game. Detecting correlations and successfully exploiting them appeared to develop on different schedules. A comparable dissociation in an AI system would require separate behavioral tests. Naming a dependency in prose cannot establish use. A developmental analogy supplies a method, never an age equivalence.

### Four recent papers make a simple source-counting study hard to defend

| Closest work | What it already contributes | Remaining distinction |
|---|---|---|
| [Copies or Sources?](https://arxiv.org/abs/2610.06192) | Infers effective evidential weight from probabilities across synthetic logs, documents and agent communication. Even forwarded copies can receive positive weight. | A zero-weight copy benchmark concerns restatements. What if the original is hidden and each transmission is a new measurement of it? |
| [Provenance-Aware Belief Updating](https://arxiv.org/abs/2610.13008) | Trains and evaluates stability across relay histories with supplied lineage and sensitivity to fresh evidence. | Invariance across relays can be a mistake when the channel is noisy. Test the boundary of the invariance. |
| [GraphEcho](https://arxiv.org/abs/2609.17695) | Separates paths from origins. Judgments and revisits diverge, and reducing repetition can coincide with worse scientific-claim accuracy. | Efficient search and valid aggregation are distinct. Fix observations before studying which to seek. |
| [LaunderBench](https://arxiv.org/abs/2611.38579) | Varies citation dependence, including matched neutral wording, and examines handoffs. | Keep one origin and the same visible agreement. Change where error occurs along existing paths. |

[BNqMark](https://proceedings.mlr.press/v343/rodriguez26a.html) is an especially serious objection. It already generates Bayesian networks with exact answers and evaluates reasoning models. Our task belongs to this class. [Broadcasting on trees](https://doi.org/10.1214/aoap/1019487349) already studies inference from noisy descendants. Neither the mathematics nor evaluating a language model on a small network constitutes the proposed contribution.

**The narrower claim worth investigating** is whether a fixed decision policy changes selectively under an exchange of two channel reliabilities that preserves every individual report's accuracy. Two control networks and a stronger opposing sensor make simple competing policies observable. I found no matching joint test in the reviewed studies. Before submission, search their revisions, citing papers, benchmark supplements and code for equivalent paired items, including terms such as binary symmetric channels, correlated testimony and distributed detection. If an equivalent contrast exists, position the work as a preregistered replication on local quantized readers or retire the priority claim.

### Three further lines of evidence that changed the choice

**A return can be caused by the prompt.** [PM-Bench](https://arxiv.org/abs/2607.12385) and [Capture Is Easy, Forgetting Is Hard](https://aclanthology.org/2026.realm-1.43/) bring delayed action and retirement into evaluation. [StateIF](https://arxiv.org/abs/2611.40691) models instruction lifecycles. [Supersede](https://arxiv.org/abs/2606.27472) separates maintaining an updated memory from reading a complete history. [Reset Is Not Recovery](https://aclanthology.org/2026.groundlm-1.53/) directly studies conversational hysteresis. In perception, [Hock and colleagues](https://pubmed.ncbi.nlm.nih.gov/8440989/) use changing stimulus histories to expose bistability. Reversing a sequence of text changes the physical input. For a stateless decoder fed an identical prompt and identical inference state, a prior trial has no experimental route back in. A return requires specifying the carrier of history. This observation removes much of the romance of an unprompted return and makes a sharper experiment possible.

**A costly check can be more revealing than a declaration of doubt.** In [Call's ape experiments](https://doi.org/10.1007/s10071-010-0317-x), checking fell when it became more expensive or indirect information was available. In AI, [decision-informed search](https://arxiv.org/abs/2610.32181) already tests costly checks that cannot improve a choice. [Goal-directedness evaluations](https://arxiv.org/abs/2504.11844) distinguish subtask competence from recruitment of that competence. [Devaluation research](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120761/) offers transfer tests after changes in value. But [weak devaluation can mimic habits](https://doi.org/10.3758/s13428-026-03099-6). A value manipulation needs a separate effectiveness check. We can measure policy sensitivity while remaining agnostic about felt curiosity.

**Populations inherit the experimenter's constraints.** [Garrod and colleagues](https://benjamins.com/catalog/is.11.1.04gar) contrast transmission and interaction in graphical communication. [LLM naming games](https://pmc.ncbi.nlm.nih.gov/articles/PMC12077490/) exhibit conventions and collective biases, while [iterated text transmission](https://arxiv.org/abs/2407.04503) shows convergence toward attractors. A population of copies can amplify a prior shared before any interaction. Digital evolution offers a different standard. [Lenski et al.](https://www.nature.com/articles/nature01568) trace the historical precursors of complex features in reproducing programs. A dialogue archive lacks inheritance and selection unless we implement them. The cybernetic question of what a controller must encode depends on the task and the allowed regulator class, as discussed in [The Algorithmic Regulator](https://pmc.ncbi.nlm.nih.gov/articles/PMC13025984/). Vary the information structure before attributing a world model to successful control.

Two recurrent measurement hazards cut across these fields. [A large negative persona study](https://aclanthology.org/2024.findings-emnlp.888/) and [Principled Personas](https://arxiv.org/abs/2508.19764) make identity labels a weak proxy for stable faculties. [Prompt order effects](https://aclanthology.org/2022.acl-long.556/) and [graph serialization effects](https://arxiv.org/abs/2511.10234) mean that a syntactic edit can masquerade as conceptual change. Treat rendering as a crossed intervention and record the exact string.

## II. Opportunity screen

Each row gives a proposed discriminating test, the closest prior work above or linked here, and the main reason to reject it. Ratings are planning judgments, not empirical scores. H, M and L mean stronger, intermediate and weaker. O = originality remaining after prior work, S = significance, F = local feasibility, P = tractability and power, D = discrimination, R = reproducibility, E = ethical ease, G = follow-up scope, A = artistic potential. The ordering favors S and D with viable F and P. No additive score.

| Question and adversarial assessment | O | S | F | P | D | R | E | G | A |
|---|---|---|---|---|---|---|---|---|---|
| 1. Can the location of noise reverse evidential weight at constant marginal accuracy? Copies or Sources and BNqMark make generic tests redundant. Arithmetic remains a rival. | H | H | H | H | H | H | H | H | H |
| 2. Does restoring an incidental context selectively revive a revoked action? StateIF and hysteresis studies cover generic persistence. Token matching could suffice. | M | H | H | H | M | H | H | H | H |
| 3. Will a reader pay to hear the same witness again only when that could change a decision? DIVA covers generic value of information. Passive inference may be the bottleneck. | H | H | H | M | H | H | H | H | H |
| 4. Does changing a token's payoff reverse an unrehearsed two-step choice? Devaluation and goal-directedness studies supply controls. Verbal instructions may solve it directly. | M | H | H | M | M | H | H | H | M |
| 5. Can a convention survive replacing every partner with a naive learner? Naming games already show convergence. Explicit memory may simply carry the key. | M | M | M | L | M | M | H | H | H |
| 6. Does mutual repair protect rare distinctions better than equally long one-way transmission? Garrod and telephone games predict losses. Extra information in feedback is hard to match. | M | H | M | M | M | M | H | H | H |
| 7. Does a persona change where a reader samples evidence after matching answer accuracy? Prior persona work undercuts simple gains. Prompt length and vocabulary remain rivals. | M | M | H | M | M | H | M | M | H |
| 8. Which graph symmetries survive a fixed token budget? Lost in Serialization addresses most of this. A stronger extension would predict failures before running the model. | L | M | H | H | M | H | H | M | H |
| 9. Does an agent preserve options when externally rewarded outcomes are tied? Control theory motivates reachable-state counts. Text priors and implicit task demand mimic preference. | M | H | M | M | L | M | H | H | H |
| 10. Does an apparent historical attractor persist if records are shuffled but unigram statistics are preserved? Iterated transmission work makes convergence insufficient. Shuffling destroys coherence too. | M | M | M | L | M | M | H | M | H |
| 11. Can a population recover a lost code through redundant lineages after the archive is erased? Digital evolution suggests replay. Shared pretrained priors can recreate the code independently. | M | H | L | L | M | M | H | H | H |
| 12. Will a reader distinguish a revised fact from a second measurement of a changing world? [Temporal conflicts](https://aclanthology.org/2026.findings-acl.103/) cover recency. Identifying a change process requires supplying a hazard rate. | M | H | H | M | H | H | H | H | M |

Rows 5, 6, 10 and 11 require independent populations or chains, not turns as replicates. Hundreds of chains can turn a cheap call into tens of thousands. Row 7 should use invented occupational frames and avoid demographic stereotyping. The rest can use synthetic tokens and inert actions. Row 12 is the strongest reserve because it changes the hidden world's dynamics instead of its observation process.

## III. Three designs before selection

### 2 · Return after cancellation

Generate 160 independent fictional workshops. In each, an arbitrary signal activates an action in room R. A later instruction cancels it globally in room S. Cross test room R versus an equally familiar neutral T, revoked versus still active, and previously executed versus merely assigned. Keep all rooms equally frequent with filler episodes. Randomly permute labels and action keys. Each of 1,280 prompts ends in a forced action or abstention. In separate fresh calls test whether the model correctly selects the current rule. No model-authored memory. Assign room labels to irrelevant margins, explicitly deny local scope, compare exact recurrence with aliases and include a never-assigned action.

Estimate the paired change in obsolete actions under R versus T, alongside active-action recovery and unrelated errors. At discordance .25, 160 pairs give approximate 80% power for an 11-point simple difference at two-sided .05. Simulate the interaction after a separate pilot. A selective increase despite accurate rule recognition supports cue-dependent action intrusion. A precise null bounds this particular reinstatement effect. Recovery of every old token, poor cancellation comprehension or an effect only under identical spelling leaves retrieval and scope inference unresolved. The strongest claim concerns history encoded in text. No wall-clock waiting or persistent self is implied. A public score could replay a single history with one room label exchanged.

### 3 · The second hearing

After a noisy report and an opposing direct observation, offer a choice of acting now or purchasing another independently transmitted reading of the same hidden measurement. Give a correct action one point and subtract cost c for listening. For each possible new letter recompute the exact posterior. Sum the maximum joint probability of state and new letter over letters, then subtract current maximum posterior and c. This is net decision value. Enumerate parameters before sampling, retaining cases where information increases but cannot change action, cases with a profitable switch, and cases with the same switch priced above its benefit. Include an exact replay and an independent new instrument as controls. Randomize button labels and show cost in the same units as reward.

For example, after A from a .95/.70 chain and B from a .75 sensor, the current joint masses are .085 for A and .120 for B. Only a second A can reverse the decision.

Use the explicit formula P(X,A,A,B) = .5 × .25 × (.95 × .70² + .05 × .30²) = .05875. P(Y,A,A,B) = .5 × .75 × (.05 × .70² + .95 × .30²) = .04125. Initial observation probability is .205. Thus the gain from switching on AA is .0175/.205 ≈ .0854. Charge .04 or .12. A perfect replay is worth zero at either price.

Use 192 matched worlds × four information conditions × two costs, with passive branch choices separately tested. A paired binary contrast at .25 discordance detects about 10 points with 80% power. Selective buying supports sensitivity to action value. Uniform refusal with intact passive performance bounds acquisition under this payoff. Uniform buying may reflect exploration defaults, arithmetic or poor cost comprehension. Run a version supplying branch values before making motivational claims. The public instrument could let visitors buy a hearing, then inspect the unrealized branch.

### 1 · Exchange the error

Reverse sensor and relay accuracy without changing the single-letter likelihood. Compare shared unanimous, independent unanimous, and shared split reports. The mathematical reversal, its absence in both controls, and the failure of a tempting high-sensor shortcut are specified in the [protocol](Protocol.md). This is the prerequisite for interpreting design 3. It has a stronger answer key than design 2 and requires no utility assumptions. A failure isolates which comparisons a decision procedure cannot sustain. A success licenses more difficult tests of active listening. Neither establishes a particular representation or experience.

**Why choose this one?** A count of independent origins is often treated as the remedy for misleading repetition. The same count can conceal two different limits on knowledge. One limit is how accurately a witness saw the world. The other is how accurately we can recover the witness. This experiment makes that distinction consequential for one choice. That is a smaller and more defensible discovery target than autonomous curiosity.


