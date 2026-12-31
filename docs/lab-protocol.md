# Proposed offline lab protocol

[Project home](../README.md) · [Evidence review](data-audit.md) · [Scoring notebook](../notebooks/0301_starlink-uplink_eval_lab-check.ipynb)

**Decision pending lab agreement.** The endpoint is the probability that a new, independent round passes every required state under a fixed sampling protocol. A session-level reference supports a session-level decision only.

## Before the first blind round

- Record the protocol ID, decision duration, timing tolerance, receiving setup, randomisation procedure, strength range and real comparison signal. Decide how the evaluator will establish truth and document it for every segment.
- A proposed pilot uses four development rounds and two rehearsals. Increase development data as needed. Exclude all pilot sources from formal evaluation.
- Check the T and C power distributions for overlap. If the model can separate the classes by recorder identity, file format or gain alone, revisit the controls before testing.
- Select and freeze one candidate, its parameters, the energy threshold, preprocessing, decision and timeout rules, and the statistical plan. Record the code revision. The baseline and candidate must see identical anonymous inputs.
- Assign groups before slicing. Related source files, sessions, capture locations and augmented copies stay together. A fixed laboratory can be reused across truly new trials. A grid position in the ETH development split stays in one partition.
- Randomise the presentation order. The evaluator keeps the mapping from anonymous clip IDs to states. Never feed filenames, locations, dates, telemetry or the private ledger to the classifier.

## Round definition

| Code | Controlled state | Decision |
| --- | --- | --- |
| T | Independently verified target transmission | 1 |
| B | Continuous recorded background with both target and designated control absent | 0 |
| C | Target absent, designated real control present | 0 |
| M, optional | Both target and control present in the segment | 1 |

Use one preselected decision per required state. Register M before testing if coexistence is in scope. The run fails if any decision is wrong, missing due to timeout or explicitly rejected. Record a rejected response as `X`. Log acquisition failures against predeclared criteria before seeing any predictions and replace the whole invalid round. Keep an audit trail of all exclusions.

The deployment claim is limited to the particular setup, control and sampling protocol. Repeated clips from a common original event do not count as independent trials. If independence across rounds or a common sampling distribution cannot be justified, report descriptive counts only.

## Statistical decision

The proposed success criterion is a **one-sided lower confidence bound of at least 90% on whole-round success**. The default plan controls the overall risk of a confidence bound missing the true probability at 5% across the two scheduled checks.

| Cumulative rounds | Failed rounds | Action |
| ---: | ---: | --- |
| 36 | 0 | Pass and stop. Lower bound 90.26%. |
| 36 | 1–4 | Retain all 36. Collect 64 more without inspecting errors or changing the system. |
| 36 | ≥5 | Stop. The final failure allowance is already exceeded. |
| 100 | ≤4 | Pass. At four failures the lower bound is 90.07%. |
| 100 | ≥5 | The trial has not demonstrated the target. |

For `n` rounds and `f` failures, the exact lower limit is the 0.025 quantile of a Beta distribution with shape parameters `n-f` and `f+1`. Set the lower limit to zero if all rounds fail. Two predeclared looks each use a one-sided error allocation of 0.025. The calculation requires independent identically distributed round outcomes. Decisions within one round may be correlated.

**Alternative.** If chosen before any blind data are viewed, use `single_29` for a single check at 29 rounds. All 29 must pass. With a one-sided error allocation of 0.05 the lower limit is 90.19%. Do not switch to the two-look plan after inspecting results.

The confidence level describes interval coverage. Under the two-look design, an assumed true round success probability of 97% gives about an 83.2% chance of passing. This is a planning calculation. No model performance has been measured.

## Reporting

At an interim continuation, release only the decision to continue. At the terminal check, report the version, state set, valid and invalid counts, round failures, confidence bound and paired energy baseline on exactly the same clips. Break out target misses, background false positives and control false positives. A descriptive comparison cannot establish statistically significant superiority over the baseline. A revised candidate needs fresh blind data.

## Methods

- [NIST · One-sided exact binomial bounds](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm)
- [NIST · Bonferroni simultaneous coverage](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm)
- [Correlated binary outcomes and repeated observations](https://pubmed.ncbi.nlm.nih.gov/10661397/)
