"""Check a private development manifest for shared capture groups across splits."""

import argparse
import csv
from pathlib import Path
import sys

FIELDS = ("clip_id", "split", "source_id", "capture_id", "session_id", "grid_id")
GROUPS = FIELDS[2:]
SPLITS = ("train", "val", "test")


def validate(path):
    """Reject missing provenance, duplicate clips and cross-partition groups.

    Only grid_id can be empty, for recordings without a known grid position.
    The caller supplies a unique session and the original source for each derivative.
    """
    counts = dict.fromkeys(SPLITS, 0)
    clips = set()
    seen = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        header = rows.fieldnames or []
        if len(header) != len(set(header)) or not set(FIELDS).issubset(header):
            raise ValueError("Use unique column names and provide " + ", ".join(FIELDS))
        for record in rows:
            line = rows.line_num
            if None in record or None in record.values():
                raise ValueError(f"Row {line}: inconsistent column count")
            row = {name: record[name].strip() for name in FIELDS}
            if any(not row[name] for name in FIELDS if name != "grid_id"):
                raise ValueError(f"Row {line}: a required identifier or split is missing")
            split = row["split"]
            if split not in counts:
                raise ValueError(f"Row {line}: split must be train, val or test")
            if row["clip_id"] in clips:
                raise ValueError(f"Row {line}: duplicate clip_id")
            clips.add(row["clip_id"])
            counts[split] += 1
            for key in GROUPS:
                if row[key]:
                    old_split, first = seen.setdefault((key, row[key]), (split, line))
                    if old_split != split:
                        raise ValueError(
                            f"Rows {first} and {line}: {key} appears in {old_split} and {split}"
                        )
    if sum(n > 0 for n in counts.values()) < 2:
        raise ValueError("Provide at least two non-empty partitions to compare")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        counts = validate(args.manifest)
    except (ValueError, OSError, csv.Error) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: no shared IDs across the supplied partitions.")
    print("Clip counts:", counts)
    print("Independence and label quality still require a separate review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
