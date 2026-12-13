# A1/A2 — exact all-rate coherent face clock and energy-resolved finite battery
Run 20261213T192301Z. Candidate mathematics, not physical closure. Independent certification pending. No RH work, schedule changes, measured input, fitted dynamics or target insertion.

## Reproduce
From this directory:
```sh
cat replay.part0{0,1,2,3,4,5}.b64 | base64 -d > replay.tar.xz
sha256sum replay.tar.xz
mkdir replay && tar -xJf replay.tar.xz -C replay
cd replay
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1
python -u quantum_poly.py Z
python -u quantum_poly.py P
python -u quantum_direct.py
python -u mixture.py
python -u battery.py
python -u secular_marks.py
```
Archive SHA256: 67508f6c83b280f29947e61b3e0d2ab0c6ce81b6c08bffd709b1f9ad5c0fbc4c. Python3, SymPy, NumPy, SciPy. Detailed proof, assumptions, raw exact coefficients, numerical outputs, alternative code and failure logs in archive REPORT.md and logs. All six public parts read back; Git blob hashes match local files exactly:
- 00 72279c3cb25f0eda49da566097192dc7d16abf28
- 01 26b2ad99acfc2658d39bad4c1b346e102db5cee4
- 02 07a3b25cf1f0010f36b06a12bd7c5fc943f3629f
- 03 97f4fa3934eaec0a64c1576dd0ceedbb572d8a00
- 04 74b45e35e8d49d9166069bc14840e1b2c7eb5c76
- 05 0a300b3258a9a5b26fef8af965b0e02091cad992

## Provenance
Branch STATE, RESEARCH_STATE, PROGRAMME, A–F registry and Dec9 allocation read; relevant excerpts for long documents. Latest manager 181344Z REPORT/CROSSWALK 5f2dd641942e1aab6b841a8c6239264e7597b57b / 55b715e082da49a5225b7cce070b9b6ac5822d97. R1-TETRA-CLOCK/R1-PRIMITIVE oldest ready. Prior worker 183620Z report commit 5b4f25cce9a627569a8e138df8bb743353b413f7. Sibling geometry 185124Z and energy 185323Z read. Seven Dec8 packages and both Dec9 assets retrieved; relevant reports/first pages/inventories inspected, not exhaustive replay. Native public NOV7 source pin e24778c6d47ffa1b4eba7e1c884840313324c859, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Reconstructed geometry using prior public replay, not executing original frozen constants. No private source redistribution. All-five 190/H64/24 architecture retained; extensions distinguished.

## Constructive results
**All-rate exact coherent monitor.** H=15I−pair-flip adjacency, N=sum_f F_f. Each 32-history parity has 12 vertex-like and 20 face-like words. Spectral matrix units for 3 coupled two-dimensional blocks of H with (a,c,b)=(10,6,60),(15−sqrt5,13+sqrt5,10+2sqrt5),(15+sqrt5,13−sqrt5,10−2sqrt5), multiplicities1,3,3. H in units [[a,1],[b,c]], occupancy N diag(0,4) or diag(5,1). Singletons A16 rank5, C16 rank9, C18 rank4. Dark rank5 in Z excluded in conditional bright event statistics. Integrated coherent monitor propagator K=−iH−rN/2 via exact paired-block polynomial adjugates of dimension at most4, with stationary post-face F_f/4. Normalize exactly. For every r>0, coefficient-ratio bounds give adjacency Z in [22877/127600,3/8], P in [82217/523600,55167468912145743/183222430125479600]. Both strictly above3/20, including arbitrary stationary parity mixtures and arbitrary positive relative rates. Z monotonic; P derivative has one positive root in r², bracket [2690901/28405,268948/2839], maximum. Exact r=1 Z11029590860346531/38525824135610000, P13772791648881607476149257421727471/54446429045654940910723677411347350. Six rates each independently compared with full numerical Lyapunov, errors below5e−15. This excludes this conditional instrument, not all physical actions.

**Sampled coherent parity mixtures.** Derive exact adjacency, five-step survival and one-orientation return polynomials before target comparison. Classification only: eliminate free face-conditioned parity weight to test simultaneous target equations. One admissible all-sample pair x=cos(2t)≈.8003477144677253,p≈.1997790782945, survival .0002631029221427; changed-history samples no valid finite time. x=1 limiting pure Z undefined at zero changed events. No inferred pair used in dynamics. Demonstrates fit freedom, not selected physics.

**Alternative energy-conserving secular instrument.** From native H spectrum E=0,10,16,18, decompose F_f into J_fω=Σ_{E'−E=ω}P_E'F_fP_E. Exact interpolation projectors. Embed |E,a> into |E,a>|(18−E)/2> of battery levels2n, n=0..9. On shell each jump commutes with H_total and adjoint pairing makes the common-rate generator trace-preserving, selfadjoint and unital. Fixed algebra M5⊕CI27⊕CI32: commuting all jumps implies commuting F_f and [H,F_f], hence constant bright diagonal along connected bright edges and only rank5 dark block remains. Full 1024×1024 checks nullities26/1, gaps .19098300562505/.42946617701136 in relative units. Multiple initial states evolved through t=1,10,30. Initial uniform E=0 dE/dt=30r, final mean E400/27 or15 and battery86/27 or3, total18. Explicit source within extension, no global unique attractor, no clock phase lock. Total Hamiltonian constant on shell; cannot import bare H as free time evolution. Physical pointer and entropy reservoir not derived.

No-click Nsec=ΣP_E N P_E; S(t)=Tr(e^(−rNsec t)ρ), reset by normalized J_fω e^(−rNsec t/2)ρe^(−rNsec t/2)J_fω†. Stationary gap probabilities both parities: zero49/128; each sign of (2,6,8,10,16,18) has (39/256,21/256,3/64,3/256,3/256,1/256). Mean wait d/(80r), at unit rate variances Z1129/3840 P127/385. Exact secular adjacency equals coherent weak-rate limit by Liouville Schur complement; Z22877/127600 P82217/523600. Same label Z27741/255200 P180469/1243550. Five-step survival .00030338397181103654 / .00016647775832658176; one-orientation simple return .0018855130959573325 / .023218889072359496 (numeric), inverse equal. Relative waiting law does not select a physical rate. No empirical observation or clock normalization claimed.

## Manager register
- R1-TETRA-CLOCK / A2-QUANTUM-MARK (A/G; V checker): reproduce paired adjugates and mixture classification; input actual common moving-contact action; derive physical event instrument, rate and preparation, predict adjacency and signed return before measurement.
- A2-BATTERY-SECULAR (A/E/J/T; V checker): independently reproduce fixed algebra, gap law and slow monitor limit; derive finite autonomous Hamiltonian pointer/encounter mechanism with native geometric reservoir, entropy/recharge and physical time. Closure energy balance and gain-free recovery trajectory plus phase lock, not imposed CP rates.
- A1 primitive q/D6→H3, dictionary/frame/chronology, 24-step clock, 80/81 and angular 3/20 remain open. Preserve all-five hidden-sector programme; do not interpret conditional models as physical laws.

Timing: pickup19:23:01 UTC; substantive calculations through after19:33:20, ~619s wall proxy (active-time and 80% fraction uninstrumented; no idle padding). First brute matrix-unit verification and P exact rational gcd timed out/stalled; alternative factored polynomial adjugates completed both. Initial field zero-comparison issue corrected and replayed. No qualifying independently validated physical breakthrough.
