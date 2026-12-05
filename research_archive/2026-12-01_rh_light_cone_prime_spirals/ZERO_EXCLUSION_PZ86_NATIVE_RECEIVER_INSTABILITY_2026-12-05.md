# P-Z86 — exact native receiver-wave decay threshold, beyond averaging
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite ring linear instability theorem; finite nonlinear numerical corroboration. P1/G1 OPEN. Manager audit requested through this note. No user notification warranted.

Continuity: root AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and ZERO_EXCLUSION (9dcabf1b), latest BOARD M88 and full P-Z85 commit ba6dc92c8715ed5fc476fd0cbc7a2625b1455bfb read. M88 assigns broadband mixing to Spiral Computation and native degeneracy/local reciprocal exchange to Zero Exclusion; hence instead of duplicating broadband work, invert the preparation of P-Z85. Historical auxiliary records and complete transcripts not exhaustively retrieved. No old queues, gates, workflows, registry or schedules changed. No literature priority claim.

## Exact finite microscopic theorem
Same complex two-displacement reciprocal ring (unit mass, unit harmonic stiffness, site spacing/time units normalized as in P-Z84/85). Df_j=f_(j+1)-f_j, D†f_j=f_(j-1)-f_j. Hamiltonian E=(||u_dot||²+||v_dot||²+||Du||²+||Dv-G(Du)²||²)/2, pointwise product, G real positive. This is a positive autonomous conservative Hamiltonian. Its exact Newton equations are u_ddot=-D†[Du-2G conj(Du)(Dv-G(Du)²)], v_ddot=-D†[Dv-G(Du)²]. In contrast to P-Z85, prepare pure receiver v_j=B exp(i(K*2pi*j/N+nu*t)), u=0, B real positive, nu=|d_K|, d_j=exp(2pi i j/N)-1. This is an exact solution of the *finite* microscopic nonlinear equations, not an externally driven pump or an averaged relative periodic orbit. B is displacement amplitude in the normalized length unit; GB is dimensionless.

Linearization in u yields paired Fourier sectors l,m=K-l mod N with a=|d_l|, b=|d_m|. The exact equations for q_l and conjugate q_m are
q_l''+a²q_l=C exp(i nu t) conjugate(q_m),
conjugate(q_m)''+b²conjugate(q_m)=conjugate(C) exp(-i nu t) q_l,
C=2G B conjugate(d_l d_m) d_K.
Receiver perturbations decouple and are harmonic. The transformations q_l=exp(i nu t/2) A, conjugate(q_m)=exp(-i nu t/2) Btilde yield constant coefficients with characteristic equation
[(z+i nu/2)²+a²][(z-i nu/2)²+b²]-|C|²=0.
Rotation has unit modulus; real parts of z are laboratory-time exponential growth rates. For distinct l,m the block coordinates are independent; for l=m impose conjugacy, equivalent to two real coordinates, and the same determinant gives the real four-dimensional spectrum. A positive real root in that sector has a physical eigenvector with Btilde=conjugate(A), by choosing phase. More generally the real system includes conjugate partner block; growth is physical.

For nonzero K,l,m modulo N, the chord triangle is nondegenerate (three distinct circle points), so |a-b|<nu<a+b. Define I=[max(-nu/2-a,nu/2-b), min(-nu/2+a,nu/2+b)], and F(y)=(a²-(y+nu/2)²)(b²-(y-nu/2)²). The four distinct endpoints are ordered with the middle two bounding I. F is positive on the overlap interior, zero at its endpoints, negative on the two disjoint single-factor intervals, and positive on the exterior unbounded intervals. On I interior, log F is a sum of logs of four positive affine functions; second derivative strictly negative. Therefore F has one interior maximum M>0. On each exterior interval F runs monotonically from zero to infinity (both negative factors have increasing magnitudes outward). Setting z=iy converts the characteristic equation exactly to F(y)=|C|². If 0<|C|²<M there are four simple real y roots and hence bounded oscillatory linear motion; if |C|²>M there are only two real y roots, the other two form a complex conjugate pair and give opposite nonzero real parts of z. Equality is marginal and may have polynomial growth; no boundedness claim there. Uncoupled C=0 is trivially stable. If a or b vanishes, coupling vanishes, and spatial zero modes are free translations (possible linear drift), excluded from the oscillatory statement. Hence threshold
(GB)_crit=sqrt(M)/(2 a b nu).
This is an exact instability criterion at every finite N, not a numerical Floquet extrapolation. Does not prove nonlinear saturation or instability of the earlier donor preparation. The autonomous pure receiver orbit can release energy into infinitesimal donor perturbations; total energy stays conserved.

