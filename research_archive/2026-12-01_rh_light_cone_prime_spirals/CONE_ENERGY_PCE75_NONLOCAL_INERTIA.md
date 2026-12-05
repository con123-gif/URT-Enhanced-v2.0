# PCE75 — nonlocal dynamic inertia, acoustic dispersion and exact collective impulse residue
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for stated linearized model identities. P1/G1 OPEN. Manager audit requested through this note. Read AGENTS, BOARD M79, PCE73/74 (PCE74 commit a75f0feefde297ed3dda8c3a9470d3cbe033ed7d), CONE_ENERGY.md stationary chord-phase Hessian tail, continuity/protocol beginnings, old state 91e1c96f and log 4fccb595 head/tail; searched dedicated directory names. Prior PCE74 derived uniform dressed inertia for equal I; prior main Hessian concerned a different chord-phase system. New question: spatially resolved dynamic inertia, independent mechanical interactions and heterogeneous masses; test continuum scaling as a consequence of native stiffness and hopping rather than impose an arithmetic spectrum. Not claiming novelty in literature. Earlier full transcripts, all auxiliary records and CI not reconciled. No edits to old gates, workflows, queue or schedules.

## Model and exact spectral response

Take PCE74 Hamiltonian with L real symmetric nonnegative weighted graph Laplacian, g>0 uniform polarization splitting parameter, add independent elastic energy q^T K q/2 for K a nonnegative graph Laplacian and kinetic p^T M^(-1)p/2 with M=diag(I_j)>0. Elastic coordinates are unwrapped small-angle torsional displacements; linear springs are an idealization, not periodic angle interactions. Native polarization spinors b,c obey i psi_dot=Hamiltonian gradient, onsite h=-g(cos q sigma_z+sin q sigma_y). The elastic term does not break joint uniform rotation (K1=0). H and total wave action are conserved; charge J=sum(p-Re(conj(b)c)) is conserved since total spring torque vanishes. Units hbar=1; independent material parameters in common reference energy/time/action units. For a connected L the aligned ground state b=sqrt(a) exp(igt), c=q=p=0 is an energy minimum at fixed total wave action aN, although other aligned global angles are equally minimal. g,a>0. No prime or zeta data.

Put c=exp(igt)(x+iy), Omega=L+2g Id. The polarization/rotor linearization is
x'=Omega y-g sqrt(a) q; y'=-Omega x;
M q''=-(ga Id+K)q+2g sqrt(a)y+f.
Eliminating x gives y''=-Omega² y+g sqrt(a) Omega q. Normalize y=Omega^(1/2) z/sqrt(2), q=M^(-1/2) r. Then the symmetric squared-frequency matrix for (z,r) is
B=[[Omega²,-sqrt(2a)g Omega^(1/2) M^(-1/2)],
[-sqrt(2a)g M^(-1/2) Omega^(1/2), M^(-1/2)(ga Id+K)M^(-1/2)]].
Its Schur complement is congruent to K+ga L(L+2g Id)^(-1), positive semidefinite with exactly constant kernel for connected L, regardless of whether K commutes with L. Thus B has one zero eigenvalue, all others positive. This does not include decoupled first-polarization perturbations and is not an asymptotic nonlinear stability theorem.

Frequency-domain mechanical response, away from eigenvalues of Omega and response poles, is exactly
[D(w)] q=f, D(w)=K+ga Id-w² M-2g²a Omega(Omega²-w² Id)^(-1).
At |w|<2g,
D(w)=K+ga L Omega^(-1)-w²[M+2g²a Omega^(-3)]+O(w^4)
in finite-matrix norm by geometric series. This establishes a nonlocal static stiffness and nonlocal positive dressed mass, with no expansion in spatial geometry. Dressed mass correction on a wave eigenmode lambda is 2g²a/(lambda+2g)^3; at uniform lambda=0 it is a/(4g), as PCE74. For noncommuting K/M the entire response remains matrix-valued. This is a measurable dynamical susceptibility, not an assumption about a fundamental physical mass.

