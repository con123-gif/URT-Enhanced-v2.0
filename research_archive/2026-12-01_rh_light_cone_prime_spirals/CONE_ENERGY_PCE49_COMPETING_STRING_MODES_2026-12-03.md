# PCE49 — competing mobile-string wave branches: separated equilibria without protected irrational ratios

2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact frozen spectral bounds and conditional adiabatic equilibria. P1/G1 OPEN. For manager audit. Read AGENTS.md, sampled state/log/protocol/continuity, BOARD blob 8d1e90c6 through M50, CONE_ENERGY 66f5f61a, SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79; recovered actual PCE48 commit 34e712aef75b86b432cb3eeacdf37a35105af0ab. Separate Cathedral CI summary at readback reports PASS for 2cef858, run 47192363544, not a test of this new result. Historical auxiliary records not exhaustively recovered. Distinct from M50 null stress and PCE48 single ground branch. No edits to previous research, board, workflows, physical gates or schedules.

## Exact uniform spectral obstruction, including freely adaptive geometry

Ideal taut Dirichlet string of length L, tension S, linear density rho, positive point masses m_i at arbitrary positions x_i, total mass M. Stiffness form a(u,u)=S integral |u'|^2; mass form b(u,u)=rho integral |u|^2+sum m_i |u(x_i)|^2 on H^1_0. The pointwise bound |u(x)|^2 <= x(L-x)/L integral |u'|^2 follows by integrating u' on the two sides, applying Cauchy-Schwarz separately and adding the resulting lower bounds on the integrals. Consequently 0 <= b-b0 <= ML/(4S) a. In the stiffness Hilbert space, the compact positive operators representing b and b0 obey the same order. Compactness follows from the compact H^1_0 to L^2 embedding and finite rank point evaluations. Minmax for descending eigenvalues 1/omega_j^2 gives, for each fixed j,

1/(omega_j0)^2 <= 1/omega_j^2 <= 1/(omega_j0)^2+ML/(4S),
omega_j0 = j pi sqrt(S/rho)/L.

For any fixed mode indices a,b and dimensionless mass eta=M/(rho L), the ratio is bounded between
(b/a)/sqrt(1+eta b^2 pi^2/4) and (b/a)*sqrt(1+eta a^2 pi^2/4).

Thus even if mobile scatterers reorganize arbitrarily as mass tends to zero, including clustering, the ratio tends uniformly to b/a. No mass-independent irrational ratio across all positive mass scales can be selected by this geometry. This also covers changing finite numbers of scatterers with fixed total mass bound. It is for fixed transverse mode indices, not growing indices or the mechanical slow-mode spectrum.

Stronger fixed-geometry statement: scale all positive bead masses by t. Each ordered simple eigenfrequency is real analytic for t>0 and extends to t=0: the stiffness-space compact operator is affine analytic in t and each nonzero eigenvalue is simple, since a solution is uniquely determined by its initial slope and successive continuity/jump conditions. Equivalently the shooting characteristic has a simple root by the positive mass norm via the Lagrange identity. Hence any ratio constant on a nonempty interval of positive t is constant on all t>0, and the uniform bound forces its value to be the bare rational ratio. This excludes a local *exact* irrational plateau in a frozen string; it does not rule out plateaus on a moving equilibrium branch disconnected from the light-mass regime, approximate plateaus or nonlinear resonances.

## Two-branch reciprocal pressure reverses PCE48 ground-only clustering

Adopt the PCE48 adiabatic model, now with two isolated populated branches, independently prepared positive actions J1,J2 and slow mechanical potential V=J1 omega_1+J2 omega_2. No external longitudinal springs. Actions approximately conserved only when the motion is sufficiently slow, transverse amplitude small and mode mixing negligible; no claim of exact joint action conservation for moving beads. Dimensionless L=S=rho=1 below, with x measured in units of L, frequency in units sqrt(S/rho)/L, and each dimensionless mass m_i=M_i/(rho L). Write m_i=eta w_i with w_i>0,sum w_i=1. At fixed distinct positions analytic perturbation near eta=0 and the PCE48 mass derivative give
omega_n=n pi [1-eta sum_i w_i sin^2(n pi x_i)]+O(eta^2).
The expansion is locally analytic jointly in eta and distinct ordered positions (transfer matrices have analytic lengths and masses, simple bare roots). Therefore V=pi J1+2pi J2-eta sum_i w_i F(x_i)+O(eta^2), where
F(x)=A sin^2(pi x)+B sin^2(2pi x), A=pi J1,B=2pi J2.
Put y=sin^2(pi x), so F=(A+4B)y-4B y^2. For 0<A<4B there are exactly two strict nondegenerate maxima at x*=arcsin(sqrt(y*))/pi and 1-x*, y*=1/2+A/(8B). At A>4B the midpoint is the sole nondegenerate maximum; at equality midpoint is quartically flat. This is a leading-order bifurcation threshold, not a claimed exact finite-mass threshold.

