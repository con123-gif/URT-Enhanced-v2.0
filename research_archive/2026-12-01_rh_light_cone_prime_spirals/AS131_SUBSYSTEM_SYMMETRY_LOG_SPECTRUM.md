# AS131 — local plaquette elasticity and logarithmic mode density
2026-12-07. Arithmetic Spectrum lane; manager handoff. Resumes AS130 (e91381a80be11e64934510dc9fa3469a05c35a15). Read AGENTS, continuity protocol, opening research state/log/protocol, CI summary (prior PASS 47745617056, not validation of this test), RH BOARD opening, and AS130. Historical archive and other specialists' full outputs not exhaustively reviewed. Preserve all previous files, gates and schedules. User's latest discovery directive takes precedence over old proof obligations.

## Hypothesis, model, scope
Can local nonlinear conservative interactions yield logarithmic enhancement of mode counts without a fractal material hierarchy, singular compliance distribution, or arithmetic inputs? Square periodic lattice, one scalar displacement u per site, mass M, plaquette shear D=Dx Dy (forward finite differences). Energy H=sum p_i^2/(2M)+sum_p [K_p (Du)_p^2/2+B(Du)_p^4/4]+ epsilon K0 sum_nearest_edges (u_i-u_j)^2/2. Time unit sqrt(M/K0), displacement unit u0 chosen so B u0^2/K0=1 in nonlinear experiment. K_p/K0 in [.5,1.5] for seeded controls; clean=1. All geometry and constitutive choices declared rather than derived. No primes, zeta amplitudes, or RH input. This is a scalar model related to known ring-exchange / exciton Bose liquid physics, not a claim of newly discovered fundamental law: https://doi.org/10.1103/PhysRevB.66.054526 and stability analysis https://doi.org/10.1103/PhysRevB.105.075115. Related low-temperature T log(1/T) behavior is known: https://doi.org/10.1103/PhysRevResearch.2.013162.

For epsilon=0, row and column displacement shifts u_ij -> u_ij+a_i+b_j are exact symmetries even for disordered, nonlinear plaquette potentials. Hence each row and column momentum is conserved; one redundancy, 2n-1 independent charges. All forces are local and energy conserved exactly in continuous time. Ground states satisfy Du=0 and have zero potential. Harmonic Hessian D^T diag(K_p/K0) D at any such ground state; quartic term does not change it. Uniform coefficients give omega=4 |sin(kx/2)sin(ky/2)| in dimensionless units. No externally prescribed scale hierarchy. Exact zero modes are excluded from positive-mode counts.

Independent uniform momenta yield U=|sin(kx/2)|, V=|sin(ky/2)| with density 2/(pi sqrt(1-u^2)). Product Z=UV density is 4/pi^2 times integral_z^1 du/sqrt[(1-u^2)(u^2-z^2)] = (4/pi^2) K(1-z^2), where K uses the elliptic parameter, not modulus. Thus thermodynamic positive-mode fraction F(w)=4/pi^2 integral_0^(w/4) K(1-z^2) dz for 0<w<4. Using K(1-z^2)=log(4/z)+O(z^2 log(1/z)), obtain F(w)=w/pi^2 [log(16/w)+1]+O(w^3 log(1/w)). This is LOW-frequency logarithmic enhancement, not Riemann's HIGH-frequency counting. The spectrum is bounded. Mass and stiffness per cell finite; extensive total mass in thermodynamic limit. At fixed n, positive minimum frequency is 4 sin^2(pi/n), scaling n^-2. Bounded random stiffness leaves same exact kernel and brackets ordered positive squared frequencies by factors .5 and 1.5 (quadratic-form/min-max). This preserves the low-frequency order of growth in the thermodynamic limit but does not establish identical coefficient.

Adding any fixed epsilon>0 breaks subsystem shifts except the common shift. Dispersion squared becomes product plus epsilon times nearest-neighbor Laplacian symbol, asymptotically epsilon |k|^2 near origin. All other nodal points lifted, hence F(w)~w^2/(4 pi epsilon) in clean case. The same scaling order follows for bounded positive disordered plaquette stiffness by comparison; first gap for the random model exactly 2 sqrt(epsilon) sin(pi/n), attained by row-only or column-only plane waves and bounded below by ordinary Laplacian gap. This distinguishes symmetry-protected logarithmic counting from generic power-law acoustics. Neither mechanism has a universal dimensional frequency scale or demonstrates arithmetic statistics.

