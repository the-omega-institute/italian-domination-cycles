"""Run the published SymPy validator against the archived coefficients in scratch."""

import csv
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import sys
import tempfile
import unittest

import mpmath
import sympy


ROOT = Path(__file__).resolve().parents[1]


class CycleArchive(unittest.TestCase):
    def test_validate_deficits(self):
        with tempfile.TemporaryDirectory() as directory:
            scratch = Path(directory)
            script = scratch / "validate_deficits.py"
            shutil.copyfile(ROOT / script.name, script)
            shutil.copyfile(ROOT / "coefficients.json", scratch / "coefficients.json")
            runpy.run_path(str(script), run_name="__main__")
            name = "deficit_formulas.json"
            self.assertEqual((scratch / name).read_bytes(), (ROOT / name).read_bytes())

            formulas = json.loads((scratch / "deficit_formulas.json").read_bytes())
            with Path(__file__).with_name("cycle_expectations.tsv").open() as fixture:
                cases = csv.DictReader(fixture, delimiter="\t")
                for row in cases:
                    n = int(row["n"])
                    for deficit, column in enumerate(("all_twos", "one_one", "deficit_two")):
                        with self.subTest(n=n, deficit=deficit):
                            count = int(row[column])
                            formula = sympy.sympify(formulas[str(deficit)]["polynomial"])
                            self.assertEqual(formula.subs(sympy.Symbol("n"), n), count)


if __name__ == "__main__":
    binary = Path(sys.executable).resolve()
    print(f"Python {sys.version.split()[0]} {binary} SHA-256 {hashlib.sha256(binary.read_bytes()).hexdigest()}")
    for module in (sympy, mpmath):
        source = Path(module.__file__)
        print(f"{module.__name__} {module.__version__} {source} SHA-256 {hashlib.sha256(source.read_bytes()).hexdigest()}")
    unittest.main(verbosity=2)
