# What the ETH captures can support

[Project home](../README.md) · [Local data layout](../data/README.md) · [Lab protocol](lab-protocol.md)

## Inventory reviewed on 2026-12-28

The review covered the [ETH Zürich directory](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/) and its 43 capture records. Times below describe retained IQ samples. The elapsed time on the receiver clock can be longer.

| Type and example source | Records | Retained IQ | What can be checked |
| --- | ---: | ---: | --- |
| [Grid, 10 seconds](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/grid_r0c0_m10s/capture.json) | 14 | 140 s | Location and capture grouping within one collection date |
| [Sessions](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/sess_measurement_20s/capture.json) | 5 | 60 s | Four 10-second sessions and one 20-second session with telemetry |
| [VST IQ](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/vst_20251002_184125_iq/iq.meta.json) | 5 | 0.05 s | Five small files for reader tests, each 10 ms |
| [Grid, 5 minutes](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/grid_r0c0_m5min/capture.json) | 14 | None | Sampled spectra, beam summaries and telemetry |
| [VST spectrum](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/vst_20251002_181400_spectrum/capture.json) | 5 | None | Instrument sweeps |
| **Total** | **43** | **200.05 s** | **24 IQ records** |

The metadata check does not establish waveform quality or the true label of any individual segment. No complete matched T/B/C round could be verified from the reviewed evidence. This count can change if the lab supplies synchronised references. The audit did not inspect every waveform or every telemetry row.

## Five design risks

| Risk | Handling | Remaining evidence |
| --- | --- | --- |
| Treating capture gaps as quiet samples | Use [segment timing](https://iis-people.ee.ethz.ch/~iisdatasets/iip/starlink_uplink/starlink_unified/captures/sess_browsing_10s/iq.meta.json) and gap records to reject discontinuous windows. | Confirm target absence independently during recorded background. |
| Labelling a transformed target as a negative | Keep derivatives with their source. Use meaning-preserving transforms only for development or predeclared robustness checks. | A synthetic transform cannot certify a real non-target label. |
| Confusing any strong signal with the target | Include a real, comparable non-target on the same receiving chain. Check for overlap in power. | Document both the control identity and target absence. |
| Loading the full recording | Test a reader on a short VST recording first. For long IQ use bounded chunks within segments. | Check storage, encoding and scale per file. A 10 s capture at 500 MS/s with two int16 values per sample is 20 GB, about 18.6 GiB. |
| Shared recordings between partitions | Group the original sources before slicing, then [check the manifest](../scripts/check_splits.py). | Review grouped IDs and repeated acquisition conditions manually. |

All 43 records have `is_idle=false`. Neither a session name, low measured power, a burst detector, nor an idle flag independently identifies what was transmitted during a window.

## Minimum request to the lab

1. Agree on one fixed setup, one decision duration supported by the reference clock, and a rule for ambiguous boundaries.
2. Check whether existing time-aligned records can substantiate T, B and C under matched conditions. If only T is verified, request B and C. If the existing T cannot be matched, collect complete rounds on one setup.
3. Provide one real comparison signal with a relevant observed bandwidth and overlapping power. Multiple protocols and a second receiver can wait until the project asks a broader question.
4. Assign an evaluator to hold the blind labels. Budget six development rounds as an initial rehearsal, then reserve independent test capacity under the [selected plan](lab-protocol.md#statistical-decision).

If only T and B can be verified, report performance against background only. If only simulated controls are available, identify the comparison as a simulation. With no independent labels, limit deliverables to an inventory, feature exploration and software checks.