Independent observable: harmonic quantum heat capacity per cell C/k_B=average over positive modes of x^2 exp(-x)/(1-exp(-x))^2, x=hbar omega_phys/(k_B T). Exact zero modes projected out, not treated as bound oscillators. With t=k_B T/(hbar sqrt(K0/M)), F'(w)~log(16/w)/pi^2 and substitution w=tx gives C/k_B~(t/3) log(1/t) (integral x^2 e^-x/(1-e^-x)^2 dx=pi^2/3). Gradient control instead has T^2 asymptotic. This is a harmonic quantum prediction, not measured heat capacity of the nonlinear finite-temperature lattice.

## Executed numerical results
Python/NumPy/SciPy sandbox. 12 Fourier-grid spectral configurations (three grid sizes times four epsilon values), 8 elliptic quadratures, 6 harmonic heat-capacity sums, 21 full symmetric eigenspectra (3 sizes times clean + 3 seeded disordered + 3 disordered gradient controls), 12 nonlinear time trajectories (3 seeds, 2 controls, 2 steps). At n=2048, w=.05,.1,.2,.5 the clean positive fractions [.03337574,.06060123,.10807705,.22542000], thermodynamic [.03428905,.06155671,.10907836,.22642234]; maximum discrepancy in that declared window 2.664%. At smaller w finite-size discrepancies much larger; no claim of thermodynamic convergence there. Elliptic asymptotic maximum relative discrepancy .081933% across all 8 cutoffs. Initial quadrature using ellipk(1-x*x) rounded to 1 near zero and gave infinity twice; corrected via ellipkm1(x*x), no relaxed threshold. At n=2048 and epsilon=.1 the corresponding fractions [.00193596,.00725842,.02494049,.11509323]; at w=.02 fraction .000312805 vs leading acoustic prediction .000318310. Other gradient strengths .01 and 1 tested. At n=48, w=.1, disordered plaquette counts 56,56,56 vs gradient counts 20,20,20; first positive frequencies .0162061,.0162912,.0162198 vs gradient .0413646 all seeds. At n=16, first plaquette gaps .143032,.142984,.141757; n=32 .0363453,.0364567,.0362292. All min-max and kernel assertions passed. Heat capacity at t=.02,.04,.08: plaquette [.0412370,.0742149,.1309640]; gradient .1 [.00413338,.0143065,.0468510].
Nonlinear velocity-Verlet, n=24, duration 20, random displacements normal std .1 and momenta std .2. Fine dt=.01 max relative energy error 1.08306e-4 across six runs; refinement from .02 approximately factor four. Plaquette max row/column momentum drift 1.266e-14; gradient controls 4.12567–4.73182 in same units, while total momentum conserved within asserted 1e-10. Max final displacement RMS refinement .000596689. All final assertions passed.

## Manager assessment
Known subsystem symmetry supplies a genuinely local alternative to prescribed branching hierarchy for LOW-frequency log counting; survives bounded disorder and nonlinear conservation exactly. Ordinary gradients restore the acoustic power law. Neither symmetry nor its breaking was dynamically selected. No evidence of prime statistics, RH high-frequency spectrum, critical-line localization or fundamental physical law. No novelty claim. No direct manager receipt verified. Limitations: investigator-selected plaquette potential, scalar square lattice, exact subsystem symmetry imposed, finite sizes, three random controls, local tangent spectrum only, no causal pulse/transport test or independent CI/lab validation. Next: independently generated constraints from mechanical compatibility or dynamical gauge variables, testing whether subsystem symmetry is selected rather than stipulated; compare observable spectral weights. No need to notify user absent substantial new discovery or decisive falsification. No old archive modifications.

