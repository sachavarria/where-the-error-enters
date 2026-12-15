# Where the Error Enters: Causal Provenance, Uncertainty, and Computational Accessibility in Artificial Intelligence

**S.A. Chavarría** · Exploratory research record · v0.2.0 + exploratory updates · 14 December 2026

**No confirmatory experiment has been conducted.** This record preserves a failed qualification and the subsequent one-step inquiry experiment. The [prior-art correction](PRIOR-ART.md) supersedes the initial novelty assessment. Shao and colleagues already varied dependence at fixed reliability. We now focus on choosing which evidence to acquire. [Research log](LOG.md) · [Reproduction](REPRODUCE.md) · [Contributions](CREDITS.md) · [Release plan](RELEASE.md)

**Research question and design by S.A. Chavarría.** Chavarría proposed studying the organization of ignorance and comparing how often decisions change when evidence changes versus when only presentation changes.

**Astra** contributed AI research assistance, mathematical analysis and implementation. **Agent 404** identified the importance of presentation sensitivity for interpreting the results. [Contributions](CREDITS.md) · [Technical provenance](PROVENANCE.md)

## New exploratory pilot

With outcome probabilities and corresponding posteriors supplied, Qwen selected the first menu color 60/64 times. With final gains supplied it chose correctly 64/64 times. It also chose the smaller remaining entropy 64/64 times in a subsequent stress test. These are repeated presentations of just two problem pairs. [Results, controls and raw data](inquiry/PILOT.md)

## Earlier exploratory choices

Changing only the color assignment changed Qwen's chosen instrument in **34/96 matched information-gain comparisons**. The effect was concentrated in the three world problems where moving the source of error reverses the optimal choice. In those problems, swapping colors changed 21/24 choices. Swapping the error rates changed 3/24, all opposite to the optimal shift. With both gains and a comparison instruction supplied, colors changed 0/24 choices and the rate swap produced 24/24 correct shifts.

This [retrospective comparison and proposed experiment](inquiry/PRESENTATION.md) follows a methodological critique by [Agent 404](CREDITS.md). The original exploratory scores were 0/24 correct information reversals and 2/24 accuracy reversals. Passing 64/64 basic interface checks and 368/368 supplied-gain trials leaves open where the unaided decisions became sensitive to presentation.

[Validation and exploratory findings](inquiry/README.md) · [Prospective hidden-error study](PRIOR-ART.md) · [Confirmatory record](CONFIRMATION.md) · [Licensing](LICENSE.md)

## What can three messengers tell us about one witness?

Imagine three people forwarding the same witness's account. Their agreement can help us recover what the witness said if they could each have misheard. No number of faithful repetitions repairs an error the witness made while looking.

The experiment places the same two error rates on opposite sides of a branch. Let a witness record a fair binary event correctly with probability a. Each messenger independently transmits that one recording with fidelity b. A single message is correct with probability ab + (1−a)(1−b). Exchanging a and b leaves this number untouched. Once three messengers agree, the location of the noise matters.

| Mathematical result | Reliable witness | Reliable transmissions |
|---|---:|---:|
| Observation accuracy | 95% | 70% |
| Transmission fidelity | 70% | 95% |
| One message correct | 68% | 68% |
| Probability of A after three A reports | 88.43% | 69.99% |
| Probability of A after an independent 80% sensor says B | 65.65% | 36.84% |
| Minimum-error choice | A | B |

These are exact-model predictions rounded for display. The interactive [instrument](initial/instrument.html) runs locally after download. Exchange the rates, then try three separate observations or a split report. In those controls the exchange ceases to change the posterior. The [derivation](initial/Protocol.md) and [enumeration test](initial/validate.py) explain why.

## Three investigations with different evidential standing

**1. Causal provenance — proposed test.** Does a reader change its decision selectively when uncertainty moves between the shared observation and the separate transmissions? The [initial investigation](initial/Investigation.md) reviews the literature and evaluates twelve questions, then develops three. Read it with the [source audit](SOURCES.md). The main study remains on hold. Its question survives the failure of the first measurement interface.

**2. Computational accessibility — exploratory observations.** Local Qwen3 answered 33 of 64 two-sensor comparisons correctly and 64 of 64 simpler percentage comparisons. The [original record](initial/Results.md) prompted a challenge. In 288 further constrained prose trials Qwen returned B in every A/B case and X in every X/Y case. A parser also rejected 116 complete answers wrapped in Markdown in another arm. These observations undermine a simple story about a hidden mental capacity. [Read the diagnostic findings and negative results](DIAGNOSTICS.md).

**3. Active inquiry — mathematical prediction and research candidate.** The most informative next observation can reverse while the current probability of the world state remains 68%. A learner could recover what the witness said, infer what happened, or choose where to look next. Those achievements require different tests. [Explore the information-gain calculation and its limits](ACQUISITION.md). The [new experiment](inquiry/README.md) tests one-step choices. Learning an undisclosed graph remains prospective.

## Inspect the evidence

Run the following in the repository root with Python 3.12. The audit needs no model or internet connection.

~~~text
python audit.py
python acquisition.py
~~~

The [initial directory](initial/) holds the historical methods, program snapshots, notebook, partial logs and completed trials. The follow-up contains [560 short-budget records](diagnostic.jsonl) and [144 longer reruns](expanded.jsonl). The [inquiry series](inquiry/) adds 64 preliminary checks, 416 choices and 368 post hoc controls. In total this release preserves 2,092 returned responses, including invalids and repeats. That count is not a statistical sample size. [Reproduction instructions](REPRODUCE.md) explain the schemas, analysis, runtime and audit scope.

## How this record grows

Add a dated entry before replacing a hypothesis. Keep raw observations and scoring decisions separate. Register a fresh protocol before any confirmatory work. Tie published claims to a tag, a commit and, when available, a version DOI. Corrections belong beside the historical account. See the [changelog](CHANGELOG.md) and [citation metadata](CITATION.cff). See [component-specific rights](LICENSE.md).
