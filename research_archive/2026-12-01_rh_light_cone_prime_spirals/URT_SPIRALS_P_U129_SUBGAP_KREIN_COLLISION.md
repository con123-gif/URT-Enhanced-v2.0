# P-U129 — localized subgap angular-mode collision, not a universal threshold
2026-12-07. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the numerical model result only. No RH proof, no native Cathedral claim, no physical gate change. U128 parent evidence b89f3eaab2f28624c707bca22b4696b42774f2ec, full note read at commit and live branch (same blob). U127 radial spectrum, U126 stiffness, U125 flux and U122 dealiasing were recovered via U128 and conversation summaries, not individually replayed. Read live AGENTS, first 100 lines of research state/log/protocol/continuity/BOARD; latest CI summary PASS at 5670637/run 47886457440, unrelated to this test. Historical retrieval incomplete; no priority claim. Separate user-directed physics lane; no edits to Cathedral gates, registry, protected files, schedules or other agents' files.

Hypothesis: the extra l=4 instability from U128 arises from a localized collision of positive- and negative-energy oscillations, not from interaction with a propagating continuum or a finite-domain resonance. A discriminating prediction is that two real subgap frequencies of opposite quadratic energy merge, then become a complex conjugate pair, with growth proportional to sqrt(distance below the speed threshold) at a generic simple collision. Dynamics have no arithmetic, golden or zeta inputs.

Same dimensionless matter-mediator equations and stationary m=1 vortex as U128. Use its exact discrete M and G=SM symmetric. For a right eigenvector y, M y=z y, (z-conj(z)) y†G y=0 because M†G=GM. Thus a complex frequency must have zero quadratic energy even though the full perturbation dynamics conserve energy. Outside the vortex core, positive matter and mediator thresholds are 1 and sqrt(C)=2c/k² in scaled frequency units. A collision at z≈.169 with c≈.00602 and k=.1 is far below both thresholds; at these frequencies the uncoupled far-field channels are evanescent, not propagating. This is a model prediction for the localized core, not a radiation-to-infinity claim. Define discriminant D=(z1-z2)^2 for the isolated pair; D is real on both sides. If D crosses linearly at c*, growth²=-D/4 on the complex side. This square-root law is generic and is not an independently fixed physical constant. Angular rotation frequency is Re(z)/4 in tau units; physical growth is (k²/2) Im(z) in inverse matter time.

Executed Python NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1: 18 full dense baseline spectra (two domains, nine speeds), six matched-grid onset root solves plus 36 explicit near-onset pairs and 12 repeated guard pairs, 25 full dense material/speed controls. Reused U128 finite-volume radial Laplacian and nonlinear stationary solution, recomputed all equilibria. Targeted sparse eigenvector residual guard 1e-7 (absolute norm with Euclidean unit eigenvectors); G symmetry guard 1e-10; all assertions passed. No nonlinear time integration this run.

## Results
Matched spatial step dx | c* at R=18 | c* at R=24
.12 | .005889894848652683 | .005889894848662555
.06 | .005994835892589239 | .005994835892603912
.03 | .0060206943730483145 | .006020694373060209

Grid Richardson estimate assuming second-order convergence: c*≈.00602931 (not a certified continuum bound). Matched-domain agreement ~1.5e-14 absolute; differences from U128 unequal-grid onset arise from discretization. At finest grid R=18, for offsets below c*, 1e-4, 2.5e-5, 6.25e-6: growth .02780041, .01407189, .00705736; growth²/offset 7.72863, 7.92072, 7.96901. Decreasing offset by factor four reduces growth by ~two, not four (linear power control) or sqrt(2) (quarter-power control). For offset +.00000625, two real frequencies .16156622 and .17570947 carry energies -.00138235 and +.00150177 with Euclidean unit eigenvectors; for negative offset same magnitude, .16804179±.00705736i, energy magnitudes <3e-14. At offset +.0001, real pair .14441344, .20184021, energies -.00489136,+.00680667; at -.0001, .16359043±.02780041i. Outer Euclidean squared mode norm fraction x>8 <1.11e-7 over the sampled near-onset pairs, not a physical energy fraction. All above reproduced at R=24 with matched dx. The evidence identifies the finite-model opposite-energy collision, consistent with a localized Hamiltonian instability, rather than a finite box radiation resonance. No formal continuum spectral convergence theorem.