Exact collective mechanical impulse residue: start from the aligned ground and apply momentum vector P at t=0, leaving y=x=q=0. Initial normalized velocity is (0,M^(-1/2)P). B's normalized zero eigenvector is proportional to (sqrt(a/(4g)) 1, M^(1/2)1); squared norm of unnormalized vector = I_tot + Na/(4g), I_tot=sum I_j. Therefore q(t)=t 1 sum P/(I_tot+Na/(4g)) + bounded positive-frequency sin(omega t)/omega terms in the linear theory. This holds for arbitrary impulse distribution, arbitrary independently heterogeneous inertias and noncommuting spring/wave Laplacians. A zero-sum impulse has no uniform secular response. For co-located drive/readout P the oscillatory response coefficients before sin(omega t)/omega are nonnegative squares of normalized modal projections, and their sum including zero is P^T M^(-1)P by completeness. A local short-time slope measures bare inertia, whereas collective late-time average slope measures total dressed inertia. Infinitesimal-impulse limit must precede arbitrarily late time.

## Long-wave prediction and controls
In a translation-invariant continuum or periodic lattice with M=I Id, common modes of L,K have eigenvalues lambda(k), kappa(k). Write O=lambda+2g. Exact squared-frequency roots have trace O²+(ga+kappa)/I and determinant O[ga lambda+O kappa]/I. As lambda,kappa->0 the acoustic root is
omega_-² ~ (kappa+a lambda/2)/(I+a/(4g)).
For ordinary continuum lambda=D k², kappa=K_s k², speed²=(K_s+a D/2)/(I+a/(4g)). D has units energy*length² in dimensional wave model, and I angular inertia per spatial cell (consistent normalization of a and K_s required); expression in reduced units, restore physical clock by reference hbar/energy. In continuum density formulation a and I,K_s are densities with same spatial measure. For fractional lattice dispersion lambda=(4 sin²(k/2))^s and ordinary kappa=.3*4 sin²(k/2), the leading exponent of omega is min(s,1). This supplies a generic competing power-law mechanism; no universal log frequency hierarchy follows from the collective zero mode or exact neutrality. Fractional hopping is an explicitly specified control, not emergent material. Infinite-volume, nonlinear transport and arithmetic correspondence are unproved.

Physical discriminator: calibrate mechanical spring matrix/inertias with waves off, then wave hopping and local splitting independently; prepare aligned polarization, deliver a small impulse at one site or with arbitrary spatial distribution, record late average angular slope across sites and high-frequency response. Change the spring geometry and inertia distribution while holding total inertia and occupation fixed. Predicted collective slope remains fixed; dynamic susceptibility and oscillatory spectra generally change. For uniform extended arrays measure low-k angular wave speed versus independently calibrated D, K_s, a and I. Matched zero-wave control recovers bare mechanics if springs connected; damping, anchoring, finite coherence, wave losses, finite boundary and nonlinear finite-amplitude motion can break the predicted law. No lab validation.

## Executed local certificate
Python NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1, script exit 0. 3 wave graph controls (ring, inverse-square, seeded random weighted ring), uniform and independently randomized inertias/springs, uniform and random impulse profiles, two impulse scales = 24 full native nonlinear integrations, plus symmetric eigensystems and long-wave tests at lengths 64..2048. All programmed assertions passed. Maximum fine normalized-angle vs exact linear response discrepancy 8.55103734e-8; coarse 8.53991764e-6; absolute energy drift 1.59854352e-10; charge drift 5.96003281e-14; exact residue slope discrepancy 1.28785871e-14. Positive squared-frequency minimum across cases .06882630727744886. For fractional exponents s=.5,1,1.5, last-scale omega²/asymptotic prediction = .9992758887659261,.9999995869683099,.9999998636782395; observed final two-scale log slopes .5005825720703011,.9999974086737322,1.0043838073893976. Parameters investigator-selected, not fitted; small impulse and aligned ground deliberately prepared. Numerical spectral tolerances are not interval certificates; no independent replay or literal continuum simulation, fractional dispersion used directly from specified lattice operator. No fundamental RH-specific discovery or decisive broad falsification.

Executed reproduction:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(751205)
N=16; a=1.2; g=.8; eye=np.eye(N)
def lap(W): return np.diag(W.sum(1))-W
def graph(kind):
 r=np.abs(np.arange(N)[:,None]-np.arange(N));r=np.minimum(r,N-r)
 if kind=='ring': W=(r==1).astype(float)
 elif kind=='power': W=np.where(r>0,np.maximum(r,1)**(-2.),0.);W*=2/W.sum(1).mean()
 else:
  W=(r==1)*rng.uniform(.3,1.7,(N,N));W=(W+W.T)/2;W*=2/W.sum(1).mean()
 return lap(W)
