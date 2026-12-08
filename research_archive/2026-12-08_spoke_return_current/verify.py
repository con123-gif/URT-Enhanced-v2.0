"""Run the five finite shell certificates and exit on the first failed assertion."""
from pathlib import Path
import runpy


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for name in ("angular_static_spatial_signature", "microscopic_return_current_check",
                 "equal_flux_check", "spoke_clock_observation", "exact_return_scatterer"):
        print(f"\n{name}", flush=True)
        runpy.run_path(str(folder / (name + ".py")), run_name="__main__")