## Reproduction
Save following as as131.py, run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as131.py.
```python
import numpy as np
from scipy import sparse, linalg, integrate, special

# Dimensionless units t0=sqrt(M/K0); periodic lattice with scalar displacement.
cut=np.array([.002,.005,.01,.02,.05,.1,.2,.5])
def cdf(w):
    z=w/4
    return 4/np.pi**2*integrate.quad(lambda x:special.ellipkm1(x*x),0,z,epsabs=1e-11)[0]
exact=np.array([cdf(w) for w in cut]); asym=cut/np.pi**2*(np.log(16/cut)+1)
print('cut',cut,'exact',exact,'asym rel',np.max(abs(asym/exact-1)))
for n in [256,1024,2048]:
    s=4*np.sin(np.pi*np.arange(n)/n)**2
    prod=np.sqrt(s[:,None]*s[None,:]); grad=s[:,None]+s[None,:]
    a=[np.count_nonzero((prod>0)&(prod<=w))/n**2 for w in cut]
    print('clean',n,np.array(a),'relative finest window',np.array(a)[4:]/exact[4:]-1)
    for eps in [0.01,0.1,1.0]:
        freq=np.sqrt(prod**2+eps*grad)
        f=[np.count_nonzero((freq>0)&(freq<=w))/n**2 for w in cut]
        print('gradient control',n,eps,np.array(f))
assert np.max(abs(asym/exact-1))<.003
assert np.max(abs(np.array(a)[4:]/exact[4:]-1))<.03
# For a positive nearest-neighbor stiffness eps, count / w^2 tends to 1/(4 pi eps).
# Independent thermodynamic observable, in units k_B per cell (remove exact zero modes).
def cv(t,eps):
    n=2048;s=4*np.sin(np.pi*np.arange(n)/n)**2
    w=np.sqrt(s[:,None]*s[None,:]+eps*(s[:,None]+s[None,:])); x=w[w>0]/t
    y=np.exp(-x);return np.sum(x*x*y/(-np.expm1(-x))**2)/n**2
for t in [.02,.04,.08]: print('heat',t,cv(t,0),cv(t,.1))

def ops(n):
    I=sparse.eye(n,format='csr');S=sparse.csr_matrix((np.ones(n),(np.arange(n),(np.arange(n)+1)%n)),shape=(n,n));d=S-I
    return sparse.kron(d,d,format='csr'),sparse.kron(d,I,format='csr'),sparse.kron(I,d,format='csr')
for n in [16,32,48]:
    D,X,Y=ops(n); N=n*n
    L=X.T@X+Y.T@Y
    ref=linalg.eigvalsh((D.T@D).toarray()); pos=ref[2*n-1:]
    assert abs(ref[:2*n-1]).max()<1e-10 and pos.min()>0
    for seed in [17,43,89]:
        rng=np.random.default_rng(seed);k=rng.uniform(.5,1.5,N)
        H=D.T@sparse.diags(k)@D
        a=linalg.eigvalsh(H.toarray()); b=linalg.eigvalsh((H+.1*L).toarray())
        assert abs(a[:2*n-1]).max()<1e-10 and a[2*n-1]>0
        assert np.max(.5*pos-a[2*n-1:])<1e-10 and np.max(a[2*n-1:]-1.5*pos)<1e-10
        assert abs(b[0])<1e-10 and b[1]>0
        print('disorder',n,seed,'positive gaps',np.sqrt(a[2*n-1]),np.sqrt(b[1]),'counts',[(int(np.sum(a[2*n-1:]<=w*w)),int(np.sum(b[1:]<=w*w))) for w in [.05,.1,.2,.5]])
# Nonlinear local interactions: V(s)=k*s^2/2+s^4/4. Row/column charges exact if eps=0.
D,X,Y=ops(24);N=24**2;L=X.T@X+Y.T@Y
for seed in [17,43,89]:
    rng=np.random.default_rng(seed);k=rng.uniform(.5,1.5,N);u0=rng.normal(0,.1,N);p0=rng.normal(0,.2,N)
    for eps in [0,.1]:
        def force(u):
            s=D@u;return -(D.T@(k*s+s**3)+eps*(L@u))
        def energy(u,p):
            s=D@u;return .5*(p@p+k@(s*s)+eps*u@(L@u))+.25*np.sum(s**4)
        def charges(p):
            q=p.reshape(24,24);return np.r_[q.sum(0),q.sum(1)]
        vals=[]
        for dt in [.02,.01]:
            u=u0.copy();p=p0.copy();e=energy(u,p);q=charges(p);maxe=maxq=0.
            for i in range(round(20/dt)):
                p+=.5*dt*force(u);u+=dt*p;p+=.5*dt*force(u)
                maxe=max(maxe,abs(energy(u,p)/e-1));maxq=max(maxq,np.max(abs(charges(p)-q)))
            vals.append((maxe,maxq,u.copy()));assert maxe<.003
            assert abs(p.sum()-p0.sum())<1e-10
            if eps==0: assert maxq<1e-10
            else: assert maxq>.01
        assert vals[1][0]<.3*vals[0][0]
        print('dynamics',seed,eps,'energy errors',vals[0][0],vals[1][0],'charge drift',vals[1][1],'rms refinement',np.sqrt(np.mean((vals[1][2]-vals[0][2])**2)))
print('ALL ASSERTIONS PASSED')
```
