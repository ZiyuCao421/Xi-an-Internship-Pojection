# Local data and grouping

[Project home](../README.md) · [Lab protocol](../docs/lab-protocol.md)

The only tracked file here is this guide. Keep the original ETH directory layout under a private local path. To use the notebook inventory, set `CAPTURES` to the folder whose immediate children contain `capture.json`. The inventory reads metadata without loading IQ samples.

## Development manifest

Save a UTF-8 CSV at `data/private/manifest.csv` relative to the repository root. The following rows are invented examples for testing the checker.

```csv
clip_id,split,source_id,capture_id,session_id,grid_id
c01,train,source01,cap01,day01-session01,grid01
c02,train,source01,cap01,day01-session01,grid01
c03,val,source02,cap02,day02-session02,grid02
c04,test,source03,cap03,day03-session03,
```

| Field | Meaning |
| --- | --- |
| clip_id | Globally unique segment identifier. Use opaque IDs. |
| split | train, val or test. At least two partitions must be present. |
| source_id | Original acquisition or event shared by all its derived copies. |
| capture_id | Identifier of the capture record. |
| session_id | Identifier shared by all captures in the same recording session. |
| grid_id | Same ID for the same sampling position, including paired 10 s and 5 min records. Leave blank only when inapplicable. |

Run `python scripts/check_splits.py data/private/manifest.csv` from the repository root. The command returns a nonzero status for duplicate clips, missing required IDs, unknown partitions or repeated groups across partitions. IDs are compared as trimmed, case-sensitive strings. Use consistent identifiers before running the check. The script checks declared groups, not file contents or true independence.

For reproducibility, keep a separate private mapping for original path, sample offset, sample count, time interval, receiver setup, labels and evidence. The model should receive anonymous input only.

## Blind-test ledger

The evaluation notebook creates its own `review_*.csv` in its working directory. This is a separate evaluator file. Fill the frozen plan in order and preserve unused rows. Each completed row requires an independent round ID, source and clip IDs, truth reference, one protocol ID, and both predictions. The evaluator must verify against the private development inventory that no blind source has been used in development.

The ignore file limits accidental commits. It cannot protect outputs embedded in a tracked notebook or files already tracked by Git. Clear all outputs and inspect the staged diff before sharing.
