# Global variational vacuum uniqueness — exact certification
2026-12-09T040347Z | manager handoff; conditional constructive theorem, not a physical gate closure.

## Provenance and scope
Original NOV7 `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`, Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Source recovered in energy exchange 034756Z private checkpoint; exact blob verified by executable. Read Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, relevant opening docs/RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, seven specified Dec8 package report openings (including native exchange/Wilson charge), private own 031220Z and manager 031600Z report, latest public energy exchange 034756Z (e9539967a142ce4171a81b87874ea7d8f715533e), hidden selector 034049Z (README 4051e71501d2d091b6575f324dbd1ee2c54bf45f) and source interactions 032023Z (08239b9492443120b61f8c970bfbf123957fdaa0). Library semantic filename search missed ZIPs; list and materialization succeeded. Exact certification switches from the bound pair lane to the manager's requested global variational optimization, rather than duplicating the energy exchange kinetic closure. Not an exhaustive historical or CI audit. No RH work or original source changes.

## Candidate and independent derivation
Use manager 031600Z canonical complex oscillator trial family: independent positive Gaussian widths x_i for each active vertex eigenspace/clock mode, v_c for each history quartet/clock mode, and all allowed holomorphic quadratic history displacement coefficients. External quantum time, positive kinetic normalization, fixed holonomy and symmetric unit target-stripped portal/contact gain are explicit hypotheses. Free inert spectator modes are not varied; at trivial holonomy any free zero mode needs a separate treatment, so the trivial-holonomy control is only on the active trial. It is not a claim about a normalizable full unregulated vacuum. Widths are state coordinates, not fitted action coefficients.

Let w_i and O_c be the corresponding positive free frequencies and r_i the active multiplicity. Let G_a=F P_a F^T with F=C Plinear and P_a the native stiffness spectral projector. W_sab=Tr[P_s (G_a o G_b)], where o means entrywise product. Each W is nonnegative by the Schur product theorem and positivity of P_s. The clock sum uses N=24 and c=(s,k+l mod N). Define f=W_sab/(N x_i x_j), D=O_c^2+v_c(x_i+x_j), M=1/2-1/D. With the manager's canonical kinetic and potential conventions, Gaussian contractions give E|B|^2=2f and E||grad B||^2=2(x_i+x_j)E|B|^2 for quadratic portal monomials B (ordered summation includes both permutations). Orthogonal centered Gaussian variables make cross contractions zero except identical unordered pairs. A displacement term costs D E|mu|^2/2 - Re E(mu*B). Completing this square fixes mu=B/D uniquely (as a polynomial, not redundant ordered coefficients), reducing the energy by f/D. Adding the contact energy f/2 and oscillator energies gives

E= sum_i r_i/2 (x_i+w_i^2/x_i-2w_i) + sum_c 2(v_c+O_c^2/v_c-2O_c) + sum_(s,i,j) f M.

This is the same functional as the manager's, independently evaluated using the original full Hodge matrix and exact spectral-weight sum, not the manager's numerical vertex reconstruction. The new result below is global, not a multistart local Hessian test.

## Exact source-native bounds
All five integer graph Laplacian characteristic polynomials checked symbolically. Their dipole eigenvalues in order are 4,2,4,3-sqrt(5),5-sqrt(5); the exact coordinate eigenvectors and isotropic Gram verified. On the nonconstant, nondipole vertex complement every eigenvalue is >=2. On the 15 dipole coordinates the all-five bridge yields K-2I=(diag(mu+3)-11^T) tensor I_3. The rank-one positivity criterion holds because 1-sum_s 1/(mu_s+3)=11852/64015-90 sqrt(5)/1829>0. The constant coordinates are source-inactive: each solid has centered first moments and isotropic second moments, so traceless quadrupoles also have mean zero. Consequently every active w_i>=sqrt(2) at ANY real clock holonomy. History O_c^2>=16 from original Hbits spectrum on the two quartets.

The polar whitening Eglobal has orthonormal columns. The original Iico spans dipole plus quadrupole eigenspaces (eigenvalues 5-sqrt(5),6); exact rank/eigenvector assertions executed for these two sets. Thus sum_a G_a=C P_v C^T where P_v is the polynomial spectral projector onto 3+5. Summing P3+P5=Ph and both a,b gives the basis-independent exact weight

Wtot=Tr[Ph ((C P_v C^T) o (C P_v C^T))]=16+24 sqrt(5)/5 < 28.

The program reconstructs the integer incidence and graph matrices from hash-verified source, then performs exact symbolic checks; source hull construction itself uses floating coordinates. The inferred integer matrices and exact reconstructed dipole coordinates agree with the specified source. No measured or target constants used.

