# P-I82 — native mass balance versus bond-gradient selection at a reciprocal optical threshold (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for fixed finite-device analytic limits, local certificate executed; independent audit requested. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 426604f39d664ee49e78d597ee7790a2b77b31c4 (M82 audits I81), I81 d6689ce8bccf3695c829900efd8ca60d54425ab7, manuscript 1a9f3b14eb4b390c4be14e30accef66ba3488324. CI summary 13f38b22 PASS on 6c668ae, not replay of I82. Current conversation and board/preceding integration records checked; historical and auxiliary retrieval not exhaustive. M82 local passive resonator result distinct from propagating two-rail model here; I81 assumed off-diagonal onsite interaction. No literature priority claim.

## Independent mechanical dynamics
Two ungrounded parallel infinite nearest-neighbor chains, equilibrium spacing ell, lead masses M, longitudinal springs K, reciprocal rung springs K Delta/2. Displacements u_j,w_j, normalized time sqrt(M/K), energy K U^2 for displacement unit U. H=1/2 sum_j[m_j^+ udot_j^2+m_j^- wdot_j^2 + k_j^+(u_(j+1)-u_j)^2+k_j^-(w_(j+1)-w_j)^2+(Delta/2)(u_j-w_j)^2]. All dimensionless masses/springs positive, 0<Delta<4. Finite fixed support. Autonomous linear Hamiltonian, energy and total momentum (for summable localized motion) conserved by time independence and joint translation. No pinning, nonreciprocity, prime or zero inputs. Normal coordinates p=(u+w)/sqrt(2), q=(u-w)/sqrt(2). In uniform leads dispersion E=omega^2=2-2 cos k0=Delta+2-2 cos k1, group velocities in physical units ell sqrt(K/M) sin(k_n)/sqrt(E). Energy flux ratio for equal incident frequency is v1/v0, v_n=2 sin k_n; same mass normalization in leads.

Two distinct fixed-inventory perturbations, both physically reciprocal:
A: m_j^+=1+g f_j, m_j^-=1-g f_j, k^+=k^-=1. Local mass redistribution preserves total site mass exactly. In harmonic dynamic matrix E Mmat-Vmat, diagonal entries in parity coordinates are exactly unchanged and offdiag interaction F(E)=-E diag(f) in the I81 outgoing equations. No positivity issue if |g f|<1. At fixed y=v1/g²>0 as g->0, F(E)->F_*=-Delta diag(f). I81 result applies verbatim: a=1^T F_* e_*, L=1^T F_* G_* F_*1, A=|a|²/v_*, P->2y A/[(Re L)^2+(y+A)^2]. Point mass redistribution achieves limit 1/2 at y=Delta²/v_* (provided Delta>0), but finite support shape dependence persists. The detuning of E (squared frequency) scales as g^4 y²/4, actual frequency detuning sqrt(K/M) g^4 y²/(8 sqrt(Delta)).
B: masses unchanged, redistribute longitudinal spring constants k_j^+=1+g f_j,k_j^-=1-g f_j. In support of n sites with n-1 perturbed bonds, B is forward difference matrix and F=B^T diag(f)B. Diagonal entries in parity dynamic matrix unchanged, but F1=0, unlike A. This structural difference is a consequence of each longitudinal spring depending on displacement difference. The optical uniform displacement in each rail has zero longitudinal strain even though rung strain is nonzero. Outgoing equations p=e+g G0 F q, q=g G1 F p, with G_n(j,l)=exp(i k_n |j-l|)/(i v_n). Since 1^T F=0, G1 F=(G1-11^T/(i v1))F tends to Ddist F/2 (Ddist_jl=|j-l|) entrywise at the lower edge. Both G0 F and G1 F bounded; inversion via Neumann series gives p=e+O(g²), q/g->Ddist F e_*/2. At exterior boundary sites 0,n-1 the q/g limit is respectively + and - (j^T F e_*)/2, since sum of source F e_*=0. Thus P/g^4 -> y |j^T F e_*|²/(2 v_*) along fixed y, and P=O(g² v1) for small g and v1 including outside the g^4 detuning window. This is a strict contrast with order-one mass conversion; if moment vanishes the leading coefficient is zero, not a universal nonzero rate. Uniform asymptotics on compact y>0 intervals, fixed support only. No growing device or arbitrarily high frequency claim.

