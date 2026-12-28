# Starlink Uplink Detection Lab

This repository is an internship research workspace for storing, analysing and documenting project work.

[中文说明](README.zh-CN.md) · [Data audit](docs/data-audit.md) · [Lab protocol](docs/lab-protocol.md) · [Evaluation notebook](notebooks/070_starlink-uplink_eval_lab-check.ipynb)

Can a classifier tell a Starlink uplink from another real signal of comparable power when the lab records a fresh session?

The proposed task takes one anonymised, offline IQ segment and returns **YES** or **NO** for the presence of a Starlink uplink. The first experiment keeps the receiving equipment and laboratory setup fixed.

> **Current status — data and evaluation design.** The repository includes an inventory check, a split checker and a blind-test scoring notebook. It contains no trained classifier, measured detection results or field-performance claims.

## What the data supports

The [ETH Zürich capture directory](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/) contains 43 capture records. Metadata identifies 24 with raw IQ, totalling **200.05 seconds** of recorded samples. All 43 report `is_idle=false`. That flag describes the capture as a whole and cannot label individual clips.

These recordings support reader development and exploratory signal analysis. The review found **zero complete, independently labelled test rounds** in the material inspected. Before evaluating a detector, obtain matching controls and time-aligned evidence for each state.

| State | Independent evidence required | Expected |
| --- | --- | --- |
| T · Target | A reference confirms an uplink transmission in this segment | YES |
| B · Background | Recording is continuous and the target and designated control are absent | NO |
| C · Other signal | The target is absent and a real non-target signal is present at comparable power | NO |

A model that responds to any strong signal may pass T and B while failing C. Each round therefore counts as a success only when **all three decisions are correct**. Add a mixed state before collection if the claim must cover simultaneous signals.

## Run the checks

The checks run without RF hardware or a downloaded dataset. The tested environment used Python 3.12 and SciPy 1.17.0. From the repository root, run the following in an active virtual environment.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

- **Inspect metadata or score a blind test.** Open [070_starlink-uplink_eval_lab-check.ipynb](notebooks/070_starlink-uplink_eval_lab-check.ipynb) in Colab or Jupyter. The instructions are in Chinese. Running the default cells creates an empty local ledger and prints design calculations. Leave `AUDIT_OK = False` until the evaluator has checked provenance and independence.
- **Check a development split.** Prepare the [private manifest](data/README.md), then run `python scripts/check_splits.py data/private/manifest.csv`. The checker reports shared IDs across partitions. It cannot verify how those IDs were assigned.

## Experiment plan

1. Confirm the decision duration, independent label source and one comparable real control. Start with six development rounds to rehearse collection and scoring. Keep them out of the blind test.
2. Assign original recordings to groups before slicing or augmentation. Keep related clips together. Exclude acquisition gaps. Do not label shifted targets as negatives.
3. Evaluate an energy threshold on the same clips as the candidate. Compare hand-crafted features with a small CNN only after the controls are available. Fit preprocessing and thresholds on development data.
4. Freeze one candidate, the baseline and the protocol. Hand off anonymous inputs and keep the answer key with the evaluator.

**Proposed acceptance rule.** The lab target is a 90% lower bound on whole-round success with at least 95% simultaneous one-sided coverage. Under the two-look plan, stop at 36 rounds if all pass or at least five fail. With one to four failures, continue unchanged to 100 total rounds and accept at most four failures. These are planning values pending agreement. [Read the assumptions and alternatives](docs/lab-protocol.md#statistical-decision).

## Repository map

| Path | Purpose |
| --- | --- |
| [data/](data/README.md) | Local data layout, provenance fields and exclusions |
| [docs/data-audit.md](docs/data-audit.md) | Dataset inventory, evidence gaps and minimum lab request |
| [docs/lab-protocol.md](docs/lab-protocol.md) | Collection, grouping, blinding and statistical decisions |
| [notebooks/](notebooks/README.md) | Naming standard, exploratory notebooks and evaluation tools |
| [docs/worklogs/](docs/worklogs/README.md) | Daily task records, decisions, blockers and next steps |
| [scripts/](scripts/check_splits.py) | Development manifest checks |
| [tests/](tests/) | Synthetic software tests for leakage and acceptance boundaries |

Keep raw data, private labels, model weights and completed ledgers outside Git. Clear notebook outputs before committing. Obtain source recordings from the original provider under its applicable terms.

## Where the next code will go

The directories below are reserved for implementation. Their README files define the responsibilities. Signal-processing and classifier implementations are still planned.

| Directory | First deliverable |
| --- | --- |
| `src/starlink_lab/io/` | Segment-aware IQ reader with bounded memory and gap tests |
| `src/starlink_lab/preprocessing/` | Quality checks and preprocessing fitted on development data |
| `src/starlink_lab/baselines/` | Energy detector with a threshold fitted on development data |
| `src/starlink_lab/features/` | Relative spectral power and time-domain features |
| `src/starlink_lab/models/` | Feature classifier and optional spectrogram CNN |
| `src/starlink_lab/evaluation/` | Versioned metrics and paired comparisons |
| `configs/` | Non-sensitive, agreed experiment parameters |
| `reports/` | Reviewed aggregate metrics, failure counts and limitations |