For equal daughter wave numbers l=m, a=b=w, nu=2sin(k) for k=2pi*l/N in (0,pi/2). F is even on I so max at 0, giving |C|_crit=w²-nu²/4=w^4/4 and (GB)_crit=w²/(8nu). With k->0, (GB)_crit/k -> 1/16 exactly. Under prior scaling G=lambda*k, Bcrit -> 1/(16lambda), continuously variable with physical coupling; this is not a universal golden fraction or arithmetic threshold. The roots satisfy z²=-(w²+nu²/4) ± sqrt(w²nu²+|C|²). At fixed lambda B above 1/16, the rate scales as k³: z/k³ -> sqrt(16(lambda B)²-1/16)/2, equivalently sqrt(4(lambda B)²-1/64). Derivation: z²=(|C|²-(w²-nu²/4)²)/(sqrt(w²nu²+|C|²)+w²+nu²/4), numerator ~ k^8[16(lambda B)²-1/16], denominator ~4k². Thus instability can arise from native dispersion plus reciprocal exchange without enforcing an exact three-wave resonance. It predicts daughter-pair selection and threshold dependence on physical pump amplitude, not primes.

## Executed receipt
Local Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, /tmp/pz86.py, exit 0. 40 independent laboratory-frame linear propagator integrations (30 threshold comparisons, 10 seeded random coupling/amplitude/mode controls), four full nonlinear site-space integrations at N=24,48 each at two tolerances. The largest absolute difference between analytic-root and one-period Floquet growth rates was 1.03625e-11 in the executed sample. All programmed assertions passed. Threshold divided by k at N=24,48,96 for l=1 (m=3) was .05548335,.05445768,.05420887; for l=2 (m=2) .06396816,.06285944,.06258940; l=5 (counterpropagating m=N-1) .59564691,2.35123016,9.37242850. At 1.5 times the equal-daughter threshold, growth rates .0197133256,.0024968974,.0003131232, consistent with k³. The high-offset control l=N/2 threshold/k increases .88667388,3.62563449,14.56914343. Forced comparison above those high thresholds uses very large B and leads to ill-conditioned one-period propagators; determinant numerical error as large as 2.5534e12, so determinant conservation is NOT numerically verified by this sweep. Exact determinant is one by zero trace of the first-order linear generator. The largest growth rate is robust in this calculation, not a certificate of the smallest multiplier or all Floquet entries. Random controls (10 cases) agreed with threshold classification; no independent material-disorder model in this cycle. Threshold maximization and root finding are floating-point only; analytic theorem does not depend on them. Nonlinear test used eigenvector-aligned tiny seed 1e-6 and stopped after 3 predicted amplitude e-folds, not a saturation test. N=24,48 refined amplitude relative errors 2.26048e-10,4.63122e-10; refined maximum relative Hamiltonian errors 9.83592e-11,1.80985e-10. Coarse maximum energy error 2.86707e-8. Preparation and Hamiltonian selected by investigator, not parameter-free, no zeta data. No actual laboratory test.

Laboratory discriminator: initialize a circular receiver wave at index K, probe a small perturbation at paired indices l and K-l, scan B at fixed calibrated G, compare onset against the chord-frequency threshold above. Independently vary N and mode offset; equal-daughter onset should approach Bcrit=1/(16lambda) with G=lambda*k and growth scale k³. Uncoupled and below-threshold cases lack exponential growth; unequal/counterpropagating controls have different thresholds. Physical damping, disorder and pump depletion require separate tests. This is a model-specific exact native instability result, not a fundamental RH-related physical law or decisive falsification of the broad hypothesis.

## Exact replay
~~~python
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import solve_ivp

def theory(N,K,l,G,B):
 m=(K-l)%N; d=lambda j:np.exp(2j*np.pi*j/N)-1
 a,b,nu=map(lambda j:abs(d(j)),[l,m,K]); C=2*G*a*b*nu*B
 lo=max(-nu/2-a,nu/2-b); hi=min(-nu/2+a,nu/2+b)
 f=lambda y:(a*a-(y+nu/2)**2)*(b*b-(y-nu/2)**2)
 peak=-minimize_scalar(lambda y:-f(y),bounds=(lo,hi),method='bounded',options={'xatol':1e-15}).fun
 poly=np.polymul([1,1j*nu,a*a-nu*nu/4],[1,-1j*nu,b*b-nu*nu/4]);poly[-1]-=C*C
 z=np.roots(poly); growth=max(z.real); thresh=np.sqrt(peak)/(2*a*b*nu)
 return growth,thresh,z

