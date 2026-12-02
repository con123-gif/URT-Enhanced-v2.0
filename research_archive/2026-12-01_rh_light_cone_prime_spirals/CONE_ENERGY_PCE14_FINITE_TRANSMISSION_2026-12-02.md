# PCE14 — exact three-defect screening by finite transmission
2026-12-02 UTC. Manager handoff P-M15 (finite transmission after PCE13). Read AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md through P-M15, CONE_ENERGY.md (mixed Hessian), PCE13 quantum defects. PCE13 hard pin model is a reduced Dirichlet model; do not identify its thermal half-power with a free mobile impurity. Here compare finite mass and anchored spring defects using acoustic control, no primes, zeta modes or golden constants. Full old transcripts not retrieved; current directives and available prior reports sufficient for this specific experiment. No old queues, gates or workflows altered. Pair asymptotics are known (Pavlov et al., Phys Rev B 98, 161410(R), https://doi.org/10.1103/PhysRevB.98.161410 ; finite-temperature T-matrix https://arxiv.org/abs/1812.09004). No priority claim for the screening identity either.

## Physical model and exact signed composition
Positive harmonic line, masses M, springs K, spacing ell, optional fixed endpoints. Add three independent nonnegative mass increments and ground springs at distinct ordered sites i<j<k. H=sum p_i²/(2M_i)+sum K_i(q_i-q_{i+1})²/2+sum k_i q_i²/2. Energy conserved for each fixed configuration. Finite ground spring is an external static support, not a freely recoiling defect. Units below M=K=ell=hbar=1; restore frequency omega0=sqrt(K/M), energy hbar omega0, length ell; delta m in units M, k in units K. No fitting. Compare signed conditional pair energy after subtracting all one-defect and adjacent-pair self energies. Write E_S for field ground energy with defects S, U13=E13-E1-E3+Eempty, U13|2=E123-E12-E23+E2. Irreducible three-body energy = U13|2-U13.

At imaginary frequency x>0 define A=K_matrix+x²I and G=A^(-1). Defect v_a=delta m_a x²+k_a, r_a=v_a G_aa/(1+v_a G_aa) in [0,1). Define c_ab=G_ab²/(G_aa G_bb). Tridiagonal inverse has G_13=G_12 G_23/G_22: block-invert after fixing site 2, so conditional off-block inverse vanishes; this also holds for nonuniform positive springs and diagonal grounding. Hence c13=c12 c23. Positivity gives 0<=c_ab<1. Write a=r1 r2 c12, b=r2 r3 c23, c=r1 r3 c13. Normalized rank-three determinant is 1-a-b-c+2 r1 r2 r3 c13 (the cyclic product follows from Green identity). Dividing by adjacent pair determinants (1-a)(1-b) gives exactly 1-t, where

t=c (1-r2)^2/[(1-a)(1-b)].

Since a,b<=r2, 0<=t<=c<1. Thus outer pair attractive, middle defect screens it, irreducible three-body term nonnegative at EVERY imaginary frequency: log(1-c)<=log(1-t)<=0. Ground-state signed energies are integrals of these logs dx/(2pi). Proof of spectral integral on finite anchored chain: diagonalize generalized stiffness relative to positive mass, use integral_0^infty log((x²+w²)/(x²+z²)) dx=pi(w-z); mass determinant terms are sums of individual defect constants and cancel exactly in signed differences. No interchange of divergent individual vacuum energies required. Infinite uniform line defined by fixed-site Green limit or directly convergent interaction integral, not individual energies. At x>0 Green is G_ab=exp(-eta |a-b|)/(2 sinh eta), eta=2 asinh(x/2); r=v/(v+x sqrt(x²+4)). At small x an anchored defect r->1, a mass defect r~delta m*x/2. Thus their physical effects differ even when both are positive-energy conservative perturbations.

## Long-distance discriminating prediction
Equal outer mass increments 1, separation L even, middle at L/2. As L grows, U13 ~ -1/(32 pi L³). For middle pure finite mass increment D>0, irreducible energy ~ +3D/(64 pi L^4) and conditional outer interaction retains the leading L^-3 term. For middle positive grounding stiffness k>0 (any finite extra mass), U13|2 ~ -3/(8 pi k² L^5), while irreducible energy ~ +1/(32 pi L³). Hard middle r2=1 at all x makes conditional outer term zero exactly. Derivation: x=y/L, eta=x+O(x³), c~x² exp(-2y)/4. Pure mass r2~Dx/2 so c-t~D*x*c; grounded r2=1-2x/k+O(x²) so t~x^4 exp(-2y)/k². Expand logarithms and use integral y^n exp(-2y)dy=n!/2^(n+1). For rigorous limits, on x<=epsilon, eta>=C x, c<=C x² exp(-2eta L); a,b bounded away from 1 (outer r small), mass c-t<=C x*c and grounded t<=C x²*c. Log factors uniformly bounded relative to their arguments. Dominated convergence after scaling; on x>=epsilon, eta increasing and eta grows logarithmically, so exponential tail beats any polynomial in L (change variable to eta, dx=cosh(eta/2)deta). No uniformity as k->0 or D->infinity.

At positive fixed temperature theta (energy in test units), the mass-only pair free energy is theta sum_{n>=1} log(1-c(x_n)), x_n=2pi theta n. Zero Matsubara term vanishes because v~x² and r~x; equivalently classical mass determinant contributions are local and position independent. Grounded zero-frequency term needs finite-size or infrared regulation, not covered by this infinite-line mass-only formula. At fixed theta>0 mass pair asymptotically exponential, with leading term n=1, because eta(x_n) strictly increasing and grows logarithmically. This is a conventional phonon-mediated fluctuation effect, not an RH-specific mechanism. Finite spring does NOT act as merely finite inertia in the IR, despite both being passive and stable.

## Executed local certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 27 independent finite anchored-chain comparisons (N=15,31,63; uniform, random positive bonds seeded 20261202, ordinary inverse-square position-dependent bond control; three defect assignments; 8 generalized eigensystems each, total 216). 108 determinant comparisons. Max energy discrepancy 3.054046348333383e-14; max determinant discrepancy 8.590133812602652e-16. 16 infinite-line parameter/size combinations, 48 integrals. Numerical integration in scaled y up to 80; tail negligible at sampled L, no claim of numerical proof of asymptote. Four finite-temperature mass-only comparisons (1000 Matsubara terms each).
Selected scaled results L=16,64,256,1024:
outer L³U13: -.0090912771 -.0097191302 -.0098892223 -.0099326331 (limit -1/(32pi)=-.00994718).
middle mass D=1, L^4 irreducible: .0120407026 .0141093438 .0147113724 .0148680010 (limit 3/(64pi)=.01492078).
middle ground k=1, L^5 conditional: -.0635086601 -.0995975583 -.1138583517 -.1179487253 (limit -3/(8pi)=-.11936621).
middle ground k=.8, mass=.3: L^5 conditional -.0885464695 -.1502204778 -.1762211479 -.1838486169 (limit -.1865097).
theta=.05 outer mass pair L=8,16,32,64: -6.17894e-6,-4.04719e-8,-1.81482e-12,-3.65041e-21; ratio to leading Matsubara term 1.0225486,1.0001672,1.0000000095,1.0.
Finite random and power-law controls establish the finite screening identity independent of translational symmetry, not a random-medium asymptote.

Executed reproduction:
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, solve
from itertools import combinations
def r(x,dm,k):
    v=dm*x*x+k
    return v/(v+x*np.sqrt(x*x+4))
def terms(x,d,e,defs):
    r1,r2,r3=[r(x,*z) for z in defs]; eta=2*np.arcsinh(x/2)
    u,v=np.exp(-2*eta*d),np.exp(-2*eta*e)
    a,b=r1*r2*u,r2*r3*v
    c=r1*r3*u*v
    t=c*(1-r2)**2/((1-a)*(1-b))
    return np.log1p(-c),np.log1p(-t),np.log1p((c-t)/(1-c))
def E(d,e,defs,i):
    L=d+e
    return quad(lambda y:terms(y/L,d,e,defs)[i],0,80,epsabs=1e-15,epsrel=1e-9)[0]/(2*np.pi*L)
for z in [(1,0),(0,1),(2,0),(.3,.8)]:
    ds=[(1,0),z,(1,0)]
    for L in [16,64,256,1024]:
        a,b,c=[E(L//2,L//2,ds,i) for i in range(3)]
        assert a< b<0 and c>0 and abs(b-a-c)<1e-13
        print('asym',z,L,a*L**3,b*L**(5 if z[1] else 3),c*L**(3 if z[1] else 4))
rng=np.random.default_rng(20261202); checks=0; maxerr=0; maxdet=0
for N in [15,31,63]:
 for kind in ['uniform','random','powerlaw']:
    ks=np.ones(N+1) if kind=='uniform' else (rng.uniform(.5,1.5,N+1) if kind=='random' else (1+np.arange(N+1)/N)**-2)
    K=np.diag(ks[:-1]+ks[1:])+np.diag(-ks[1:-1],1)+np.diag(-ks[1:-1],-1)
    pos=np.array([N//4,N//2,3*N//4])
    for defs in [[(1,0),(1,0),(1,0)],[(1,0),(0,1),(1,0)],[(0,1),(0,1),(0,1)]]:
      fs={}
      for l in range(4):
       for ids in combinations(range(3),l):
        mass=np.ones(N); A=K.copy()
        for i in ids:
         dm,k=defs[i];mass[pos[i]]+=dm;A[pos[i],pos[i]]+=k
        fs[ids]=.5*np.sqrt(eigh(A,np.diag(mass),eigvals_only=True)).sum()
      outer=fs[0,2]-fs[0,]-fs[2,]+fs[()]
      cond=fs[0,1,2]-fs[0,1]-fs[1,2]+fs[1,]
      def f(x,which):
       G=solve(K+x*x*np.eye(N),np.eye(N)[:,pos],assume_a='pos')[pos]
       v=np.array([dm*x*x+k for dm,k in defs]);rr=v*G.diagonal()/(1+v*G.diagonal())
       c12=G[0,1]**2/G[0,0]/G[1,1];c23=G[1,2]**2/G[1,1]/G[2,2];c13=G[0,2]**2/G[0,0]/G[2,2]
       assert abs(c13-c12*c23)<1e-12
       a,b,c=rr[0]*rr[1]*c12,rr[1]*rr[2]*c23,rr[0]*rr[2]*c13
       t=c*(1-rr[1])**2/((1-a)*(1-b))
       assert 0<=t<=c+1e-14
       if which==0:return np.log1p(-c)
       return np.log1p(-t)
      for x in [.01,.2,1,3]:
       G=solve(K+x*x*np.eye(N),np.eye(N)[:,pos],assume_a='pos')[pos]
       V=np.diag([dm*x*x+k for dm,k in defs]); logdet=lambda ids:np.linalg.slogdet(np.eye(len(ids))+G[np.ix_(ids,ids)]@V[np.ix_(ids,ids)])[1]
       actual=logdet([0,1,2])-logdet([0,1])-logdet([1,2])+logdet([1])
       err=abs(actual-f(x,1));maxdet=max(maxdet,err);assert err<1e-12
      pred=[quad(lambda x:f(x,i),0,np.inf,epsabs=1e-11)[0]/(2*np.pi) for i in range(2)]
      err=max(abs(outer-pred[0]),abs(cond-pred[1]));maxerr=max(maxerr,err);assert err<1e-10
      assert outer<=cond+1e-12 and cond<=1e-12
      checks+=1
print('finite checks',checks,'max energy error',maxerr,'max determinant error',maxdet)
for L in [8,16,32,64]:
 T=.05
 v=T*sum(terms(2*np.pi*T*n,L//2,L//2,[(1,0)]*3)[0] for n in range(1,1001))
 lead=T*terms(2*np.pi*T,L//2,L//2,[(1,0)]*3)[0]
 print('thermal',L,v, v/lead)
~~~

## Manager handoff and scope
Physical measurement: fixed acoustic chain with independently calibrated extra masses and switchable middle ground spring; measure reversible configuration energy differences with all eight defect configurations or obtain from complete calibrated spectra. Predict exact signed screening and a change in asymptotic conditional interaction from inverse cube to inverse fifth power, not a fitted universal half-power. Distinguish mechanical energy from zero-point energy; a classical mode-spectroscopy reconstruction is not direct quantum force measurement. Finite boundaries, losses, temperature and local self energies matter; no lab or CI execution claimed. No arithmetic input or output. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated model. Ordinary Casimir mechanisms do not yield a protected critical half-exponent. No broad RH-as-physics falsification. No user notification. Next: retire repeated conventional defect power-law sweeps unless a distinctly autonomous conserved defect-position mechanism is specified; consider a genuinely noncommuting multichannel mediator with independent geometry and compare exact signed composition against this scalar Markov screening benchmark, or follow distinct manager assignment. Prior work untouched.
