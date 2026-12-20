"""Recompute the mirror obstruction, link model and cycle ranks in isolation."""
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def verify():
    if not __debug__:
        raise RuntimeError("The numerical checks require Python assertions.")
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    env.pop("PYTHONOPTIMIZE", None)
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name in ("old.py", "tri.py", "algebra.py", "test.py", "pent.py",
                     "shortest.py", "points.csv", "reverse.csv", "faithful_D4_N3000.npz"):
            shutil.copyfile(HERE / name, work / name)
        for args in (["old.py"], ["algebra.py"], ["test.py"], ["pent.py"],
                     ["shortest.py"], ["shortest.py", "faithful_D4_N3000.npz"]):
            subprocess.run([sys.executable, *args], cwd=work, env=env, check=True)
        for table in ("shortest.csv", "upstream.csv"):
            with (HERE / table).open(newline="") as src, (work / table).open(newline="") as gen:
                expected = list(csv.DictReader(src))
                actual = list(csv.DictReader(gen))
            if not actual or expected != actual:
                raise AssertionError(f"Signed cycle counts changed in {table}")
            for row in actual:
                if int(row["length"]) == 5 and (int(row["extra_nullity"]) or int(row["uncovered_links"])):
                    raise AssertionError(row)
        print("Confirmed the D4 mirror counterexample, the matched link-model checks "
              "and signed cycle ranks for the three supplied graphs.")


if __name__ == "__main__":
    verify()