Material control: at R=18,n=150, normalized speed s=2c/k² in [.8,1,1.2,1.4,2], g=0,k=.1 yields maximum l4 growth [.08064311,.06972126,0,0,0]; g=.25,k=.1; g=.5,k=.1; g=0,k=.15; g=0,k=.2 all give no growing l4 eigenvalue above 1e-7 at any of these sampled speeds. Therefore even this normalized threshold is not universal across material choices. Does not exclude growth elsewhere in parameter space. U128's faster l2 remains dominant in previously tested cases. No new phase preparations: U128 already showed golden, generic log, power and randomized seeds excite the same autonomous eigenvalue; repeating that test here cannot discriminate a collision. No autonomous prime frequencies, discrete golden hierarchy, or RH critical line identified. No independent CI or laboratory validation. Selected g,k, domain and angular channel, stationary vortex, instantaneous matter Schrödinger propagation (only mediator finite-speed), eigenvector-based localization and linearization restrict physical inference. No direct pair of nonlinear interacting spirals; no notification threshold met.

## Reproducibility
Extract Python fenced source from URT_SPIRALS_P_U128_RETARDED_ANGULAR_INSTABILITY.md at pinned commit above to u128.py. Run the following script in the same directory with OPENBLAS_NUM_THREADS=1 python u129.py. It uses the exact same state(), mat() and energy() operations as the locally executed standalone source; U128 energy() returns G. Dense baseline, matched-domain refinements and material controls are reproduced. Root-solver calls are additional to explicit pairs.
~~~python
import numpy as np
from scipy.linalg import eig,eigvals
from scipy.sparse.linalg import eigs
from scipy.optimize import brentq
from u128 import state,mat,energy

def matrices(R,n,c,q,v,g=0,k=.1):
    M=mat(1,g,k,R,n,4,c,q,v)
    return M,energy(M,n,g,c,k)

def pair(R,n,c,q,v):
    M,G=matrices(R,n,c,q,v)
    z,V=eigs(M,k=4,sigma=.16+1e-4j,tol=1e-11,v0=np.ones(4*n))
    idx=np.argsort(abs(z-.16))[:2];z=z[idx];V=V[:,idx]
    E=np.real(np.sum(V.conj()*(G@V),axis=0))
    res=np.max(np.linalg.norm(M@V-V*z,axis=0));assert res<1e-7,res
    x=(np.arange(n)+.5)*R/n
    outer=np.sum(abs(V.reshape(4,n,2)[:,x>8,:])**2,axis=(0,1))
    return z,E,outer

for R,n in [(18,150),(24,200)]:
    q,v,_=state(1,0,.1,R,n)
    for c in [.004,.005,.0055,.006,.0065,.007,.008,.012,.02]:
        M,G=matrices(R,n,c,q,v);z,V=eig(M.toarray())
        E=np.real(np.sum(V.conj()*(G@V),axis=0));i=np.argmax(z.imag)
        neg=np.where((abs(z.imag)<1e-7)&(E< -1e-7))[0]
        print('dense',R,n,c,z[i],[(z[j].real,E[j]) for j in neg])
for R,n in [(18,150),(24,200),(18,300),(24,400),(18,600),(24,800)]:
    q,v,_=state(1,0,.1,R,n)
    def disc(c):
        z,E,o=pair(R,n,c,q,v);return ((z[0]-z[1])**2).real
    cs=brentq(disc,.0055,.0064,xtol=1e-12)
    print('onset',R,n,cs)
    for h in [-.0001,-.000025,-.00000625,.00000625,.000025,.0001]:
        z,E,o=pair(R,n,cs+h,q,v)
        print('pair',h,z,E,o,'growth2/offset',max(z.imag)**2/abs(h))
    z,E,o=pair(R,n,cs+.0001,q,v)
    assert np.prod(E)<0 and max(abs(z.imag))<1e-7
    z,E,o=pair(R,n,cs-.0001,q,v)
    assert max(z.imag)>0 and max(abs(E))<1e-7 and max(o)<.01
for g,k in [(0,.1),(.25,.1),(.5,.1),(0,.15),(0,.2)]:
    R,n=18,150;q,v,_=state(1,g,k,R,n)
    for s in [.8,1,1.2,1.4,2.0]:
        c=s*k*k/2;M,G=matrices(R,n,c,q,v,g,k)
        z=eigvals(M.toarray());i=np.argmax(z.imag)
        print('control',g,k,s,z[i].imag,z[i].real if z[i].imag>1e-7 else None)
~~~
RESUME HERE: stop repeating l4 eigenvalue scans; test physical nonlinear competition via a conservation-checked two-dimensional evolution or derive an independently testable interaction law for well-separated vortices. Generic opposite-energy collision is not unique arithmetic evidence. Manager audit before promotion.
