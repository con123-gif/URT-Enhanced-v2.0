# PS121 — geometric residue fixes closed and open reciprocal-instability scaling
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the analytic geometric normalization and scoped open small-coupling result; finite-harmonic numerical closed comparison, not full PDE theorem. P1/G1 OPEN. Manager audit requested; no notification-level discovery.
Continuity: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, native CI 0c23a5f5 PASS at da9a93e unrelated to this test; BOARD 89d05835 tail M132, SCATTERING 9a87e999, PS119 0fe66180 and PS120 abd12b153 read. Previous reported results: PS119 distributed aperture impedance and adiabatic torque sign, PS120 finite-inertia two-mode normal form with prescribed coupling; PS114 sidebands, PS115 continuum tail. The new delta is actual geometric contact normalization and replacement of the near-degenerate closed scaling by a different open scaling in the same geometry. Prior conversation summaries and board recovered, full transcripts and all earlier certificates not recovered. No edits to old queues, gates, board, workflows, schedules. No prime frequencies, zeta amplitudes or fitted physical constants.

## Analytic result
Reuse PS119 exact parity-sector distributed-transducer Hamiltonian, with dimensionless time ct/R and angular separation theta. Odd core modes lambda_i, g_i(theta), scalar lead mass squared 1/4, contact h, inertia J. At a simple target mode lambda_0=omega^2>1/4 and a node theta_0, g_0=0, a=g'_0(theta_0). Exact carrier q_0=A cos(omega t), all other fields zero and theta fixed, solves autonomous Hamiltonian. Linear transverse mechanics x=theta-theta_0, y=lead and background core perturbations: J x''=-a A cos(omega t)u(0,t). Background wave system forced at port by a A cos(omega t)x; other coupling derivatives multiply two perturbations and vanish at linear order. In particular direct diagonal curvature <0|K''|0>=0, since only contact terms depend on angle and the dark vector has u=0. Carrier amplitude perturbations decouple at this order. Total full Hamiltonian conserved with closed lead or with infinite lead including radiated energy; exponential instability transfers carrier energy only beyond linear order, no spontaneous energy production.

Closed lead Dirichlet end ell. Let B(E)=h+sum_(i!=0)g_i^2/(E-lambda_i), k=sqrt(E-1/4), D(E)=-k cot(k ell)-B(E). At D(E)=0 the background eigenfunction with u(0)=1 has u(z)=sin(k(ell-z))/sin(k ell), core q_i=g_i/(E-lambda_i). Its squared norm is exactly
P=D'(E)=ell/(2 sin^2(k ell))-cot(k ell)/(2k)+sum_(i!=0)g_i^2/(E-lambda_i)^2 >0.
Proof: integrate u^2 along lead and differentiate D. The normalized off-diagonal squared-frequency derivative of the two degenerate eigenvectors is a/sqrt(P), not an arbitrary coefficient. Degenerate splitting in x is +/- |a x|/sqrt(P)+O(x^2) under isolated double-eigenvalue assumptions. With normalized carrier time omega t and inertia-scaled angle, PS120 coupling g=|a A|/(sqrt(J P) omega^2). To impose detuned control E_c=E(1+2d g^(2/3)) choose ell=(pi/2+arctan(B(E_c)/sqrt(E_c-1/4)))/sqrt(E_c-1/4). This is externally set length, not dynamically selected. Near d=+1/2 the resonant two-mode prediction is s_closed/omega ~ (1/2)g^(2/3). P evaluated at exact degeneracy, changes smoothly for the detuning experiment. This is a leading normal-form prediction, conditional on spectator nonresonance in the full closed lead; no uniform infinite-dimensional small-divisor control asserted.