For two beads on different maxima, the gradient of V divided by eta has a nonsingular limiting Jacobian (positive diagonal entries -w_i F'' at the maxima). By the implicit function theorem there is a separated strict local minimum for sufficiently small positive eta, with positions x_i=x_i*+O(eta) and positive mechanical potential Hessian. Thus competing wave actions permit energetic stability of separated scatterers without longitudinal springs, unlike the single ground-branch no-go. This proves existence, not attraction under conservative dynamics, global minimality, or survival under full nonadiabatic coupling. Distinct positions stay separated by continuity.

Along this minimum branch,
omega_2/omega_1 = 2 - 2 eta y*(3-4y*)+O(eta^2).
The position corrections do not enter first-order frequency shifts because the bare frequencies are position independent. The coefficient is independent of the bead mass split but depends on independently prepared actions. It has both signs and vanishes only at A/B=2 (J1=4J2), an accidental first-order cancellation, not exact protection. The ratio is analytic along this small-eta branch; if constant on an interval in its connected analytic domain it is 2. Generic action preparation gives nonzero slope, so even the harmonic ratio is not fixed. The theorem is conditional on the adiabatic two-action model. Neither primes nor zeta inputs are used.

Physical prediction: independently calibrate tension, density, masses, and energies E_n=J_n omega_n; vary the two populated mode actions across the leading A=4B threshold. At light loading, measure reciprocal longitudinal forces and separated equilibrium positions, and independently measure the first two resonance frequencies while scaling total bead mass. Expect the analytic x* law, stable separated positions for two prepared maxima, and sign-changing spectral ratio slope, not a universal irrational ratio. Single ground action is the clustering control; uniform, power-law and random action/mass splits are additional controls. Must account for longitudinal convective effects, action exchange, collisions and finite mass corrections; laboratory validation and independent audit pending. No evidence for a fundamental arithmetic law.

## Executed local certificate

Python NumPy/SciPy, seed 491203, OPENBLAS_NUM_THREADS=1. 40 equilibria: uniform control, three generic power-law action and mass splits, six random action/mass splits, four masses 1e-4,1e-3,.01,.03. Independently calculated exact frozen shooting eigenfrequencies (nonoverlapping minmax brackets for modes 1 and 2), exact mode force and finite-difference potential force and Hessian. All assertions passed. Maximum scaled force residual 1.32601556e-11; max finite-difference force discrepancy 4.44353548e-10; Hessian antisymmetry max 5.40081313e-11; maximum leading ratio-slope error at eta=1e-4 was 3.27166694e-4. Minimum sampled Hessian eigenvalue divided by eta 6.590402470164037. Additional 48 arbitrary frozen layouts (uniform, generic power, random, imposed golden geometry; 1,2,4,8 beads, three masses) all within exact ratio bounds. These are not numerical tests of analyticity or of full mobile dynamics.

For uniform occupations the two limiting positions .26994654,.73005346, predicted slope -.84375; at eta=.03, positions .27123543,.72876457, ratio 1.975679307910422. Power-law exponent 2.5 instead predicts slope +.7071067811865472; at eta=.03, positions .37166533,.63312074, ratio 2.018853220659451. Parameters were investigator-selected without fitting. No claim of literature priority, laboratory or CI verification. Proof establishes the uniform obstruction and existence in the specified ideal models, not an RH-specific law.

Reproduction:
~~~python
import numpy as np
from scipy.optimize import brentq, root
rng=np.random.default_rng(491203)
def shoot(k,x,m):
    q=np.array([0.,1.]); prev=0.; norm=0.; states=[]
    for a,b in zip(np.r_[x,1.],np.r_[m,0.]):
        d=a-prev; A,B=q[0],q[1]/k; c,s=np.cos(k*d),np.sin(k*d)
        norm+=A*A*(d/2+np.sin(2*k*d)/(4*k))+B*B*(d/2-np.sin(2*k*d)/(4*k))+A*B*s*s/k
        q=np.array([c*q[0]+s*q[1]/k,-k*s*q[0]+c*q[1]])
        u,dl=q;norm+=b*u*u;q[1]-=k*k*b*u;states.append((u,dl,q[1]));prev=a
    return q[0],norm,np.array(states[:-1])
