# S1/S2 — all four torons, connected magnetic correlation, exact covariance bound and active hand simulation
13 December 2026. Conditional mathematics and executed simulations, no physical gate closure, RH work, measured input, target fitting or new Delta insertion. No manager-validated breakthrough.

## Reproduction and verification
All four replay parts read back with matching local Git blob hashes: 145838e9f19bc7b3801bbdaaa2961eee189b20a2, 290c0a0e2be236c87125d7ec2798513b39238643, 7a35e0d321255390325070e9db8437c1a4acd311, bc8c848534f0191b389c6b8765f7b2f251f17def. Detailed REPORT.md, exact stdout, failed attempt log, code, source provenance and SHA256SUMS in archive. First extract previous S1 120617Z archive (SHA256 21b808953cb41498cc9df9f097fd99156b3759686ad883ef1784da8993ce44e8, every member checked in this run) in a separate directory. Overlay new archive in it:
```sh
cat replay.part0*.b64 | base64 -d > replay.tar.xz
echo '23a5e66c30769ece4841604fe3472792d282c517e807506e64eb0d31415d89e4  replay.tar.xz' | sha256sum -c
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python alltor.py 4 2 128 131301 1
python alltor.py 6 2 48 131306
python magnetic.py 4 2 128 131307
python magnetic.py 6 2 128 131308
python magnetic.py 8 2 64 131309
python magnetic.py 4 3 16 131310
python covariance_bound.py
python active_hand.py
```
Python3 NumPy SciPy SymPy. Earlier replay supplies full.py, mass.py, slab.py, toron.py, spectra.npz. All original source bytes remain upstream. All seven private Dec8 archives and two Dec9 files materialized; report openings, final-two charge, excitation pp1–2 and replay README inspected, not exhaustive replay. Both original ledgers, programme, registry, Dec9 assignment, latest manager 121633Z crosswalk, C1 121806Z, J1 115602Z, A2 122110Z read; long combined retrieval partially truncated.

## 1. Four-toron all-link compact chart
Analytic flat Fourier determinant and all four toron score/contact jets independently match dense full-link eigensolve at arbitrary torons to absolute 9.4e-10. All four torons sampled from product of midpoint histograms with uniform defensive tails, exact importance ratio full nonflat W/q; 888 mass labels (43 classes), all shared triangles, matter before Haar. 352 links N128, 528 links N48: ESS106.29,41.39, nonflat log correction range .219,.136. Static connected relative determinant source 44.0383874 (block SE .00741), 43.0709069 (SE .00818). Transverse coexact y line-integral source temporal Fourier responses at 528 links: k0r 45528.7960 (SE11.2689), k1r 45611.8082 (SE13.1208), k2r 45739.4629 (SE13.0822), k3r 45807.9195 (SE11.5497); norms printed. Not the physical photon residue. 528-link N128 attempt timed out at 96; no partial estimate used.

Exact four-toron control variate: J=-d log W, H=dJ/dh; periodicity gives E[J]=0, E[H-J²]=0. Flat J0,H0 periodic too, E[H0-J0 J]=0 under FULL measure. Thus E[(H-H0)-(J-J0)J]=0. Corrected 528-link residual (-.0000286,-618.65,-146.99,-164.80), block SE (.0000539,1495.98,1358.12,1373.32), compared raw toron connected (1.07,-236771,133115,171296). Exact identity, not certified quadrature. Fixed screw seam, minimal compact phase tent, gain1/256 and original Wilson constants remain premises. C1 full compact support certificate read for 528 links; other volumes tested in real coexact chart only. Full 190/H64/24 joint measure not integrated, no imposed replacement.