Open lead: for Laplace z with Re z>0 use decaying outgoing solution, kappa=sqrt(z^2+1/4) with Re kappa>0. Exact port compliance
G(z)=1/[kappa+h-sum_(i!=0)g_i^2/(z^2+lambda_i)].
For closed lead replace kappa by kappa coth(kappa ell). Then u(0)=-a A G(partial_t)[cos(omega t)x]. In the exact exponential Floquet ansatz x=e^(s t) sum_n x_n exp(2in omega t), eliminating all wave coordinates yields
(s+2in omega)^2 x_n = H [ G(s+i(2n-1)omega)(x_(n-1)+x_n) + G(s+i(2n+1)omega)(x_n+x_(n+1)) ],
H=a^2 A^2/(4J).
For fixed finite background and open lead away from threshold, G(i omega+0)=1/(B(E)+ik). Unlike the closed lead, this cannot have a pole at the carrier (real B, k>0). For H->0 and B(E)>0, the real growing solution obeys
s_open = sqrt[2H B(E)/(B(E)^2+k^2)] (1+O(sqrt(H))).
Indeed G(s+/-i omega)=1/(B+/-ik)+O(s) by local analytic continuation of the two branches. At other odd harmonics G is uniformly bounded for small positive s for a fixed finite core (at any coincident bare background pole it vanishes or has a removable singularity; high harmonics G=O(1/|n|)); the n!=0 diagonal (s+2in omega)^2 is invertible with bounded inverse. Neumann elimination gives x_nonzero=O(H)x_0 in l2. The scalar residual is s^2-2H B/(B^2+k^2)+O(Hs+H^2), real for real s by conjugation. Intermediate value at s=(1+/-delta)sqrt(2HB/(B^2+k^2)) for any fixed small delta and analytic expansion near positive root yields the claimed branch. Corresponding forced field in the infinite lead decays in space for s>0; this is a growing transverse mode, not an isolated passive cavity resonance. The sign condition B>0 is essential; no stability inference if B<=0. Fixed k>0 essential; near threshold may fail. Infinite core limit requires independent uniform resolvent bounds and is not claimed. Thus opening an ideal lead removes the finite-lead resonant enhancement in this branch: growth changes from g^(2/3) near deliberately tuned closed degeneracy to g at fixed open geometry, not to unconditional stabilization. Both rates use independently measurable geometric overlap, inertia, carrier amplitude and impedance. This is a generic wave effect not arithmetic-specific.

Physical discriminator: prepare the same dark angular carrier in the same horn, measure small angular displacement growth with a switchable matched outgoing lead or finite reflecting lead whose independently measured hybrid frequency is detuned by the specified amount. Vary A/sqrt(J); compare collapse of s/g^(2/3) closed and s/g open. Record wave energy, aperture angle and radiated flux; account for external friction and deviations from ideal scalar transducer. Frequencies have physical units c/R times dimensionless frequency. No lab, no full moving-wall matching, no claim of RH or unique golden selection.

## Executed certificate
Local container Python/NumPy/SciPy /tmp/ps121.py, exit 0, 24 geometric configurations (3 radial profiles, 2 resolutions, 4 angular widths), 3 normalized strengths, two boundary types: 144 positive-root cases at two harmonic truncations (288 root solves). Numerically checked norm identity with 10001-point trapezoidal integration per geometry. All assertions passed. Max relative discrepancy closed leading prediction .0008384805738066436, open .00011434794646270063. At g=1e-6 maxima .00003888311202815409 and .0000011435131612724803 respectively. N=3 and N=5 roots agreed to reported binary64 precision; not an interval-certified full harmonic convergence bound. Fine cusp golden P=.08368923412298614, normalized slope .833562276314125, B=1.0032970819142384. Fine power golden slope .8565867568396844, fine randomized radial golden .8257111330666405. Closed detuning d=+.5 only; no test of complex quartet negative detuning in this run. Fixed radial/angular modal cutoffs, numerical resolutions, h=1, preparation, seed and lead lengths investigator-selected. One seeded random draw, not ensemble inference. Linear Floquet roots, not nonlinear trajectory or direct energy conservation measurements. Numerical root method is same across controls. Exact norm derived analytically; quadrature independently checks it. No CI/lab replay.

Executed replay (unreachable conditional in G removed for clarity, no change in executed expression; output formatting condensed):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
rng=np.random.default_rng(119)
alphas={'golden':(3-np.sqrt(5))/2,'silver':np.sqrt(2)-1,'rational':1/3,'random':rng.uniform(.2,.42)}
a=rng.uniform(-.08,.08,3);b=np.array([.7,1.3,2.1]);ph=rng.uniform(0,2*np.pi,3)
def core(kind,dx,J=34,M=3):
 L=4.;n=round(L/dx);dx=L/n;x=dx*np.arange(1,n)
 if kind=='cusp':f=np.exp(-x);W=.25
 elif kind=='power':f=(1+x)**-2;W=2/(1+x)**2
 else:
  t=x[:,None]*b+ph;f=np.exp(-x+np.sum(a*(np.sin(t)-np.sin(ph)),axis=1));q1=-1+np.sum(a*b*np.cos(t),axis=1);q2=-np.sum(a*b*b*np.sin(t),axis=1);W=q2/2+q1*q1/4
 p=np.exp(-x)*(x<1);p/=np.linalg.norm(p);out=[]
 for j in range(1,J+1):
  D=2/dx**2+j*j/f**2+W;O=np.full(n-2,-1/dx**2)
  ev,V=eigh_tridiagonal(D,O,select='i',select_range=(0,M-1));out.extend((j,m,e,r) for m,(e,r) in enumerate(zip(ev,V.T@p)))
 return np.array(out).T

