# PCE59 — global nonlinear flux-energy bound under independent bond perturbations
2026-12-04. Manager audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for restricted finite model identities; P1/G1 OPEN. No routine notification. Source PCE58 9ab58a0e02c55a0d324afa0fea166c358f8feb4f (full patch retrieved), PCE-HESSIAN CONE_ENERGY.md blob 66f5f61a6a3dc2d3a34961b14a268c496b4681aa (tail retrieved), manager M63 BOARD blob 8b45ce7b3467ffa7e8905c78262c982bf8c1bb1e (tail retrieved), AGENTS, continuity 61459cf, state 91e1c96f, log 4fccb595, protocol ca67d897 (relevant excerpts). Dedicated AGENTS absent (404). User correction separates project from unrelated physical gates/queue/CI; no changes there. Earlier full discussion/auxiliary records not reconciled. No claim of literature novelty: this extends the earlier local phase Hessian to an exact global nonlinear inequality and tests broken bond symmetry.

## Exact all-time signed energy bound and flux observable
PCE58 model H=-a* A(theta)a+K, K=sum p_e²/(2 I_e), N=sum|a|², i adot=-A(theta)a, theta'=p/I, p'=-2g Im(conj(a_u) exp(i theta) a_v). Positive real symmetric zero-phase adjacency A, connected tree plus chords, positive edge weights w. Units as PCE58 (action unit one; physical time hbar/J0, hopping energy J0); no primes or zeta amplitudes. Let normalized positive Perron vector r of the zero-phase adjacency have eigenvalue lambda, z_j=a_j/r_j. Then for arbitrary complex amplitudes and arbitrary rotor angles, exactly
H+lambda N = K + sum_edges w_uv r_u r_v |z_u-exp(i theta_uv) z_v|².
Expand squares and use sum_v w_uv r_v=lambda r_u. Tree phases zero; chord phases free. This is NOT merely a local Hessian. Both terms nonnegative, so K and the weighted gradient energy each bounded by initial excess H+lambda N for all times and every positive inertia. Also |a|^T A |a| >= a* A(theta)a, hence H+lambda N >= gap*(N-|r^T |a||²), with gap=lambda-lambda_2(A)>0. For N=1, || |a|-r||² <= 2(H+lambda)/gap, so a near-ground wave cannot develop arbitrary amplitude nodes on a fixed finite graph.

For a chord from u to v with tree path u=x0,...,xk=v, set c_e=w_e r_i r_j. By telescope through the path plus chord, weighted Cauchy-Schwarz gives
|1-exp(i theta_uv)|² |z_v|² <= (sum_path+chord 1/c_e) (sum_path+chord c_e |z_i-exp(i theta_e) z_j|²)
<= (H+lambda N) sum_path+chord 1/c_e.
This is an all-time gauge-flux bound, not merely a bound on angle velocity. If N=1 and sqrt(2(H+lambda)/gap)<r_v, divide by [1-sqrt(2(H+lambda)/gap)/r_v]². Thus small excess protects both rotor kinetic energy and cycle flux for arbitrary time, not just within a short-time expansion. No attraction to the ground state is implied. For an expanding graph the spectral gap or minimum Perron occupation may vanish, so no uniform infinite-volume assertion.

Independent static bond perturbation A_eps=A0+eps D, same positive topology, D real symmetric and ||D||=1, initial wave r0 the unperturbed normalized Perron state; zero rotor phases/momenta. Define mu=r0^T A_eps r0 and delta=lambda_max(A_eps)-mu. Exact K<=delta, and if mu>lambda2(A_eps), Temple bound
delta<= ||(A_eps-mu)r0||²/(mu-lambda2(A_eps)).
Proof: expectation in r0 of (lambda_max-A_eps)(A_eps-lambda2) is nonpositive by spectral theorem. Expansion gives delta*(mu-lambda2)-variance<=0. Weyl gives denominator >=gap0-2|eps|, residual²=eps²||(1-r0r0^T)D r0||². Thus K=O(eps²) UNIFORMLY in time, inertia independent, and flux deviation O(|eps|) for each fixed graph. Simple-eigenvalue perturbation theory gives delta=eps² sum_{j<top}|r_j^T D r0|²/(lambda0-lambda_j)+O(eps³); follows by differentiating the eigenvector equation with r0^T r'=0. This coefficient is calibrated from independent static spectroscopy. The bound is a ceiling, not equality and not a universal frequency ratio. An excited radial superposition has nonzero initial excess even when eps=0: the energy argument does not protect it under arbitrary symmetry breaking. Radial perturbations preserve sibling equality and exact PCE58 dark invariance for any radial initial state. Generic splits do not; thus the mechanism is near-ground energetic protection rather than arithmetic selection. No RH or continuum claim.

Falsifiable prediction: prepare unperturbed ground wave and rest rotors, then quench calibrated positive real bond strengths by eps D; measure total kinetic energy and chord flux versus independently measured Perron gap and bond residual. Compare radial perturbations with split sibling bonds, random independent signs/magnitudes and inverse-square depth-weighted asymmetry; identical graph and normalized operator perturbation, no fitting. Compare a normalized excited radial wave with same apparatus. Any K above exact available excess, or chord flux above the bound given valid calibrated Hamiltonian, falsifies this ideal model. Finite damping, noise, externally changing couplings after quench, incoherent state preparation and small occupations require separate calibration. No lab implementation or continuum result.