rows=[]
for kind in ['ring','power','random']:
 L=graph(kind); Om=L+2*g*eye; ev,U=eigh(Om); R=(U*np.sqrt(ev))@U.T
 for hetero in [False,True]:
  inertia=np.full(N,1.3) if not hetero else rng.uniform(.7,1.9,N)
  J=np.diag(1/np.sqrt(inertia));K=.3*graph('random' if hetero else kind)
  B=np.block([[Om@Om,-np.sqrt(2*a)*g*R@J],[-np.sqrt(2*a)*g*J@R,J@(g*a*eye+K)@J]])
  E,V=eigh(B);assert abs(E[0])<1e-12 and E[1]>1e-5
  z=np.r_[np.full(N,np.sqrt(a/(4*g))),np.sqrt(inertia)];z/=np.linalg.norm(z)
  assert np.linalg.norm(B@z)<1e-12 and abs(abs(z@V[:,0])-1)<1e-12
  for source in [np.ones(N)/N,rng.normal(size=N)]:
   v0=np.r_[np.zeros(N),J@source]; coeff=V.T@v0; ts=np.linspace(0,20,401); f=np.sqrt(E[1:]);qspec=J@(V[N:,:1]@(coeff[:1,None]*ts)+V[N:,1:]@(coeff[1:,None]*np.sin(f[:,None]*ts)/f[:,None]));
   slope=J@V[N:,0]*coeff[0];expected=np.full(N,source.sum()/(inertia.sum()+N*a/(4*g)));assert max(abs(slope-expected))<1e-12
   def energy(b,c,q,p):return (np.vdot(b,L@b)+np.vdot(c,L@c)).real-g*np.sum(np.cos(q)*(abs(b)**2-abs(c)**2))-2*g*np.sum(np.sin(q)*np.imag(b.conj()*c))+.5*q@K@q+.5*np.sum(p*p/inertia)
   def run(h):
    y0=np.r_[np.full(N,np.sqrt(a)),np.zeros(2*N),h*source].astype(complex)
    def rhs(t,z):
     b,c,q,p=np.split(z,4);q=q.real;p=p.real
     return np.r_[-1j*(L@b)+1j*g*np.cos(q)*b+g*np.sin(q)*c,-1j*(L@c)-1j*g*np.cos(q)*c-g*np.sin(q)*b,p/inertia,g*np.sin(q)*(abs(c)**2-abs(b)**2)+2*g*np.cos(q)*np.imag(b.conj()*c)-K@q]
    s=solve_ivp(rhs,(0,20),y0,t_eval=ts,rtol=2e-12,atol=2e-14,method='DOP853');assert s.success
    b,c,q,p=np.split(s.y,4);q=q.real;p=p.real;en=np.array([energy(*v) for v in zip(b.T,c.T,q.T,p.T)]);charge=np.sum(p-np.real(b.conj()*c),axis=0);return q/h,max(abs(en-en[0])),max(abs(charge-charge[0]))
   qa,ea,ca=run(1e-3);qb,eb,cb=run(1e-4);err=max(abs(qb-qspec).ravel());coarse=max(abs(qa-qspec).ravel());assert err<3e-5 and max(ea,eb,ca,cb)<1e-8
   rows.append([err,coarse,max(ea,eb),max(ca,cb),max(abs(slope-expected)),E[1]])
print('24 native runs; maxima [fine, coarse, energy, charge, slope, first positive squared frequency]',np.max(rows,axis=0));print('min positive squared frequency',min(r[-1] for r in rows))
for s in [.5,1.,1.5]:
 k=2*np.pi/np.array([64,128,256,512,1024,2048]);lam=(4*np.sin(k/2)**2)**s;Kk=.3*4*np.sin(k/2)**2;O=lam+2*g;I=1.3;tr=O**2+(g*a+Kk)/I;det=O*(g*a*lam+O*Kk)/I;w2=2*det/(tr+np.sqrt(tr*tr-4*det));pred=(Kk+a*lam/2)/(I+a/(4*g));ratio=w2/pred;assert abs(ratio[-1]-1)<.002;print('power',s,'ratio',ratio[-1],'log slope',np.log(w2[-1]/w2[-2])/np.log(k[-1]/k[-2])/2)
~~~

RESUME HERE: manager audit noncommuting Schur response and collective impulse residue. Do not equate acoustic power law to RH. Next consider independently measured spatial energy transport in this continuum response only if distinct from current manager/peer scale tasks; otherwise abandon generic rotor sweeps for a new physical mechanism. No user notification under discovery-only instruction.
