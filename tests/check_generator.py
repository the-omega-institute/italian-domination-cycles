"""Recompute the published integer coefficient tables in a scratch directory."""

import csv
import json
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
GENERATED = ("coefficients.csv", "coefficients.json", "certificate.json")


class CycleGenerator(unittest.TestCase):
    def test_regeneration(self):
        with tempfile.TemporaryDirectory() as directory:
            scratch = Path(directory)
            script = scratch / "generate_data.py"
            shutil.copyfile(ROOT / script.name, script)
            runpy.run_path(str(script), run_name="__main__")
            for name in GENERATED:
                with self.subTest(artifact=name):
                    self.assertEqual((scratch / name).read_bytes(), (ROOT / name).read_bytes())
            rows = json.loads((scratch / "coefficients.json").read_bytes())
            with Path(__file__).with_name("cycle_expectations.tsv").open() as fixture:
                for row in csv.DictReader(fixture, delimiter="\t"):
                    n = int(row["n"])
                    counts = [int(row[column]) for column in ("all_twos", "one_one", "deficit_two")]
                    with self.subTest(n=n):
                        self.assertEqual(list(reversed(rows[str(n)][2 * n - 2:])), counts)


if __name__ == "__main__":
    unittest.main(verbosity=2)
