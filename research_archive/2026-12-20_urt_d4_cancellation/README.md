# Does the four-dimensional cancellation survive?

The original nearest-neighbour mirror model fails at fourth order. A link model on the same D4 lattice preserves the gradient cancellation exactly and removes the previously exhibited negative spectral weight. The field and the action change. There is no fit, and the original scalar recurrence does not force this change.

This independent URT review follows [the corrected replication proposal](../../claude_team/proposals/2026-12-20_replication_orientation_closure.md) at commit `25b9e9f`. It uses the D4 mirror operator and the exported four-dimensional contact graph. It does not run the Cathedral engine.

**Status** — CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite checks. The link model is conditional. The original mirror kernel has a negative weight. In the revised axial response the negative pole disappears, and the squared propagation coefficient is 1.01855 compared with the scalar reference of 1.

| Undetected independent circulations | Through 3 steps | Through 4 | Through 5 |
|---|---:|---:|---:|
| Replication proposal, 3,000 sites | 5,187 | 134 | 0 |
| First tie, 4,000 sites | 7,162 | 208 | 0 |
| Last tie, 4,000 sites | 7,129 | 180 | 0 |

Five steps suffice on these three graphs. This does not establish a universal length. The two reflection proofs apply to regular D4. Reflection positivity on irregular graphs remains open.

Read the [derivation and limits](Derivation.md), [3,000-site counts](upstream.csv) and [4,000-site counts](shortest.csv).

## Resume here

The signed rank tests and the D4 checks ran locally. Run `python verify.py` to reproduce them in a temporary directory with Python 3.11 or newer, NumPy 2, SciPy and SymPy. This command compares recomputed ranks against the committed tables. A next question is whether any of the three finite graphs admits a time reflection that preserves both adjacency and the signed loop action.

## Replay

Run `bash replay.sh` from this directory in a disposable checkout with Python 3, NumPy, SciPy and SymPy. It uses the supplied graphs and writes logs and CSVs. Use `bash replay.sh --grow` to regenerate both 4,000-site graphs with a C++17 compiler. Computation is in units of a unit link. Random seeds specify diagnostic samples only. Growth tolerances, tie orders, sample sizes and Fourier grids are numerical choices. They do not set the coefficients in the model.

- `old.py` reconstructs the original 24-direction operator, both old reflection failures and the original dispersion table.
- `tri.py` builds all 32 triangles per D4 cell, the full 12-link matrix and a local vector readout. `algebra.py` verifies the integer expansion, the axial block and the symbolic inverse. `test.py` checks gradients, propagators and reflected matrices.
- `pent.py` tests an alternative that penalises every five-cycle. Its negative test is intentional.
- `growth4.cpp` adds a site at an intersection of four unit spheres, counting all contacts without requiring mutually adjacent centres. Overlaps are rejected. More contacts take priority, then smaller radius from the initial vertex, then first or last candidate in the enumeration. Tolerance is 1e-9 for distances, with radii rounded to nine decimal places. Nearly dependent and tangent cases are subject to floating-point tests. This is a numerical growth model, not a proof of unique geometry.
- `growthcheck.py` checks triangle incidence at several sizes. `loops.py` compares unfiltered families and a preliminary local chord or common-neighbour filter on the two independent graphs. Its column “largest_component” counts links connected through selected loops. The final, stricter rule is in `shortest.py`. It tests signed rows against the span of all strictly shorter loops using exact integer operations. It verifies the incidence identity and stops at full cycle rank. Enumeration beyond length five is unnecessary for these inputs. On other graphs an unresolved result is flagged if full rank has not yet been achieved.
- `points.csv` and `reverse.csv` are the two independent point clouds. `faithful_D4_N3000.npz` contains points and edges generated here using the author's Python code at [commit 25b9e9f](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/25b9e9fec0b23e7684528cfd1c95f577d341ea64/claude_team/proposals/2026-12-20_replication_orientation_closure/faithful_growth_nd.py). To regenerate that input run `python3 faithful_growth_nd.py 4 3000` in a separate directory and copy its NPZ here. The same commit includes `d4_line.py` for the mirror convention. The upstream generator uses 1e-7 contact and 1e-9 overlap tolerances. Use the actual edge list it exports.

Numerical ranks refer to exact integer elimination on each particular discrete edge list. Floating-point growth can change a graph even where the macroscopic rule is the same. Files `rp_axis.csv` and `rp_bond.csv` contain diagnostic eigenvalues, with small negative roundoff possible. The proof in the note is independent of the sampled grids.