def case(C,alpha):
 j,m,e,r=C;i=np.flatnonzero((j==7)&(m==0))[0];E=e[i];w=np.sqrt(E);k=np.sqrt(E-.25);theta=6*np.pi/7
 c=(2/np.pi)*r[i]**2*np.sinc(j[i]*alpha)**2*(j[i]/2)**2
 weights=(2/np.pi)*r*r*np.sinc(j*alpha)**2*np.sin(j*theta/2)**2
 mask=np.arange(len(e))!=i;e=e[mask];v=weights[mask];assert np.sum(v/e)<1
 def B(z):return 1+np.sum(v/(z-e))
 B0=B(E);assert B0>0
 def length(z):
  kk=np.sqrt(z-.25);return (np.pi/2+np.arctan(B(z)/kk))/kk
 ell0=length(E);P=ell0/(2*np.sin(k*ell0)**2)-1/(2*k*np.tan(k*ell0))+np.sum(v/(E-e)**2)
 assert P>0
 xx=np.linspace(0,ell0,10001);norm=np.trapz((np.sin(k*(ell0-xx))/np.sin(k*ell0))**2,xx)+np.sum(v/(E-e)**2)
 assert abs(norm/P-1)<1e-7
 def G(z,ell):
  kap=np.sqrt(z*z+.25+0j);return 1/((kap if ell is None else kap/np.tanh(kap*ell))+1-np.sum(v/(z*z+e)))
 def residual(s,H,ell,N):
  ns=np.arange(-N,N+1);z=s+2j*w*ns;gp=np.array([G(q+1j*w,ell) for q in z]);gm=np.array([G(q-1j*w,ell) for q in z]);mat=np.diag(z*z-H*(gp+gm))+np.diag(-H*gp[:-1],1)+np.diag(-H*gm[1:],-1)
  idx=np.r_[0:N,N+1:2*N+1];rr=mat[N,N]-mat[N,idx]@np.linalg.solve(mat[np.ix_(idx,idx)],mat[idx,N]);assert abs(rr.imag)<1e-8*max(abs(rr.real),1);return rr.real
 results=[]
 for g in [1e-4,1e-5,1e-6]:
  H=g*g*E*E*P/4;ep=g**(2/3);Ec=E*(1+ep);ell=length(Ec)
  assert abs(Ec-E)<.25*np.min(abs(E-e))
  closed=w*ep*.5;opened=np.sqrt(2*H*B0/(B0*B0+k*k))
  for tag,L,pred in [('closed',ell,closed),('open',None,opened)]:
   rr=[]
   for N in [3,5]:
    f=lambda s:residual(s,H,L,N);lo=pred*.5;hi=pred*1.5
    assert f(lo)<0 and f(hi)>0,(tag,g,f(lo),f(hi))
    root=brentq(f,lo,hi,xtol=1e-14);rr.append(root)
   assert abs(rr[0]/rr[1]-1)<1e-7
   err=abs(rr[1]/pred-1);assert err<.08,(tag,g,err)
   results.append((g,tag,rr[1],pred,err,abs(rr[0]/rr[1]-1)))
 return P,np.sqrt(c)/np.sqrt(P),B0,results

maxerr={'closed':0.,'open':0.};maxfine={'closed':0.,'open':0.};maxtrunc=0;count=0
for kind in ['cusp','power','random']:
 for dx in [.02,.01]:
  C=core(kind,dx)
  for name,alpha in alphas.items():
   P,slope,B,rs=case(C,alpha)
   for g,tag,s,pred,err,tr in rs:
    maxerr[tag]=max(maxerr[tag],err);maxtrunc=max(maxtrunc,tr);count+=1
    if g==1e-6:maxfine[tag]=max(maxfine[tag],err)
   print(kind,dx,name,'norm',P,'slope',slope,'B',B,'closed/open',[(g,tag,round(s/p,8)) for g,tag,s,p,_,_ in rs])
print('cases',count,'maxerr',maxerr,'smallest',maxfine,'harmonic truncation',maxtrunc)
~~~

Manager audit: verify norm identity, exact parity-sector linearization, open compliance sign, bounded inverse argument and dimensionless scaling, not just numerical replay. PS119-121 establish generic boundary-dependent mechanical instability, not arithmetic selection. RESUME HERE: retire isolated dark-mode torque as direct arithmetic generator; examine the independently measurable threshold regime where k->0 and B(E)->0 jointly, only if geometric positivity permits without imposing RH or tuning artificial impedance to zero; otherwise investigate independent geometry-dependent causal delay statistics with controls. No further generic detuning sweeps. No notification-level fundamental discovery or decisive falsification of broader hypothesis.