## Theorem: global existence, uniqueness and optimization attraction
Take u_i=log(x_i/w_i), t_c=log(v_c/O_c). Since D>=16, M>=7/16. The energy is nonnegative and coercive in every log width due to oscillator terms; hence attains a minimum in R^(#widths). The derivative of an interaction term with respect to each incident u_i is f[-M+v_c x_i/D^2]<0, since v_c x_i/D^2<=1/D<=1/16. Count repeated indices twice. If u_i<0 the oscillator derivative is also negative. Therefore no stationary point lies outside the closed convex region u_i>=0. Each coupled t_c<=0 at a stationary point by the positive history interaction derivative. This establishes direction of squeezing without a fit.

For any log-coordinate direction h, put S'=h_i+h_j, a=O_c^2, b=v_c x_i, d=v_c x_j, so D=a+b+d, D'=b(h_i+h_c)+d(h_j+h_c), D''=b(h_i+h_c)^2+d(h_j+h_c)^2. The exact directional second derivative of fM is

(fM)''=f[M S'^2-2 S'D'/D^2+D''/D^2-2(D')^2/D^3].

Complete the square in S', and use (D')^2 <= (b+d)D'' <= D D''. This gives

(fM)'' >= -f(1+1/(a M)) D''/D^2.

Because a>=16 and M>=7/16, 1+1/(a M)<=8/7. Each b/D^2 and d/D^2 is at most 1/(4a) by (a+b)^2>=4ab. Hence

(fM)'' >= -(f/28)(h_i^2+h_j^2+2 h_c^2).

On u>=0, x_i x_j>=2 and f<=W_sab/(2N). For each vertex coordinate (a,k), summing f over both ordered appearances and all clocks gives <= sum_(s,b) W_sab <= Wtot (symmetry W_sab=W_sba); for each history coordinate (s,k+l) summing 2f gives <=sum_(a,b) W_sab <=Wtot, since there are N ordered clock solutions. Thus total interaction Hessian bounded below by -Wtot/28 times squared Euclidean direction norm, including i=j.

The vertex log oscillator curvature is r_i(x_i+w_i^2/x_i)/2 >= r_i w_i >=sqrt(2). The history log oscillator curvature is 2(v_c+O_c^2/v_c)>=4 O_c>=16. Therefore throughout the convex region u>=0,

Hess E >= [sqrt(2)-Wtot/28] I > (2/5) I.

This bound is global, uniform in holonomy, and analytic; it does not depend on a numerical Hessian or the optimizer. Strict convexity on the region, plus exclusion of stationary points outside it, gives exactly one stationary point and global minimum of the reduced trial. Completing the displacement squares proves uniqueness of the normalized trial state modulo global phase and redundant polynomial coefficient descriptions. It does NOT prove uniqueness of the full interacting ground state. The ordinary gradient descent flow d(log widths)/dt=-grad E preserves u>=0, because on its boundary the vector points inward or is zero. Strong convexity implies squared distance to the minimum decays at least exp(-4t/5) by differentiating the squared distance. This time is variational optimization time, NOT a derivation of physical time evolution or irreversibility. For any state inside the region, E-Emin<=||grad E||^2/(2m), ||q-qmin||<=||grad E||/m with m=2/5. Finite-precision gradient evaluation in the test gives estimates rather than interval-certified numerical enclosures; the inequalities themselves are exact.

## Reproduction and results
Run `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`, then `OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py`. Python 3, numpy, scipy, sympy. Full stdout results.txt. Nine optimizations from three distinct initial width preparations at three holonomies, plus 96 finite-difference Hessian-direction tests. All final assertions pass. One intermediate L-BFGS-B line search failed with tighter machine-level tolerance after switching from rounded eigenvalues to actual group means; final solver uses longer line search and explicitly checks gradient norm for all starts, without weakening the theorem. Numerical spectral ranks and floating gradients are not interval-enclosed. At native holonomy the minimum relative energy 49.482235933230 independently reproduces manager value, number expectations [0.17745002,0.03698101], P5 fraction 0.172461100501. Numerical periodicity and trivial-holonomy control agree within tolerance; no claim of exact holonomy independence. Absolute free oscillator vacuum energy and spectator zero modes are separate. No physical occupation/transfer identification or unit charge derived. No independently validated gate closure. Manager replay requested.

## Next constructive repair
Use this global stability bound to replace unconstrained multistart variational widths in the local-Gauss projected trial construction. The present proof covers independent diagonal widths only, not matrix-valued squeezing nor dynamical gauge flux. A constructive next step is to include the exact local Gauss projector in the normalized wavefunction, derive its kinetic metric/current terms before minimizing, and test whether the positive diagonal-width Hessian persists under the off-diagonal width and compact-gauge directions. Use the gradient residual inequality to separate solver error from changes in the projected trial. Coordinate with proof_integration and native_computation; do not conflate number expectation with hidden transfer. No notification candidate pending manager review.

## Exact replay archive
Save as CHECKPOINT.md and run:

```sh
sed -n '/^BEGIN_ARCHIVE_BASE64$/,/^END_ARCHIVE_BASE64$/p' CHECKPOINT.md | sed '1d;$d' | base64 -d > checkpoint.zip
echo 'e3eb22cc20950b5555399c9ad61d18dc16157099daa0f37235bef0dca3881ac4  checkpoint.zip' | sha256sum -c -
unzip checkpoint.zip
sha256sum -c SHA256SUMS
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py > replay.txt
```
Floating last digits may vary; all assertions must pass.

BEGIN_ARCHIVE_BASE64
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
END_ARCHIVE_BASE64
