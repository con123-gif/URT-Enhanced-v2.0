# Newton’s Cathedral and Pure URT · 12 December 2026

This archive collects the day’s research through 22:59 UTC. It preserves the separate models, assumptions and calculation records. The physical interpretation remains open.

## Start here

| Question | Research note | Executable |
|---|---|---|
| How does the signed graph grow? | [One mark](Cathedral_one_mark.pdf) | [Minimal Python](Cathedral_minimal.py) |
| Can the graph carry the memory? | [Link memory](Cathedral_link_memory.pdf) | [All growth histories](Cathedral_link_memory.py) |
| How do the observables change the weights? | [Hidden weights](Cathedral_weights.pdf) | [Combined comparison](Cathedral_combined.py) |
| What could a magnetic experiment distinguish? | [Magnetic cluster](Cathedral_spin_test.pdf) | [Spin enumeration](Cathedral_spin_test.py) |

[Watch the growth sequence](Cathedral_growth.mp4) · [Original run](Cathedral_run.txt) · [New run logs](runs/) · [Worker inventory](workers/index.csv)

**Status — CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING.** The link-memory construction matches all 48 retained-memory histories from the specified seed. The eight-dimensional response gives equal shares for a single word and 3/8 and 5/8 for the inherited signal. They are squared projections for specified inputs.

**Status — OPEN.** The 12-site magnetic test assumes radial moments and an additional local relaxation rule. Its isolated-cluster predictions depend on how ties are resolved. The calculation supplies no experimental confirmation, universal population, continuum limit or uniquely selected physical coupling.

## Reproduce the calculations

Run from this directory with Python 3.12 and SymPy 1.14.0. Keep assertions enabled.

```sh
python3 Cathedral_minimal.py
python3 -S Cathedral_link_memory.py
python3 Cathedral_spin_test.py
sha256sum -c SHA256SUMS
python3 workers/restore.py
```

All ten top-level Python programs ran in the local research environment before publication. The [combined output](runs/Cathedral_combined.txt) matched the original saved run byte for byte. The logs record that execution separately from GitHub CI.

## Earlier work from the day

- [First relation](Cathedral_first_relation.pdf), [one rule](Cathedral_one_rule.pdf), [passive growth](Cathedral_passive_growth.pdf), [why five](Cathedral_why_five.pdf) and [local comparisons](Cathedral_local_comparisons.pdf).
- [Equal sharing](Cathedral_equal_sharing.pdf), [shape and sound](Cathedral_shape_and_sound.pdf), [trapped motion](Cathedral_trapped_motion.pdf) and [wave limit](Cathedral_wave_limit.pdf).
- [Neutral motion](Cathedral_neutral_motion.pdf), [inertia and charge](Cathedral_inertia_and_charge.pdf), [exchange rule](Cathedral_exchange_rule.pdf) and [coupling](URT_coupling.pdf).
- [Hidden sector](Cathedral_hidden.pdf) and [order](Cathedral_order.pdf).

The 13 original ZIPs contain proofs and replay files. [Supplementary sources](Supplementary_sources.zip) holds 50 additional files including the pasted program, independent checks, renderers and animation source. These preserve the original project layout. Some renderers need the corresponding ZIP contents and local fonts.

## Worker records

The [index](workers/index.csv) lists 544 files from 264 run timestamps, grouped by the 15 project workers. The snapshot includes numerical arrays, archives, reports and replay instructions. Six public text copies omit a private checkpoint identifier or machine-specific paths. Hashes describe the public copies. The index records integrity and provenance, without certifying the scientific claims of each worker.

Three large ZIPs are stored in numbered parts. To reconstruct all 15 ZIPs in a directory of your choice, run `python3 workers/restore.py /path/to/output`. With no argument the script checks every archive and file in memory. It does not execute the archived code. Existing worker histories remain in [claude_team/cathedral_bots](../../claude_team/cathedral_bots/).
