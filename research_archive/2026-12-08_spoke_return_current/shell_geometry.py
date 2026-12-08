"""Load the same labelled shell used for the December 8 angular certificate."""
from pathlib import Path
import runpy

geometry = (Path(__file__).resolve().parents[1]
            / "2026-12-08_angular_response_identifiability" / "icosahedron_five_rolls.py")
FACES = runpy.run_path(str(geometry))["FACES"]
