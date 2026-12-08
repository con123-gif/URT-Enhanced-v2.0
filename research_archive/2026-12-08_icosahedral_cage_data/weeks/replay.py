"""Download the seven source files, verify them, and recalculate the published results."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from hashlib import file_digest
import json
import math
import os
from pathlib import Path
from shutil import copyfile, copyfileobj
from tempfile import TemporaryDirectory
from urllib.request import urlopen

# Multi-process runs need only one BLAS thread per worker.
for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"

from check_shells import analyze
from mobile import audit
from strict_interior_series import run as certify_observations
from validate_interior import run as certify_seeds

HERE = Path(__file__).resolve().parent
SOURCES = json.loads((HERE / "sources.json").read_text())
MOBILE_COUNT_KEYS = (
    "seeded_cages", "seed_nonconvex_link", "segments", "segments_start_at_hub",
    "tracked_frames", "tracked_intervals", "port_frames", "outward_region_crossings",
    "complete_region_excursions", "same_port_on_return", "successive_complete_pairs",
)


def get_source(item, cache):
    cache.mkdir(parents=True, exist_ok=True)
    target = cache / item["filename"]
    if not target.exists():
        with TemporaryDirectory(dir=cache) as temp:
            downloaded = Path(temp) / target.name
            with urlopen(item["url"], timeout=120) as response, downloaded.open("wb") as sink:
                copyfileobj(response, sink)
            verify_source(downloaded, item)
            downloaded.replace(target)
    else:
        verify_source(target, item)
    return target


def verify_source(path, item):
    with path.open("rb") as source:
        digest = file_digest(source, "sha256").hexdigest()
    if digest != item["sha256"] or path.stat().st_size != item["compressed_bytes"]:
        raise ValueError(f"Source digest or size mismatch: {path}")


def recalculate(job):
    item, cache, work = job
    source = get_source(item, cache)
    run_directory = work / source.name
    run_directory.mkdir(parents=True, exist_ok=True)
    local = run_directory / source.name
    if not local.exists():
        try:
            os.link(source, local)
        except OSError:
            copyfile(source, local)
    verify_source(local, item)
    geometry = analyze(local)
    first = certify_seeds(local)
    time_series = certify_observations(local)
    seeds = local.with_suffix(".cages.json")
    result = dict(geometry=geometry, first_frame_certificate=first,
                  framewise_certificate=time_series,
                  all_seeds=audit(local, seeds), certified_seeds=audit(local, seeds, True))
    return source.name, result


def totals(samples):
    def summed(counters):
        total = Counter()
        for counts in counters:
            total.update(counts)
        return dict(sorted(total.items()))

    values = list(samples.values())
    total = dict(
        sequences=len(values),
        frames=sum(row["geometry"]["frames"] for row in values),
        geometry_counts=summed(row["geometry"]["counts"] for row in values),
        first_frame_certified_seeds=sum(
            row["first_frame_certificate"]["first_cages_with_empty_circumballs_strictly_inside_sample_hull"]
            for row in values
        ),
        framewise_counts=summed(row["framewise_certificate"]["counts"] for row in values),
        gap_sighting_changes=sum(len(row["geometry"]["changed_occupants"]) for row in values),
    )
    total["gap_sighting_changes_coobserved"] = sum(
        change["coobserved_frames"] > 0
        for row in values for change in row["geometry"]["changed_occupants"]
    )
    for population in ("all_seeds", "certified_seeds"):
        total[population] = {}
        for rule in ("same_labelled_hull", "all_intact_segments", "original_ids_only"):
            counts = summed(row[population]["stats"][rule] for row in values)
            counts = {key: counts.get(key, 0) for key in MOBILE_COUNT_KEYS}
            assert counts["tracked_frames"] == counts["segments"] + counts["tracked_intervals"]
            assert counts["same_port_on_return"] <= counts["complete_region_excursions"]
            assert counts["complete_region_excursions"] <= counts["outward_region_crossings"]
            counts["max_hub_distance_over_nearest_port_distance"] = max(
                row[population]["max_hub_distance_over_nearest_port_distance"][rule]
                for row in values
            )
            total[population][rule] = counts
    return total


def compare(actual, expected, path="results"):
    if isinstance(expected, dict):
        if actual.keys() != expected.keys():
            raise AssertionError(f"Different keys at {path}")
        for key in expected:
            compare(actual[key], expected[key], f"{path}.{key}")
    elif isinstance(expected, (list, tuple)):
        if len(actual) != len(expected):
            raise AssertionError(f"Different lengths at {path}")
        for i, (left, right) in enumerate(zip(actual, expected)):
            compare(left, right, f"{path}[{i}]")
    elif isinstance(expected, float):
        if not math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-11):
            raise AssertionError(f"{path}: {actual} vs {expected}")
    elif actual != expected:
        raise AssertionError(f"{path}: {actual} vs {expected}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("weeks-cache"),
                        help="Source archive directory, populated on demand")
    parser.add_argument("--work", type=Path, default=Path("weeks-replay"),
                        help="Directory for regenerated records and intermediate products")
    parser.add_argument("--jobs", type=int, default=1, help="Samples processed in parallel")
    parser.add_argument("--sample", choices=[s["filename"] for s in SOURCES],
                        help="Recalculate one sample only")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    expected = json.loads((HERE / "results.json").read_text())
    samples = [s for s in SOURCES if args.sample is None or s["filename"] == args.sample]
    jobs = [(s, args.cache.resolve(), args.work.resolve()) for s in samples]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        records = dict(pool.map(recalculate, jobs))
    result = dict(totals=totals(records), samples=records)
    destination = args.work / ("results.json" if args.sample is None else f"{args.sample}.results.json")
    destination.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    if args.sample is None:
        compare(result, expected)
    else:
        compare(records[args.sample], expected["samples"][args.sample])
    print(f"Verified {len(records)} sequence(s). Recalculated data: {destination}")


if __name__ == "__main__":
    main()