def mode(n,x,m):
    bare=n*np.pi;lo=bare/np.sqrt(1+sum(m)*bare**2/4)
    k=brentq(lambda k:shoot(k,x,m)[0],lo-1e-10,bare+1e-10,xtol=1e-13)
    f,N,st=shoot(k,x,m);u,dl,dr=st.T
    assert abs(f)<1e-10 and lo-1e-10<=k<=bare+1e-10
    return k,-k*m*u*(dl+dr)/(2*N),-k*u*u/(2*N)
def obs(x,m,J):
    a,b=[mode(n,x,m) for n in (1,2)]
    return J@np.array([a[0],b[0]]),J@np.array([a[1],b[1]]),b[0]/a[0]
sets=[('uniform',np.array([1.,1.]),np.array([.5,.5]))]
for alpha in [.5,1.5,2.5]:sets.append(('power',np.array([1.,2**(-alpha)]),np.array([1.,2**(-alpha)])/sum([1.,2**(-alpha)])))
for i in range(6):
    j2=rng.uniform(.17,1.2);w=rng.uniform(.2,.8);sets.append(('random',np.array([1.,j2]),np.array([w,1-w])))
mx=np.zeros(4);minH=np.inf;rows=0;allrows=[]
for kind,J,w in sets:
    y=.5+J[0]/(16*J[1]);x0=np.arcsin(np.sqrt(y))/np.pi;xstar=np.array([x0,1-x0]);coeff=-2*y*(3-4*y)
    for M in [1e-4,1e-3,.01,.03]:
        m=M*w
        sol=root(lambda x:obs(x,m,J)[1]/m,xstar,tol=1e-10);x=sol.x
        V,g,R=obs(x,m,J);assert sol.success or np.max(abs(g/m))<1e-8;assert 0<x[0]<x[1]<1
        d=1e-5;eye=np.eye(2)*d
        H=np.column_stack([(obs(x+h,m,J)[1]-obs(x-h,m,J)[1])/(2*d) for h in eye]);hs=np.linalg.eigvalsh((H+H.T)/2);assert hs[0]>0
        fd=np.array([(obs(x+h,m,J)[0]-obs(x-h,m,J)[0])/(2*d) for h in eye]);assert np.max(abs(fd-g))<1e-8
        err=abs((R-2)/M-coeff);shift=np.max(abs(x-xstar))
        if M==1e-4:assert err<.003 and shift<.001
        mx=np.maximum(mx,[np.max(abs(g/m)),np.max(abs(fd-g)),np.max(abs(H-H.T)),err if M==1e-4 else 0]);minH=min(minH,hs[0]/M);rows+=1
        allrows.append((kind,M,*x,R,coeff,hs[0]/M))
    print(kind,J,w,'x*',xstar,'dR/dM',coeff,'last',allrows[-1])
count=0;maxbracket=0.
for nbeads in [1,2,4,8]:
 for kind in ['uniform','power','random','golden']:
  f=np.arange(1,nbeads+1)/(nbeads+1)
  if kind=='uniform':x=f
  elif kind=='power':x=f**1.7
  elif kind=='random':x=np.sort(rng.uniform(.05,.95,nbeads))
  else:
   a=((1+np.sqrt(5))/2)**np.arange(nbeads+1);x=np.cumsum(a)[:-1]/sum(a)
  for M in [1e-4,.001,.01]:
   w=rng.uniform(.5,1.5,nbeads);m=M*w/sum(w)
   k1,k2=[mode(n,x,m)[0] for n in (1,2)];R=k2/k1
   low=2/np.sqrt(1+M*np.pi**2);high=2*np.sqrt(1+M*np.pi**2/4)
   assert low<=R<=high;count+=1;maxbracket=max(maxbracket,(R-low)/(high-low))
print('equilibria',rows,'max errors',mx,'minimum scaled curvature',minH,'arbitrary geometries',count,'max relative location in bound',maxbracket)
~~~

RESUME HERE: exact inertia-protected irrational ratio excluded for frozen geometry (even local scale interval), and for any adaptive geometry down to zero total bead mass at fixed transverse indices. Competing actions permit separation but do not select an irrational plateau on the light-mass analytic branch. Manager audit requested; no user-facing notification because no fundamental discovery or general falsification. Next distinct step: derive what happens when branch actions exchange through a reciprocal internal resonance rather than prescribing two action invariants; seek a genuinely conserved observable independent of preparation, or a scoped obstruction. No further static mass sweeps.
