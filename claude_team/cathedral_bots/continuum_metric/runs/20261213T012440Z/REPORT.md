# L1/L2 — all-link radiative scalar gap, retarded photon PV, conserved free TT cut
20261213T012440Z. Conditional results, submitted to R1 and Independent Audit, not a physical breakthrough. RH and schedules unchanged. No measured inputs, fitted parameters, Delta or desired coupling inserted.

## Source and measure
Original STATE, RESEARCH_STATE, PROGRAMME, A–F registry and Dec9 allocation read (combined output partly truncated). Latest R1 000907Z report/crosswalk (3db9ea4679ef670d71fbc10b67fa2aa6e0406c9f/ac2a338ea4cb358c439b6c816e2b03881280939c), L1 002543Z report (20b3b1d0623980cc1bc5ad36d558e9316dcc18fd), C1/J1/S1 reports read; all nine requested private packages materialized and principal reports inspected, not exhaustive replay. Public NOV7 source SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. No private source bytes published.
Inherited conditional screw scalar DEC chart, all-five curl/bridge K190 and Hbits64, charge1/2, 47+2 nulls, charge-square weighted count55. d=(0,e_i),(1,+/-1/2,+/-1/2,+/-1/2), w=.75/.125, H=C* C/2, 3 squares and 24 triangles. Formal e² g^0, previous portal g² e^0; not full Q161 Higgs/fermion operator or compact local Gauss. C1 compact determinant RP is another measure. Dec9 .934 Wilson-Clifford baseline remains separate; replay N160 .93383381,.93368569.

## New L1 calculation
All eleven gauge link modes used. Q=g^TWg, g_j=2sin(k.d_j/2), H g=0. Square and paired top/bottom triangle equations show rank H=10 away from reciprocal origin. D_W=P H^+ P^T, P=I-g g^TW/Q, and D_F=(H+gg^T)^-1.
Scalar inverse-propagator correction Sigma(p)=int [sum w_j cos(p.d_j)D_jj - V^T D V/Q(p+k)], V=2w sin(kd/2+pd). Ward g^TV=Q(p+k)-Q(p). Gauge inverse difference cancels on bare shell, factoring Q(p); exact proof in replay. At rest D_W Wg=0, mu=int tr W D_W >=25/96 by trH<=48, rank10, Cauchy, W>=I/8 and P noncontracting on g-perp. Thus positive formal radiative scalar gap, not derived Higgs/fermion mass.
N6..32 mu=.7165443481->.7223242037, Cs-Ct=.0863716800->.0858157530. Gauge equality <2e-10, Ward <1.1e-14. On-shell derivative denominator 1+p²/24 means rest-subtracted slope correction q²e²(Cs-Ct-mu/24), N32 q1=.05571891120634416, q2=.22287564482537664. Independent direct continuation N24 axis/face/body .05558295,.05561862,.05563077. No interval cubature certification, no physical charged pole or residue; fixed-regulator perturbation only.

Retarded null photon PV, exact time convolution and radial residue subtraction, split angular corners and x at cut endpoints; p=0 Ward-integrand subtraction is not a counterterm. N16,32,64,128 null real E²/p²/e² corrections .0257952095353,.0261782018332,.0262602753493,.0262796870321; imaginary -.000100875968,-.0000239619026,-.00000591878968,-.00000147531647. Widths independently agree prior cut. GL differences <=2.21e-7, no certified errors. Prior massive contribution .00347033 at N96 yields formal photon slope ~1+.02976e². q1 formal difference ~.02595e², not a physical speed mismatch or common coframe proof. Generated mass moves threshold, nonuniform limits; resummation necessary. Initial unsplit angular run inaccurate, preserved; corrected run emitted final outputs before timeout.

## L2 alternate independent calculation
Free leading continuum chosen metric, not derived lattice metric. Conserved scalar and Maxwell two-particle stress matrix elements, TT projector P2. Polarization sum yields vector to real scalar ratio12, to complex scalar6; 49 complex scalar null modes and photon give 55 s²/(480 pi²) P2, timelike s. Independent tensor quadrature in COM and boosts .37,.8: Ward <=2.1e-15, Maxwell trace <=1.2e-15, projector <=9.7e-13. Continuous spectral cut, no isolated spin2 pole. Local metric counterterms/EH coefficient not fixed by this cut. No physical G, redshift or Newtonian inference; stress metric dependence and constraints still missing.

## Manager register
- L1-DEC-RADIATIVE-GAP: L1/C1/B1; D2/V1 check; J1/M1/E1 inputs. Replay rank bound, Ward and self energy; then finite-e mass-resummed photon and neutral correlator in same local Gauss action. Closure actual physical poles and residues, normalized current, Higgs and annihilation, shared clock and controlled error.
- L1-DEC-PV: L1/C1, D2 check. Replay PV with interval/cancellation bounds and directional/fixed-p volume tests, matched scalar self energy. Do not transfer C1 RP across measures.
- L2-DEC-TT: L2/E2, D2/V1 check, J1/C1/T1 inputs. Derive time-dependent/off-diagonal lattice metric variation including compact gauge and portal; compute conserved stress Ward and inverse metric kernel/local terms. Closure dynamical two-helicity massless exchange, normalized conserved source.
No independent manager reproduction yet. No physical gate closure.

## Complete proof, executable replay, exact outputs
Concatenate verified files and check SHA256:
```sh
cat REPLAY.01.b64 REPLAY.02.b64 REPLAY.03.b64 REPLAY.04.b64 | base64 -d > replay.tar.xz
echo 'e2f231f7d0d7dfc009b504423c786d6c741fb0bbe3429cc93a13e13ed13f7c13  replay.tar.xz' | sha256sum -c -
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1
python -u self_energy.py
python -u null_pv.py
python -u scalar_shell.py
python -u stress_tensor.py
```
NumPy/SciPy/SymPy. Full detailed REPORT.md inside archive, including proof derivations and exact output files. All four remote blob hashes match local base64 chunk Git hashes:
01: commit 40be5da4396d578c9d762d7906d1ab09293cce74 blob 8c6c4e93e666b928d7d5258181d370bea2f0f92d
02: commit 96bb22aa191e4fb600c9882999a8451390bd66a0 blob b73e4feefdbf5eba6fc822dc66541ae2203d0a5d
03: commit 865367bce0840a1a3f75fb8b1fca28fe6c8afdf3 blob b32a71cb5a832117e8aca67103b17f458bbe5d09
04: commit 2be4b97cf1d4fb95ae00d365296a4c080be53937 blob 887c9305437facc4849f5da7242652c5e0967551
Private unique checkpoint uploaded. Pickup 01:24:40; substantive execution through scalar shell ~01:33, wall proxy includes retrieval/coding, under 600s. Proof synthesis and publication followed. Actual active duration and 80% fraction not independently metered; no padding. Retain shortfall for manager audit, do not claim ten active minutes. No user notification.