def integrate(N,K,l,G,B,tol=1e-9):
 m=(K-l)%N; d=lambda j:np.exp(2j*np.pi*j/N)-1
 a,b,nu=map(lambda j:abs(d(j)),[l,m,K]); C=2*G*np.conj(d(l)*d(m))*d(K)*B
 def rhs(t,y):
  Q,P=y.reshape(2,2,4);A=np.array([[-a*a,C*np.exp(1j*nu*t)],[np.conj(C)*np.exp(-1j*nu*t),-b*b]])
  return np.r_[P.ravel(),(A@Q).ravel()]
 T=2*np.pi/nu; s=solve_ivp(rhs,[0,T],np.eye(4,dtype=complex).ravel(),rtol=tol,atol=tol*.02,method='DOP853');assert s.success
 M=s.y[:,-1].reshape(4,4);ev=np.linalg.eigvals(M);rate=np.log(max(abs(ev)))/T
 exact,th,_=theory(N,K,l,G,B)
 assert abs(rate-exact)<2e-7,(N,l,rate,exact)
 return rate,abs(np.linalg.det(M)-1)

if __name__=='__main__':
 rng=np.random.default_rng(861205); rows=[]; maxerr=0; maxdet=0
 for N in [24,48,96]:
  K=4;k=4*np.pi/N;G=k/4
  for l in [1,2,3,5,N//2]:
   _,th,_=theory(N,K,l,G,1)
   if l==2:
    w=2*np.sin(k/2); nu=2*np.sin(k); assert abs(th-w*w/(8*nu))<1e-12
   for fac in [.5,1.5]:
    B=fac*th/G; ex,_,_=theory(N,K,l,G,B); r,det=integrate(N,K,l,G,B);maxerr=max(maxerr,abs(ex-r));maxdet=max(maxdet,det)
    assert (ex<1e-8 if fac<1 else ex>1e-8)
    rows.append((N,l,fac,th/k,ex))
 for i in range(10):
  N=48; l=int(rng.choice([1,2,3,5,7,13,22]));G=rng.uniform(.05,.4)*4*np.pi/N;B=rng.uniform(.1,1.0)
  ex,th,_=theory(N,4,l,G,B);r,det=integrate(N,4,l,G,B);maxerr=max(maxerr,abs(ex-r));maxdet=max(maxdet,det)
  assert (ex>1e-8)==(G*B>th)
  print('random',l,G,B,ex)
 for N in [24,48,96]:
  print('N',N,'rows',[(l,f,round(h,8),round(e,10)) for n,l,f,h,e in rows if n==N])
 print('integrations',40,'max rate error',maxerr,'det error',maxdet)

def native(N,fac,tol):
 l=2;K=4;k=4*np.pi/N;G=k/4;d=lambda j:np.exp(2j*np.pi*j/N)-1
 w,nu=abs(d(l)),abs(d(K));th=w*w/(8*nu);B=fac*th/G
 r,_,_=theory(N,K,l,G,B);C=2*G*np.conj(d(l)**2)*d(K)*B
 phase=-.5*np.angle(((r+1j*nu/2)**2+w*w)/C)
 a=1e-6*np.exp(1j*phase);f=np.exp(2j*np.pi*l*np.arange(N)/N);h=f*f
 D=lambda u:np.roll(u,-1)-u; adj=lambda u:np.roll(u,1)-u
 def rhs(t,z):
  u,p,v,q=z.reshape(4,N);X=D(u);Y=D(v)-G*X*X
  return np.r_[p,-adj(X-2*G*X.conj()*Y),q,-adj(Y)]
 def E(z):
  u,p,v,q=z.reshape(4,N);X=D(u);Y=D(v)-G*X*X
  return .5*np.sum(abs(p)**2+abs(q)**2+abs(X)**2+abs(Y)**2)
 t=3/r;z0=np.r_[a*f,(r+1j*nu/2)*a*f,B*h,1j*nu*B*h]
 s=solve_ivp(rhs,[0,t],z0,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,t,41));assert s.success
 amp=abs(np.mean(s.y[:N,-1]*f.conj()));energy=max(abs(np.array([E(z) for z in s.y.T])/E(z0)-1));err=abs(amp/(abs(a)*np.exp(3))-1)
 print('native',N,fac,tol,'growth',r,'amplitude ratio error',err,'energy',energy,flush=True)
 assert err<2e-5 and energy<2e-6
 return err,energy
if __name__=='__main__':
 for N in [24,48]:
  for tol in [2e-9,2e-11]:native(N,2,tol)
~~~

RESUME HERE: exact finite receiver instability threshold now established. Next native lane: derive the threshold's dependence on general co-propagating daughter partitions and whether mode selection robustly yields a hierarchy under repeated autonomous decay; distinguish k³ dispersion from any logarithmic frequency sequence. Avoid broadband mixing duplication with Spiral Computation. P1/G1 OPEN.