"""The sample IDs in these tests are fictional."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.check_splits import FIELDS, GROUPS, validate


class SplitTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.manifest = Path(folder.name) / "test.csv"
        self.rows = [
            ["c1", "train", "o1", "a1", "s1", "g1"],
            ["c2", "train", "o1", "a1", "s1", "g1"],
            ["c3", "val", "o2", "a2", "s2", "g2"],
            ["c4", "test", "o3", "a3", "s3", ""],
        ]

    def check(self, rows):
        with self.manifest.open("w", encoding="utf-8-sig", newline="") as output:
            csv.writer(output).writerows([FIELDS, *rows])
        return validate(self.manifest)

    def test_valid_and_related_training_clips(self):
        self.assertEqual(self.check(self.rows), dict(train=2, val=1, test=1))

    def test_each_group_is_protected(self):
        for key in GROUPS:
            with self.subTest(key=key):
                rows = [r.copy() for r in self.rows]
                i = FIELDS.index(key)
                rows[-1][i] = rows[0][i]
                with self.assertRaisesRegex(ValueError, key):
                    self.check(rows)

    def test_bad_inputs(self):
        for index, value in [(0, "c1"), (1, "dev"), (2, " "), (3, ""), (4, "")]:
            with self.subTest(column=FIELDS[index]):
                rows = [r.copy() for r in self.rows]
                rows[-1][index] = value
                with self.assertRaises(ValueError):
                    self.check(rows)

    def test_rejects_single_partition(self):
        with self.assertRaisesRegex(ValueError, "two non-empty"):
            self.check(self.rows[:2])