## 2. Actual local magnetic correlator
B_t = L^(-3/2) sum_x exp(i k(x1+t/2+1/2)) F_xy(t,x)/delta, k=2pi/L. Translation forces its conditional and unconditional mean zero; local gauge-invariant plaquette, unlike flat Gaussian Hessian. Translation averaged FFT connected power, real inverse FFT temporal correlation. (Nt,L)=(4,2),(6,2),(8,2),(4,3), sample counts128,128,64,16, ESS117.83,119.10,55.73,15.81. C(0)=.0903213,.0826466,.0796259,.0725431; C(2)=.0096993,.0013789,.0029201,.0007792; block SE .003368,.001988,.004662,.005196. At L3 C(1)=.0102944 (SE .004405). L2 B_t=i^(t+1) times real amplitude exactly, hence real odd-time correlation vanishes irrespective of dynamics. Use two-step coframe translation; no physical mass inference from odd lags. Long-time gap not resolved, gauge-only comparator and negative/noisy results retained, no continuum claim.

## 3. Rigorous conditional covariance upper bound
Assume C1 121806Z published uniform nonflat gap and positive coexact curvature on 6x2^3. Brascamp-Lieb gives Cov(a|h)<=Q^-1 for Q=delta^-2 C*C-diag(hsp,ht) using convex tent and determinant Hessian bound, extended by +infinity outside convex chart (smooth convex approximation). Translation kills conditional means for all nonzero momenta, so bound survives averaging all torons. Independent Gaussian-integer Fourier curl C at q=(0,pi,0,0), exact Cg=0, rational basis N for g-perp, rational outward bounds hsp=1790065,ht=102921. Exact positive LDL pivots (min5.32357 decimal). Magnetic source row C_xy gives rational bound C_xy N [N*(C*C-delta² D)N]^-1 N* C_xy* = .456853627561504742, full exact rational stdout. Simulation power .0854044 (SE .00827) compatible. C1 uniform gap and support assumptions not independently fully replayed; this is a finite-volume conditional bound, not a physical pole or limit. Same translation removes between-toron variance of nonzero momentum relative current, not its contact term.

## 4. S2 active two-joint tracking
Original archived urt_prescribe weights, source engineering/chaos_lab/src/urt_control.py blob f90bcd4f23e34e58070c033c177599fbeaba063f. Actual source returns weights not actuator map. Explicit surrogate two unit rods at hanging equilibrium, M=[[8/3,5/6],[5/6,1/3]], G=[[2,.5],[.5,.5]], active torque M qrefdd+G qref-K e-D edot for predetermined multisine. D=K, trace2 budget; 16 fixed URT projection orientations, uniform I, inertia-aware 2M/trM, feedforward-only. 32 held-out initial states, same reference, exact matrix exponential vs RK4 max error1.55e-8. Plant work and error heat ledger residual <=2.25e-9. Median RMS feedforward .037822, uniform .013644, inertia .012914, URT .013230–.014020. Positive work medians .026918,.026475,.026123,URT .026378–.026623. Inertia peak torque .2493 vs URT .2054–.2128, tradeoff. No orientation selected. Active torque supplied externally; not autonomous native actuation, not Optimus or experiment. Archive retains all outcomes.

## Manager register and next
S1-ALLTORON-CURRENT (S1/C1/N1/J1, V1/D2): replay jets/Stein identity; certify missing compact charts, matched even L=4,6 and longer Nt with independent error-controlled chain/quadrature. Closure physical pole/residue in normalized common action and clock. S1-MAG-BL (S1/C1/V1): independently validate global curvature premise and exact mode bound; extend to low spatial momenta and certified OS spectral interval. S1-CLOCK-JOIN (B1/J1/L1/S1,V1): derive actual 190/H64/24 join, time, charge, gain and manager null measure rather than selecting seam. S2-HAND-ACTIVE (S1/A2/D2,V1): derive actual sensor-actuator map and powered reference; calibrated nonlinear contact benchmark at matched torque/energy budgets. Retain negative outcomes. No experiment or gate promotion.

Start 13:01:38, last new calculation approximately13:09:35; elapsed active-work proxy about8min includes retrieval/coding. Ten active minutes and 80% constructive share not independently metered; no idle padding. Full private checkpoint and verified public archive saved. No schedules changed.
