# Starlink Uplink Detection Lab

This repository is an internship research workspace for storing, analysing and documenting project work.

[中文说明](README.zh-CN.md) · [Data audit](docs/data-audit.md) · [Lab protocol](docs/lab-protocol.md) · [Evaluation notebook](notebooks/0301_starlink-uplink_eval_lab-check.ipynb)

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

- **Inspect metadata or score a blind test.** Open [0301_starlink-uplink_eval_lab-check.ipynb](notebooks/0301_starlink-uplink_eval_lab-check.ipynb) in Colab or Jupyter. The instructions are in Chinese. Running the default cells creates an empty local ledger and prints design calculations. Leave `AUDIT_OK = False` until the evaluator has checked provenance and independence.
- **Check a development split.** Prepare the [private manifest](data/README.md), then run `python scripts/check_splits.py data/private/manifest.csv`. The checker reports shared IDs across partitions. It cannot verify how those IDs were assigned.

## Experiment plan

1. Confirm the decision duration, independent label source and one comparable real control. Start with six development rounds to rehearse collection and scoring. Keep them out of the blind test.
2. Assign original recordings to groups before slicing or augmentation. Keep related clips together. Exclude acquisition gaps. Do not label shifted targets as negatives.
3. Evaluate an energy threshold on the same clips as the candidate. Compare hand-crafted features with a small CNN only after the controls are available. Fit preprocessing and thresholds on development data.
4. Freeze one candidate, the baseline and the protocol. Hand off anonymous inputs and keep the answer key with the evaluator.

**Proposed acceptance rule.** The lab target is a 90% lower bound on whole-round success with at least 95% simultaneous one-sided coverage. Under the two-look plan, stop at 36 rounds if all pass or at least five fail. With one to four failures, continue unchanged to 100 total rounds and accept at most four failures. These are planning values pending agreement. [Read the assumptions and alternatives](docs/lab-protocol.md#statistical-decision).

## Repository map

### Directory responsibilities

| Directory | What belongs here | Current contents / status |
| --- | --- | --- |
| [configs/](configs/) | Reviewed, non-sensitive experiment configuration: decision duration, model revision and statistical plan | [Configuration guide](configs/README.md); parameters pending agreement |
| [data/](data/) | Local data layout, provenance fields, manifest schema and data access instructions | [Data guide](data/README.md); raw IQ, private manifests and labels remain outside Git |
| [docs/](docs/) | Research documentation, evidence reviews and stable experimental protocols | [Data audit](docs/data-audit.md), [lab protocol](docs/lab-protocol.md) and worklogs |
| [docs/worklogs/](docs/worklogs/) | Daily research and development records, decisions, evidence, blockers and next steps | [Worklog guide](docs/worklogs/README.md), [daily template](docs/worklogs/TEMPLATE.md); [2026-12-28 worklog](docs/worklogs/2026-12-28.md); dated entries use `YYYY-MM-DD.md` |
| [notebooks/](notebooks/) | Jupyter/Colab notebooks for exploratory analysis, experiments and evaluation | [Naming standard](notebooks/README.md), [ETH capture exploration](notebooks/0101_starlink-uplink_eda_eth-capture-exploration.ipynb), [weak-label feasibility](notebooks/0201_starlink-uplink_feature_eth-weak-labels.ipynb), [lab evaluation](notebooks/0301_starlink-uplink_eval_lab-check.ipynb) |
| [reports/](reports/) | Reviewed, shareable research results, aggregate figures, metrics, failure counts and limitations | [Reports guide](reports/README.md); no measured classifier results yet |
| [scripts/](scripts/) | Standalone command-line utilities for repeatable data and project checks | [Development split checker](scripts/check_splits.py) |
| [src/](src/) | Reusable Python implementation, kept separate from exploratory notebooks | `starlink_lab/` module structure; signal processing and models are planned |
| [tests/](tests/) | Automated regression and unit tests using synthetic fixtures | [Lab-check tests](tests/test_lab_check.py), [split-check tests](tests/test_splits.py) |

### Source-code modules

The following directories under [src/starlink_lab/](src/starlink_lab/) currently contain responsibility guides. Implementation is planned rather than delivered.

| Module | What belongs here |
| --- | --- |
| [io/](src/starlink_lab/io/README.md) | Capture metadata and IQ parsing; bounded-memory reads within valid recording segments |
| [preprocessing/](src/starlink_lab/preprocessing/README.md) | Signal quality checks, window validation, transformations fitted on development data |
| [baselines/](src/starlink_lab/baselines/README.md) | Energy detector, development-set threshold fitting and reference methods |
| [features/](src/starlink_lab/features/README.md) | Time-domain statistics, relative spectral power and time-frequency representations |
| [models/](src/starlink_lab/models/README.md) | Candidate feature classifiers and optional lightweight CNN; model training code |
| [evaluation/](src/starlink_lab/evaluation/README.md) | Reusable scoring, metrics, confidence intervals and paired model comparisons |

Keep raw data, private labels, model weights and completed ledgers outside Git. Clear notebook outputs before committing. Obtain source recordings from the original provider under its applicable terms.
