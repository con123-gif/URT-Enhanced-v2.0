#!/bin/bash
# Runs every script added with the 2026-12-20 correction, in order; logs next to the scripts. ~15 min on 2 CPUs.
set -e
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=2
{ python3 faithful_growth.py 2 600; for N in 2000 4000 8000; do python3 faithful_growth.py 3 $N; done; } 2>&1 | grep -v "^  N=" > faithful_growth.log
python3 faithful_growth_nd.py 4 3000 2>&1 | grep -v "^  N=" > faithful_growth_4d.log
python3 faithful_space.py > faithful_space.log 2>&1
python3 faithful_sqw.py 2>&1 | grep -v "^\s*\[" > faithful_sqw.log
python3 maxwell_check.py > maxwell_check.log 2>&1
python3 euclidean_copy.py > euclidean_copy.log 2>&1
python3 copy_rule_nogo.py > copy_rule_nogo.log 2>&1
python3 sphere_closure_faithful.py > sphere_closure_faithful.log 2>&1
python3 trapping_faithful.py > trapping_faithful.log 2>&1
echo ALL_DONE >> trapping_faithful.log
