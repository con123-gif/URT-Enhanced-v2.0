# AS147 — size-dependent aperture hopping: rare occupation survives, velocity collapses
2026-12-07 | Arithmetic Spectrum | exact effective-model theorem + executed numerical certificate | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | manager handoff

Hypothesis: a fixed microscopic aperture between variable-size 2D quantum cavities can give a size-dependent hopping amplitude that avoids AS146's fixed-hopping obstruction while supporting transport. AS146 (b4b72edab2a52654fc67ef0352d10ca5d6218674) proved a change from isolated occupation exp(-1/E) to exp(-Theta(1/E^2)) under positive fixed graph-Laplacian hopping. Its disconnected antecedent AS142 and localization antecedent AS143 are documented in that commit; their primary files were not independently reread in this cycle. Read root AGENTS, opening portions of state/log/protocol/continuity, shared BOARD, AS146 commit and CI summary (2026-12-07 20:23:57Z, run 47906281352; not a validation of AS147). Full historical duplicate audit incomplete. Latest user physics directive supersedes old board mission.

## Physical motivation and exact effective-model result
A normalized square hard-wall cavity ground mode is (2/L)sin(pi x/L)sin(pi y/L), with energy 2 pi^2 hbar^2/(2m L^2). The normal derivative at its side midpoint has magnitude 2 pi/L^2, proportional to the cavity energy. If a fixed weak aperture couples two such boundary amplitudes multiplicatively, its tunneling matrix element is proportional to the product of the two cavity energies. This is a motivated leading-order aperture ansatz, NOT a derived full continuum aperture reduction: diagonal shifts, excited modes, aperture shape, and a realizable packing of random squares require further work. No arithmetic data enter.

In energy units E0 and lattice spacing a, take D=diag(v_i), 0<v_i<=1 (a minimum cavity size), adjacency A of the periodic square lattice, and H=D-g D A D, with 0<g<1/8 dimensionless. Physical Hamiltonian E0 H, unitary Schrödinger dynamics conserve norm, number and energy. The off-diagonal matrix element is -g v_i v_j. This is not the AS146 graph-Laplacian coupling; there is no imposed diagonal hopping penalty. Exponential volume survival gives CDF F(v)=exp(1-1/v) for 0<v<=1. Independent power null F(v)=v^3, clean control v=.35. The cutoff, distributions and couplings are selected, not fitted or universal.

Since ||A||<=4, the exact form inequalities D-4gD^2 <= H <= D+4gD^2 hold. Both bounding functions are monotone for v in [0,1] at g<1/8. By min-max and thermodynamic expectation,
 F(r_+(E)) <= n(E) <= F(r_-(E)),
where r_+ +4g r_+^2=E and r_- -4g r_-^2=E (small root; sufficiently small E). Since 1/r_+=1/E+4g+O(E), 1/r_-=1/E-4g+O(E), for exponential disorder:
 log n(E)=-1/E+O(1), lim E[-log n(E)]=1.
This restores even the leading coefficient of the isolated tail (not just its exponent). For the power control n(E)/E^3 -> 1. These are integrated occupation results; derivative/compressibility asymptotics do not follow merely by differentiating inequalities.

Transport obstruction: H=(I-g D A)D; ||g D A||<=4g<1. For any normalized wavepacket in the spectral subspace 0<=H<=E, ||D psi|| <= E/(1-4g). The dimensionless x-current from the uniform Peierls twist is J_x=i g D S_x D, with S_x the oriented forward-minus-backward x-neighbor shift (||S_x||<=2). Thus for every such state |<J_x>| <= 2g E^2/(1-4g)^2, equivalently ||P_E J_x P_E|| obeys that bound. Physical velocity units a E0/hbar. This is an instantaneous net particle current bound valid also in time for an energy-band-limited packet; on an infinite lattice the same commutator is the position velocity. No assertion about DC conductivity, diffusion, localization, finite-density many-body sound, or derivative of the integrated DOS follows. It excludes a nonvanishing low-energy particle velocity in this effective model, even though the isolated spectral tail survives. The bound holds regardless of disorder and is a falsifiable scaling prediction for an engineered array with the given matrix elements. Clean uniform v has exact maximum group velocity 2g v^2 in these units (thermodynamic Brillouin zone); clean dispersion provides an independent check. No zeta spectrum, RH implication, claim of literature novelty or fundamental law.