Exchange of rails maps g to -g; alone this only implies diagonals even in g, not zero. For A add common mass drift c g² h_j to both rail masses, h=|f| chosen for control. In outgoing system D=-E c g² diag(h), p=e+G0(D p+g F q), q=G1(g F p+D q). Rescale Q=g q. The rank-one limit yields denominator iy-L+Delta c sum h (so Re L is shifted by -Delta c sum h); P(y) above with this shifted real part. Thus even exchange-compatible O(g²) common drift changes limiting peak. At a point and common O(g) drift c g, exact denominator has real part -E c/g in rescaled optical equation, with additional ground diagonal correction O(g); P=O(g²). Exact local mass or spring inventory enforces the stronger diagonal cancellation, not generic symmetry. No tuned cancellation required for that inventory identity, but manufacture/assembly of the profile is externally chosen, not autonomous self-organization.

## Executed certificate
Local Python/NumPy OPENBLAS_NUM_THREADS=1 python /tmp/i82.py exit 0, 250 paired solves (500 complex linear solves), independent parity Green vs physical-rail lead matching, 8 profiles (point, two power laws, golden geometric, four seeded random), five g values and three y, plus ten point drift controls. Maximum flux discrepancy 1.1102230246251565e-15; max scaled field matching discrepancy 1.9042706139588465e-10; maximum relative limit error 5.0002293808804055e-05. All programmed assertions passed. At g=.005,y=1 point mass conversion .48151578926; point bond P/g^4=.30795627856, actual fraction 1.92472674e-10. Golden mass .31411554725, bond P/g^4=.20763804034; random mass .31876643 to .47148480, bond scaled .11595368 to .54535941. At point y=Delta²/v_* common linear drift P decreases .00482003455 to .00001896498; quadratic drift .30194952792 to .30137213358. No arithmetic signals injected or measured.

Physical test: build equal lead chains, independently weigh and calibrate rung/longitudinal stiffness and static common mass mismatch; vary differential mass versus differential spring perturbations at fixed local total. Inject symmetric narrow wave packets just above optical edge, resolve antisymmetric output energy from both ends, compare at v1/g² fixed. Common drift must be characterized at order g²; source bandwidth in squared frequency o(g^4), time observation much longer than inverse physical frequency detuning, long leads to prevent echoes. Differential spring model suppresses flux by g^4 relative to mass case in same window. Small signals, damping, finite leads, profile mismatch and edge calibration may dominate; no hardware or time-domain packet integration, no certified numerical enclosures/independent CI replay. Numerical controls and Delta are investigator-selected, not fitted or fundamental constants. No independently generated logarithmic/arithmetic spectrum or decisive broad RH-as-physics falsification. Manager audit requested for F1=0 selection, mass-versus-stiffness distinction, common drift rank-one limit, flux units. Next: compare native joint kinetic/elastic redistribution using independently imposed physical constraints and packet-integrated finite-band signal, or a different physical route if no new observable. No modification to other project, gates, workflows, schedules.

## Exact local replay
~~~python
import numpy as np
rng=np.random.default_rng(821205)
phi=(1+np.sqrt(5))/2; delta=1.1
ks=np.arccos(1-delta/2); vs=2*np.sin(ks)
profiles={'point':np.array([1.]),'power1':np.arange(1.,7),'power2':np.arange(1.,7)**2,'golden':phi**(-np.arange(6.))}
for i in range(4): profiles['random'+str(i)]=rng.uniform(-1,1,6)
profiles={n:f/np.linalg.norm(f) for n,f in profiles.items()}

