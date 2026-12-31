"""Run the tracked notebook on fabricated records, without an IQ dataset."""

import contextlib
import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scipy.stats import binomtest

NOTEBOOK = Path(__file__).resolve().parents[1] / "notebooks" / "0301_starlink-uplink_eval_lab-check.ipynb"


def run_notebook():
    document = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    namespace = {}
    for cell in document["cells"]:
        if cell["cell_type"] == "code":
            if cell["outputs"]:
                raise AssertionError("Remove stored notebook outputs before committing")
            exec(compile("".join(cell["source"]), cell["id"], "exec"), namespace)
    return namespace


class LabTests(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        with contextlib.chdir(self.folder.name), contextlib.redirect_stdout(io.StringIO()):
            self.nb = run_notebook()
            self.ledger = self.nb["FILE"].resolve()
        with self.ledger.open(encoding="utf-8-sig", newline="") as file:
            self.rows = list(csv.DictReader(file))
        for i, r in enumerate(self.rows):
            r.update(
                independent_id="g" + r["round"], source_id="s" + r["round"],
                truth_ref=f"ref{i}", clip_id=f"c{i}", protocol_id="v1",
                candidate=self.nb["STATES"][r["state"]], energy="1",
            )

    def read(self, rows):
        with self.ledger.open("w", encoding="utf-8-sig", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=self.nb["FIELDS"])
            writer.writeheader()
            writer.writerows(rows)
        return self.nb["read_log"](self.ledger)

    def test_default_template_has_no_results(self):
        self.assertFalse(self.nb["AUDIT_OK"])
        self.assertEqual(len(self.rows), 300)
        self.assertEqual(self.nb["read_log"](self.ledger), [])

    def test_two_looks(self):
        # The first 36 outcomes decide whether the 100-round look is permitted.
        cases = [
            (36, [], "达标"), (36, [0], "继续"), (36, [0, 1, 2, 3], "继续"),
            (36, list(range(5)), "未证明达标"), (100, [0, 40, 42, 70], "达标"),
            (100, [0, 40, 42, 70, 99], "未证明达标"),
        ]
        for n, errors, expected in cases:
            with self.subTest(n=n, failures=len(errors)):
                ok = [i not in errors for i in range(n)]
                result, lower = self.nb["assess"](ok, "two_looks")
                if expected == "继续":
                    self.assertIn(expected, result)
                    self.assertIsNone(lower)
                else:
                    self.assertEqual(result, expected)
                    ref = binomtest(sum(ok), n, alternative="greater")
                    self.assertAlmostEqual(lower, ref.proportion_ci(.975).low)

    def test_no_extra_data_after_stop(self):
        for first in ([True] * 36, [False] * 5 + [True] * 31):
            with self.assertRaises(ValueError):
                self.nb["assess"](first + [True] * 64, "two_looks")

    def test_single_look(self):
        for errors in (0, 1):
            outcomes = [False] * errors + [True] * (29-errors)
            result, lower = self.nb["assess"](outcomes, "single_29")
            self.assertEqual(result == "达标", errors == 0)
            self.assertEqual(lower >= .9, errors == 0)

    def test_incomplete_or_reused_provenance(self):
        for key in ("independent_id", "source_id", "clip_id", "truth_ref", "protocol_id"):
            with self.subTest(key=key):
                data = [row.copy() for row in self.rows[:6]]
                data[-1][key] = {"truth_ref": "", "protocol_id": "v2"}.get(key, data[0][key])
                with self.assertRaises(ValueError):
                    self.read(data)
        with self.assertRaises(ValueError):
            self.read(self.rows[:5])

    def test_one_timeout_fails_the_round(self):
        self.rows[2]["candidate"] = "X"
        rounds = self.read(self.rows[:6])
        self.assertEqual(self.nb["flags"](rounds, "candidate"), [False, True])
        self.assertEqual(self.nb["flags"](rounds, "energy"), [False, False])