## Executed certificate
Python NumPy/SciPy container, OPENBLAS_NUM_THREADS=1 python as147.py. 36 complete eigendecompositions, L=16,24, seeds 17,43,89, g=.025,.1, exponential/power/clean; 30,132 scalar inequality checks including 180 projected-current bounds and six asymptotic bracket evaluations (six additional log-bracket assertions not counted); clean spectrum max error 8.881784197001252e-16. All assertions passed on first run. At L=24 median over seeds:
```
kind g      E=.2 connected/isolated   ||PJP||      E=.3 connected/isolated   ||PJP||
exp .025    14/14                    2.27385e-6   59/59                    .00217550
exp .1      14/14                    .000152523   61/59                    .00891984
power .025  8/8                      1.40845e-7   19/19                    .000117031
power .1    8/8                      9.69306e-6   19/19                    .00213108
clean .025  0/0                      0            0/0                      0
clean .1    0/0                      0            0/0                      0
```
At E=.4 the clean projected norms are .006125 and .0245, respectively, agreeing with the exact maximum. At g=.1,E=.2 the rigorous bound is .0222222; median measured value .000152523 is much smaller. Analytic brackets for E[-log n] at E=1e-6: [.9999988999999899,.99999909999999] (g=.025), [.9999985999998401,.99999939999984] (g=.1). These are evaluations of rigorous analytical bounds, not sampled rare-event tail measurements. Finite counts cannot resolve the tail at those energies. No independent CI or laboratory validation.

Manager handoff: physically motivated energy-dependent hopping removes AS146's fixed-hopping occupation obstruction within an effective Hamiltonian, but low-energy net single-particle current vanishes at least quadratically. Do not equate particle current to collective sound. RESUME HERE: test whether finite-density interacting collective modes with aperture-derived couplings can retain the integrated rare tail and support finite sound stiffness; first independently derive diagonal shifts and validity of one-mode continuum reduction, then test against clean/power controls. Direct manager receipt unconfirmed; this shared note is the handoff. No prior files, schedules or physical gates changed. No substantial fundamental discovery or decisive falsification of the broader RH-as-physics hypothesis.

## Reproduction
Save as as147.py; run OPENBLAS_NUM_THREADS=1 python as147.py. Full per-seed data emitted.
```python
import numpy as np
from scipy.linalg import eigh, eigvalsh
import json

def experiment():
    rows=[]; maxerr=0.; checks=0
    for L in (16,24):
        N=L*L; j=np.arange(N); x=j%L; y=j//L
        A=np.zeros((N,N)); S=A.copy()
        r=y*L+(x+1)%L; d=((y+1)%L)*L+x
        A[j,r]=A[r,j]=A[j,d]=A[d,j]=1
        S[j,r]=1; S[r,j]=-1
        for seed in (17,43,89):
            u=np.random.default_rng(seed).uniform(size=N)
            for kind,v in [('exp',1/(1-np.log(u))),('power',u**(1/3)),('clean',np.full(N,.35))]:
                for g in (.025,.1):
                    H=np.diag(v)-g*v[:,None]*A*v[None,:]
                    J=1j*g*v[:,None]*S*v[None,:]
                    w,Q=eigh(H,check_finite=False)
                    lo=np.sort(v-4*g*v*v); hi=np.sort(v+4*g*v*v)
                    assert np.all(w>=lo-1e-11) and np.all(w<=hi+1e-11)
                    checks+=2*N
                    if kind=='clean':
                        q=2*np.pi*np.arange(L)/L
                        exact=np.sort((.35-2*g*.35**2*(np.cos(q[:,None])+np.cos(q[None,:]))).ravel())
                        err=float(np.max(abs(w-exact))); maxerr=max(maxerr,err); assert err<1e-11
                    es=(.15,.2,.3,.4,.5); out=[]
                    for E in es:
                        m=np.searchsorted(w,E,side='right'); U=Q[:,:m]
                        # Spectral norm of velocity projected to low-energy subspace.
                        vel=float(np.max(abs(eigvalsh(U.T@J@U)))) if m else 0.
                        b=2*g*(E/(1-4*g))**2
                        assert vel<=b+1e-11
                        checks+=1
                        out.append([int(m),int(np.count_nonzero(v<=E)),vel,b])
                    rows.append(dict(L=L,seed=seed,kind=kind,g=g,data=out))
    asym=[]
    for g in (.025,.1):
        for E in (1e-2,1e-4,1e-6):
            # Roots computed stably: r+ +4g*r+^2=E; r- -4g*r-^2=E.
            rp=2*E/(1+np.sqrt(1+16*g*E)); rm=2*E/(1+np.sqrt(1-16*g*E))
            loglo=1-1/rp; loghi=1-1/rm
            asym.append([g,E,-E*loghi,-E*loglo])
            assert loglo<=loghi
    return dict(rows=rows,checks=checks,maxclean=maxerr,asym=asym)
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
```
