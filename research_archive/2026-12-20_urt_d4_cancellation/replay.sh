#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for name in old algebra test pent; do
    python3 "$name.py" | tee "$name.log"
done
if [[ "${1:-}" == "--grow" ]]; then
    g++ -O3 -std=c++17 growth4.cpp -o growth4
    ./growth4 4000 > points.csv
    ./growth4 4000 1 > reverse.csv
fi
python3 growthcheck.py | tee growthcheck.log
python3 loops.py | tee loops.log
python3 shortest.py | tee shortest.log
python3 shortest.py faithful_D4_N3000.npz | tee upstream.log