## Executed local certificate
NumPy/SciPy DOP853, seed 591204, 72 native integrations, depths 2,3,4; four controls (split, random, inverse-square depth, radial); perturbation norm fractions .04,.02,.01 of original Perron gap; two wave preparations. Same topology and chord inventory throughout. Inertia is heterogeneous independently randomized at each amplitude, so no matched-amplitude dynamical scaling fit claimed; bound itself independent of inertia. Investigator-selected controls, not fitted. All assertions passed. Maximum absolute energy drift 1.96858085388385e-10; norm drift 8.944323059978387e-11. Maximum sampled ground K/available excess .5876781104475264; maximum sampled flux LHS/RHS .6250881825318211; maximum relative static second-order coefficient discrepancy .008479833306481055. Every symmetry-preserving radial run peak K<1e-17. Finite sample no interval enclosure; all-time bound analytic. No CI replay or independent audit. Code as executed:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(591204)
maxH=maxN=maxbound=maxphase=maxasym=0.; runs=0
for L in (2,3,4):
 n=2**(L+1)-1; ch=np.arange(1,n); par=(ch-1)//2; u=ch[::2];v=ch[1::2];g=np.full(len(u),.5);J=1/np.sqrt(2)
 def mat(w):
  B=np.zeros((n,n)); B[par,ch]=w; B[ch,par]=w
  A=B.copy();A[u,v]+=g;A[v,u]+=g
  return B,A
 B0,A0=mat(np.full(n-1,J)); lam,V=eigh(A0); r=abs(V[:,-1]);gap=lam[-1]-lam[-2]
 shell=np.floor(np.log2(ch+1)).astype(int); lev=np.floor(np.log2(np.arange(n)+1)).astype(int)
 b= np.cos(lev+.4)*r; b/=np.linalg.norm(b)
 for kind in ('split','random','power','radial'):
  if kind=='split': d=np.where(ch%2==1,1.,-1.)
  if kind=='random': d=rng.uniform(-1,1,n-1)
  if kind=='power': d=np.where(ch%2==1,1.,-1.)/shell**2
  if kind=='radial': d=(-1.)**shell
  D=mat(d)[0]; d/=np.linalg.norm(D,2);D=mat(d)[0]
  coef=np.sum((V[:,:-1].T@D@r)**2/(lam[-1]-lam[:-1])); assert coef>1e-10
  for frac in (.04,.02,.01):
   eps=gap*frac;B,A=mat(J+eps*d); ev,U=eigh(A); rr=abs(U[:,-1]);mu=r@A@r;delta=ev[-1]-mu
   residual=np.linalg.norm(A@r-mu*r)**2; temple=residual/(mu-ev[-2]); assert delta<=temple+1e-12
   asym=abs(delta/(eps**2*coef)-1);maxasym=max(maxasym,asym)
   I=np.exp(rng.uniform(-.5,.5,len(u)))
   for label,z in [('ground',r),('excited',b)]:
    m=len(u);N=z@z; avail=ev[-1]*N-z@A@z
    def calc(y):
     a=y[:n]; th=y[n:n+m].real;p=y[n+m:].real; w=g*np.exp(1j*th)
     f=B@a;np.add.at(f,u,w*a[v]);np.add.at(f,v,w.conj()*a[u]);j=2*np.imag(a[u].conj()*w*a[v]);return a,th,p,f,j
    def fun(t,y):
     a,th,p,f,j=calc(y);return np.r_[1j*f,p/I,-j]
    y0=np.r_[z,np.zeros(2*m)].astype(complex);H0=-z@A@z
    s=solve_ivp(fun,[0,20],y0,t_eval=np.linspace(0,20,201),rtol=2e-11,atol=2e-13,method='DOP853');assert s.success
    peak=0.; phasepeak=0.; ident=0.
    for y in s.y.T:
     a,th,p,f,j=calc(y);K=np.sum(p*p/(2*I));H=K-np.vdot(a,f).real;norm=np.vdot(a,a).real;peak=max(peak,K)
     maxH=max(maxH,abs(H-H0));maxN=max(maxN,abs(norm-N))
     q=a/rr; edge=np.sum((J+eps*d)*rr[par]*rr[ch]*abs(q[par]-q[ch])**2)+np.sum(g*rr[u]*rr[v]*abs(q[u]-np.exp(1j*th)*q[v])**2)
     ident=max(ident,abs(K+edge-(H+ev[-1]*norm)))
     wp=(J+eps*d[::2])*rr[par[::2]]*rr[u];wq=(J+eps*d[1::2])*rr[par[1::2]]*rr[v];wc=g*rr[u]*rr[v]
     lhs=abs(1-np.exp(1j*th))*abs(q[v]);rhs=np.sqrt(edge*(1/wp+1/wq+1/wc))
     maxphase=max(maxphase,np.max(lhs/(rhs+1e-30)));assert np.all(lhs<=rhs+1e-10)
     phasepeak=max(phasepeak,np.max(abs(1-np.exp(1j*th))))
    assert ident<1e-12 and peak<=avail+2e-9
    if kind=='radial':assert peak<1e-17
    if label=='ground': maxbound=max(maxbound,peak/delta)
    runs+=1; print(L,kind,frac,label,'available',avail,'peakK',peak,'K/available',peak/avail,'phase',phasepeak,'asym',asym,flush=True)
print('runs',runs,'maxH',maxH,'maxN',maxN,'maxbound',maxbound,'maxphase ratio',maxphase,'maxasym',maxasym)
assert maxH<2e-9 and maxN<2e-9 and maxasym<.15
~~~

RESUME HERE: all-time near-ground flux and kinetic protection proved in the restricted finite rotor model; no arithmetic spectrum, no autonomous attraction, no broad fundamental discovery. Next distinct experiment: assess whether the bound degenerates with depth using analytically controlled Perron shell occupation and cycle conductance; contrast local flux sensitivity in boundary versus bulk with randomized branching. Only continue if it discriminates a physical mechanism rather than generic spectral sweeps. No schedule change, previous research preserved.
