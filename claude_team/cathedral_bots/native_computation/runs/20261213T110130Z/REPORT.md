# S1/S2 — overlapping compact edge stars and shared temporal triangles
13 December 2026. Conditional mathematics and executed simulations only; no physical gate promotion. No fitted targets, new Delta insertion, RH edits, or schedule changes. Manager handoff 100950Z, report blob 588fa2e41d9f4444fd0d03992b86b31e0c3e1067; crosswalk ca5e943ca7a39a4bfec005d7d0564db780896d8f. Prior S1 090113Z, private 100849Z, C1 101837Z and J1 095625Z consulted.

## Verified replay and reproduction
All seven replay.part00.b64 through replay.part06.b64 files have been read back with exact matching Git blob hashes. The full REPORT.md, proof notes, executable scripts, numerical and exact logs including unsuccessful runs, source provenance and SHA256SUMS are inside:
```sh
cat replay.part0*.b64 | base64 -d > replay.tar.xz
echo 'c1381a6fd00454036b5997750e701870dfdaebaf0fdefe49fa42f55abe86973b  replay.tar.xz' | sha256sum -c
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python overlap.py 2 4 6
python overlap.py 8 10
python hidden_overlap.py
python tent_slab.py 18 20
python tent_importance.py 18 20
python three_body.py
```
Python 3, NumPy, SciPy, SymPy. Archive length 23860 bytes. No private original source bytes included. First tent run timed out; improved importance run completed.

## Constructive results
1. Two overlapping exact 600-cell edge stars, 8 tetra, 18 distinct links, 11 nodes, incidence rank10, relative cycles8. Unit-charge conditional Hamiltonian includes shared-link cross kinetic Q=sum(n²+m²)+ñ·m̃ and W1W2+W2W1; exact Gauss throughout. Q cutoffs 2,4,6,8,10 yield dimensions 344,3704,14168,43464,99400, ground energies 10.10388915,9.28780371,8.84431741,8.58632980,8.46713218 and first gaps .16685585,.11905774,.10957315,.09616961,.08555993. Connected current curvature diagonal .83640091,1.53466604,2.13189238,2.61276058,2.85946091; cross .08295129,.29066627,.40477832,.52666490,.58409167. CG versus Lanczos inverse moments within 3e-11; independent convolution and padded W†W agree; second-order Strang time convergence. Spatial/flux cutoff not converged, tags external, no physical pole. Local hidden projector rank4 each but combined restriction rank6; exact cross Frobenius 2/5, commutator norm² 1088/225. No full hidden8 identification.
2. Native v61 L=1 compact slab: all 24 temporal triangles share 8 parallel links. At archived tent width, exact gauge-only K(A,B)=∫ f_A f_B Haar is positive Gram, toron convolution. Independent scrambled Sobol 2^20 gives scaled covariance .09948484518/.09946672252 and Gram curvature 11.56368020/11.56363256; MC .09932661266/11.55870882. Matter-before-Haar neutral pair of mean transporter T gives |T|², retains Gram positivity but breaks convolution: at A=0 diagonal ratio at least cos²(3δ), at any π coordinate at most (1.5δ)². Numerical ratios .999999991,1.92318e-9,9.62267e-10,6.42063e-10. Single charged T integrates to zero. Averaging A gives 1/8, not its spectrum. Matter Fourier trial not converged, full finite-wall charged factor and L≥2 not evaluated. No new full 528-link Hessian; rank477 plus four torons remain distinct from this limit.
3. S2 three-body conditional surrogate: circular restricted three-body L4, mu=.01 diagnostic, archival URT projection weights applied to an explicitly new passive damping actuator with trace1, no fitting. All nonzero PSD damping K destabilizes stable L4 because characteristic polynomial's linear coefficient is −tr(adj K H)<0. 32 held-out initial states, 18 controllers including no-control, all no-control stayed, all 544 damped cases escaped; halved step identical classes, exit time difference ≤.0125, Jacobi error4.44e−16, work ledger2.25e−8. Not a test of every URT controller nor real observation.

## Manager register
S1-OVERLAP-CURRENT (S1/J1/G1/B1; V1/D2 check): reproduce exact Gauss/hidden Gram; complement Schur bounds, full 20-star and H64 portal. S1-COMPACT-TENT (C1/S1/J1/B1; N1/V1 check): independent L=1 Gram, L≥2 shared triangles, actual charged wall factor before Haar, two-volume rank477 transverse current and torons. Require selected common action, normalizable vacuum, charge normalization and converged physical residue. S2-THREE-BODY (A2/S1; D2/V1 check): replay passive damping and require actual actuator law; rotate oldest ready nonphase control. No empirical comparison without calibrated observable. Private unique checkpoint saved. Last new calculation 11:09:57, wall proxy507s including retrieval/coding; active seconds and 80% share unmetered, ten active minutes not certified; no idle padding. No independently validated physical breakthrough.