def calc(f,g,y,kind,c=0,order=2):
 n=len(f)+1; j=np.arange(n); dist=abs(j[:,None]-j[None,:]); I=np.eye(n); k1=np.arcsin(g*g*y/2); eps=4*np.sin(k1/2)**2; E=delta+eps;k0=np.arccos(1-E/2);v0=2*np.sin(k0);v1=g*g*y
 ff=np.r_[f,0.]; B=np.diff(I,axis=0); F=-E*np.diag(ff) if kind=='mass' else B.T@np.diag(f)@B
 D=-E*c*g**order*np.diag(abs(ff)); G0=np.exp(1j*k0*dist)/(1j*v0); G1=np.exp(1j*k1*dist)/(1j*v1)
 if kind=='bond': G1F=(np.expm1(1j*k1*dist)/(1j*v1))@F # exact F annihilates uniform vector
 else: G1F=G1@F
 e=np.exp(1j*k0*j)
 p,q=np.linalg.solve(np.block([[I-G0@D,-g*G0@F],[-g*G1F,I-G1@D]]),np.r_[e,np.zeros(n)]).reshape(2,n)
 src=D@p+g*F@q;r=e@src/(1j*v0);t=1+e.conj()@src/(1j*v0);P=v1/v0*(abs(q[0])**2+abs(q[-1])**2)
 K=2*I-np.eye(n,k=1)-np.eye(n,k=-1)
 # Independent solve in physical rail coordinates, with exact lead parity admittance.
 M=np.block([[I+c*g**order*np.diag(abs(ff)),np.zeros_like(I)],[np.zeros_like(I),I+c*g**order*np.diag(abs(ff))]])
 V=np.block([[K+delta/2*I,-delta/2*I],[ -delta/2*I,K+delta/2*I]])
 if kind=='mass': M+=g*np.block([[np.diag(ff),np.zeros_like(I)],[np.zeros_like(I),-np.diag(ff)]])
 else:
  W=B.T@np.diag(f)@B;V+=g*np.block([[W,np.zeros_like(I)],[np.zeros_like(I),-W]])
 assert np.linalg.eigvalsh(M).min()>0 and 1-g*np.max(abs(f))>0
 A=(E*M-V).astype(complex); Z=np.array([[np.exp(1j*k0)+np.exp(1j*k1),np.exp(1j*k0)-np.exp(1j*k1)],[np.exp(1j*k0)-np.exp(1j*k1),np.exp(1j*k0)+np.exp(1j*k1)]])/2
 for h in [0,n-1]:
  ix=np.array([h,h+n]);A[np.ix_(ix,ix)]+=Z
 b=np.zeros(2*n,complex);b[[0,n]]=1j*v0/np.sqrt(2);u,w=np.linalg.solve(A,b).reshape(2,n);pp=(u+w)/np.sqrt(2);qq=(u-w)/np.sqrt(2)
 err=max(np.max(abs(p-pp)),g*np.max(abs(q-qq)))
 return P,abs(abs(r)**2+abs(t)**2+P-1),err

def asym(f,y,kind,c=0):
 n=len(f)+1;j=np.arange(n);e=np.exp(1j*ks*j);ff=np.r_[f,0.];G=np.exp(1j*ks*abs(j[:,None]-j[None,:]))/(1j*vs);B=np.diff(np.eye(n),axis=0)
 if kind=='mass':
  a=-delta*ff;L=a@G@a;A=abs(a@e)**2/vs;d=-delta*c*sum(abs(ff));return 2*y*A/((L.real+d)**2+(y+A)**2)
 F=B.T@np.diag(f)@B;return y/(2*vs)*abs(j@F@e)**2

maxflux=maxmatch=0.;count=0;rows=[]
for name,f in profiles.items():
 for kind in ['mass','bond']:
  for y in [.3,1.,3.]:
   pred=asym(f,y,kind); vals=[]
   assert pred>1e-8
   for g in [.08,.04,.02,.01,.005]:
    P,fl,er=calc(f,g,y,kind);maxflux=max(maxflux,fl);maxmatch=max(maxmatch,er);count+=1;vals.append(P if kind=='mass' else P/g**4)
   err=abs(vals[-1]/pred-1);assert err<.003,(name,kind,y,err)
   rows.append((name,kind,y,pred,vals[-1],err))
# Point drift: quadratic common drift changes limit; linear common drift kills it.
f=profiles['point'];y=delta**2/vs
for order in [1,2]:
 vals=[]
 for g in [.08,.04,.02,.01,.005]:
  P,fl,er=calc(f,g,y,'mass',c=1,order=order);maxflux=max(maxflux,fl);maxmatch=max(maxmatch,er);count+=1;vals.append(P)
 if order==2: assert abs(vals[-1]-asym(f,y,'mass',1))<.001
 else: assert vals[-1]<vals[0]/100
 print('drift',order,vals)
for row in rows:
 if row[2]==1.: print(row)
print('pairs',count,'flux',maxflux,'match',maxmatch,'max relative limit error',max(r[-1] for r in rows))
assert maxflux<1e-10 and maxmatch<1e-6
~~~

RESUME HERE: audit above scoped native parity model, not universal half threshold. Test mass and bond combination or integrated bandwidth, avoid repeating I81. P1/G1 OPEN; no user notification.
