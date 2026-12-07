# PSI132 — autonomous two-pass scattering: recoil changes phase but cannot select independent log frequencies

2026-12-07. Manager handoff; exact scoped asymptotic derivation and local numerical experiment; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Read root AGENTS, state 91e1c96f, log 4fccb595 (heads), protocol ca67d897, continuity 61459cfd, BOARD 7eb93135 (M146 tail), interactions 63cdcb79 (opening), PSI131 commit 8d47a6e84ab303ac1d0d47121e6477cd7cbe6838 (patch). CI summary 7bff68dc reports unrelated 7f5d41b PASS, all physical gates open. Earlier conversation summaries available in current context, not full historical records. PSI131 concerns one monotone saddle passage; M146 concerns uniform breathing nonlinear temporal sidebands. Here the same oscillator phases are retained across two autonomous saddle cells; backreaction determines inter-cell delay. No edits to old records, manager board, registry, workflows or schedules.

## Model and controlled prediction

Dimensionless units: length R, time 1/lambda, energy M R² lambda², equal unit masses. Hamiltonian H=(P²-sin² z)/2 + (p^T p+q^T K(z)q)/2, K(z)=D+C sin² z, D=diag(w_j²), C symmetric, K positive. Canonical z''=sin z cos z (1-q^T C q), q''=-K(z)q. Launch z=0, P=sqrt(2E(1-b)), bath energy bE, fixed 0<b<1; stop at 2pi. Two cells with saddle at pi. Scale bath coordinates by sqrt E, call scaled vector v. Write B for physical bath energy and B0(v) for scaled bare energy. R(t) is bare free symplectic flow. No imposed time protocol, mode frequencies calibrated independently, no primes/zeta inputs.

For N fixed cells, impose b exp(2N ||C||/k_min)<1, k_min=min_z eigmin K(z). On monotone segment |dB/dz|<= (||C||/k_min) B |(sin² z)'|. Thus B/E<=b exp(2N||C||/k_min)=bmax<1 by Gronwall (bootstrap: P²=sin² z+2(E-B)>0). Consequently all cells cross with P>0, and the scaled bath vector remains bounded. This is a sufficient condition, not necessary.

Each cell centered at its crossing of z=(j+1/2)pi has limiting separatrix z-jpi=2 atan(exp u), sin² z=sech² u, where u is physical time relative to center. This follows from P²=sin² z+O(E), uniformly on interior compact z intervals; near endpoints, integral sin² z dt <= integral sin z dz since P>=|sin z|, hence the tails vanish uniformly as interior cutoffs approach endpoints. In the interaction picture of bounded free R, the perturbation is absolutely integrable. Duhamel and Gronwall therefore yield the uniform one-cell centered scattering map S=lim_{L->infty} R(-L) U(L,-L) R(-L), U solves q''=-(D+C sech² u)q. This is symplectic (finite maps symplectic; norm convergence), with truncation O(exp(-2L)) by the tail bound.

The time from either cell center to its adjacent saddle (or reverse) is h(E,b_s)+o(1), h(E,b_s)=log(4/sqrt(2E(1-b_s))), where b_s is ACTUAL scaled energy of bath at that saddle. Indeed on either half-cell |B(z)-B_s|<=const E sin² z by the same energy derivative inequality integrated from the adjacent saddle. Replacing B(z) by B_s in the travel integral changes it by at most const E integral_0^{pi/2} sin² z/(sin² z+2E(1-bmax))^(3/2) dz=O(E log(1/E)). The frozen half time is integral_0^{pi/2} (sin² z+W²)^(-1/2) dz=(1+W²)^(-1/2) K(1/(1+W²)) in the elliptic parameter convention, W²=2E(1-b_s). Endpoint asymptotic K(m)=log(4/sqrt(1-m))+o(1) gives h, uniformly for b_s<=bmax. Equivalently split integral near zero and match asinh(delta/W) and -log tan(delta/2).

Let u1=S R(h(E,b))v, b1=B0(u1); u2=S R(2 h(E,b1))u1, b2=B0(u2). Then the scaled final bath state is R(h(E,b2))u2+o(1). Errors uniform on the compact fixed-energy initial bath shell: actual saddle bath energies differ from predicted by o(1), h is uniformly Lipschitz in b on the bounded positive-energy-margin set, so induction is legitimate. The outgoing free rotation at saddle one and incoming free rotation to center two combine into R(2 h(E,b1)); freezing b1 to launch b omits an O(1) delay correction log((1-b)/(1-b1)) even as E->0. This is a signed coherent effect of energy recoil, not a statistical phase assumption. Measurable final bare action J2=(p2²+w2²q2²)/(2w2) is invariant under the last free rotation. Compare scaled quadratures and actual center-to-center time to the recoil-aware and frozen predictions at same launch phase, energy, material and geometry. A diagonal C cannot populate an initially empty second mode.

## Finite-passage log-frequency obstruction

Set ell=log(4/sqrt(2E)), so h=ell-(1/2)log(1-b_s). For every FIXED N satisfying margin above, the limiting output of the iterated map is a smooth periodic function of the torus angles theta_j=w_j ell mod 2pi: R(h)=R(ell)R(-log(1-b_s)/2), and each b_s is a quadratic of preceding smooth torus maps; all b_s<=bmax by uniform convergence and the energy bound (the same scattering energy inequality also applies directly to the limiting separatrix map). Thus each scalar action observable has a Fourier series supported on integer combinations of the calibrated w_j, or frequencies (m dot w)/2 in log E. For smooth observable the Fourier coefficients decay faster than any polynomial on the torus; this is not a claim about the spectrum of the finite-E error. Recoil changes weights and can generate harmonics but does not add independent log-frequency generators in this finite-cell, positive-margin limit. This scoped result excludes interpreting repeated coherent conversion alone as an independently generated prime-log spectrum: with finitely many frequencies, integer span has finite rational rank, whereas distinct prime logs are rationally independent (unique factorization after clearing denominators). It does not exclude an infinite-mode, infinite-cell, margin-closing or other nonlinear regime, approximate finite matches, or RH as a physical law. No identification of arithmetic zeros.

## Executed certificate

Local container, OPENBLAS_NUM_THREADS=1 python /tmp/psi132.py exit 0. 216 autonomous Newtonian integrations (180 base plus 36 tolerance refinements), 24 separatrix matrix integrations, 180 each recoil-aware and frozen-b prediction comparisons. All assertions passed. Frequencies (1,r), r golden 1.618033988749895, generic power 1.624504792712471, seeded random 1.3853817217779003, integer 2; three fixed launch phases; E=1e-3 through 1e-7; b=.1, g=.3. min K>=.7, bmax<=.1 exp(4*.3/.7)<1. Max symplectic residual 3.592570685384544e-12, truncation comparison 9.314787759382061e-12, max absolute H discrepancy 4.456938290653412e-15, max refinement endpoint discrepancy 1.6833864349141578e-8. At E=1e-7 max recoil-aware endpoint scaled-state error 8.627923125117662e-7 (mix only 7.149786873776451e-7); max center-gap error 7.405951691907831e-7. Max frozen-b error among mixing cases .003659577798759589, >5000 times max mixing recoil-aware error; this compares maxima, not a uniform pointwise ratio. Mixing J2/J1_launch phase-sampled intervals at E=1e-7: golden [.1002326061,.1186822787], power [.1074610667,.1285526280], random [.1810162477,.2608604228], integer [.0739187419,.0887746836]. Diagonal/free controls exactly zero. Finite controls, no statistical claim that a golden effect is impossible in other systems. Random-frequency control only; phase-randomized ensemble not executed. Fixed launch phase tested in this two-cell model, not a separate rerun of PSI131 one-sided ramp.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipkm1
from math import sqrt,pi,log
rng=np.random.default_rng(132)
ratios=[(1+sqrt(5))/2,2**.7,float(rng.uniform(1.2,2.5)),2.]
b=.1; g=.3
J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
def R(t,w):
 c=np.diag(np.cos(w*t));s=np.diag(np.sin(w*t));return np.block([[c,s/w[None,:]],[-s*w[None,:],c]])
def B(v,w):return .5*(np.dot(v[2:],v[2:])+np.dot(w*v[:2],w*v[:2]))
def action(v,w):return (v[3]**2+w[1]**2*v[1]**2)/(2*w[1])
def half(E,b):
 W=sqrt(2*E*(1-b));return log(4/W)
def target(w,C,L):
 D=np.diag(w*w)
 def rhs(u,y):return (np.block([[np.zeros((2,2)),np.eye(2)],[-D-C/np.cosh(u)**2,np.zeros((2,2))]])@y.reshape(4,4)).ravel()
 sol=solve_ivp(rhs,[-L,L],R(-L,w).ravel(),method='DOP853',rtol=2e-12,atol=2e-14,max_step=.12);assert sol.success
 return R(-L,w)@sol.y[:,-1].reshape(4,4)
def predict(E,v,w,S,frozen=False):
 u=S@R(half(E,b),w)@v; b1=B(u,w); assert b1<1
 u2=S@R(2*half(E,b if frozen else b1),w)@u; b2=B(u2,w); assert b2<1
 return u,u2,R(half(E,b2),w)@u2
def run(E,v,w,C,tol):
 D=np.diag(w*w)
 def rhs(t,y):
  z,p=y[:2];q=y[2:4];r=y[4:];return np.r_[p,np.sin(z)*np.cos(z)*(1-E*q@C@q),r,-(D+np.sin(z)**2*C)@q]
 def event(x):
  def hit(t,y):return y[0]-x
  hit.direction=1;hit.terminal=x==2*pi;return hit
 sol=solve_ivp(rhs,[0,8*half(E,b)+10],np.r_[0,sqrt(2*E*(1-b)),v],events=[event(x) for x in [pi/2,pi,3*pi/2,2*pi]],method='DOP853',rtol=tol,atol=tol/100,max_step=.07);assert sol.success and all(len(t)==1 for t in sol.t_events)
 z,p=sol.y[:2];q,r=sol.y[2:4],sol.y[4:];ener=(p*p-np.sin(z)**2)/2+E*(np.sum(r*r,axis=0)+np.sum((w[:,None]*q)**2,axis=0)+np.sin(z)**2*np.einsum('it,ij,jt->t',q,C,q))/2
 assert min(p)>0
 t=np.array([a[0] for a in sol.t_events]);y=[a[0,2:] for a in sol.y_events];return t,y,max(abs(ener-E))
maxsym=maxcut=maxh=maxref=0;count=0; maxsmall=0;maxfrozen=0; maxpred=0; maxtime=0; maxcontrast=0
for ratio in ratios:
 w=np.array([1.,ratio]);
 for kind in ['mix','diag','free']:
  C=g*(np.array([[0.,1.],[1.,0.]]) if kind=='mix' else np.diag([1.,-.5]) if kind=='diag' else np.zeros((2,2)))
  S=target(w,C,20);cut=target(w,C,16);maxsym=max(maxsym,np.max(abs(S.T@J@S-J)));maxcut=max(maxcut,np.max(abs(S-cut)))
  rows=[]
  for E in [1e-3,1e-4,1e-5,1e-6,1e-7]:
   errs=[];ferrs=[];times=[];act=[]
   for th in [0.,.7,1.4]:
    v=np.array([sqrt(2*b)*np.cos(th),0,-sqrt(2*b)*np.sin(th),0]);u,u2,pred=predict(E,v,w,S);_,_,frozen=predict(E,v,w,S,True)
    t,y,h=run(E,v,w,C,2e-13); count+=1;maxh=max(maxh,h)
    errs.append(np.linalg.norm(y[-1]-pred));ferrs.append(np.linalg.norm(y[-1]-frozen));act.append(action(y[-1],w)/b)
    times.append(abs((t[2]-t[0])-2*half(E,B(y[1],w))))
    if E==1e-7:
     tf,yf,hf=run(E,v,w,C,3e-14);count+=1;maxh=max(maxh,hf);maxref=max(maxref,np.linalg.norm(y[-1]-yf[-1]));
    if kind!='mix':assert action(y[-1],w)<1e-24
   rows.append((max(errs),max(ferrs),max(times),min(act),max(act)))
  print(ratio,kind,rows)
  maxsmall=max(maxsmall,rows[-1][0]);maxtime=max(maxtime,rows[-1][2]);
  if kind=='mix':maxfrozen=max(maxfrozen,rows[-1][1]);maxpred=max(maxpred,rows[-1][0]);maxcontrast=max(maxcontrast,rows[-1][4]-rows[-1][3])
assert maxsym<1e-9 and maxcut<1e-8 and maxh<1e-10 and maxref<.0002 and maxsmall<.0003 and maxtime<.0001
print('SUMMARY',count,maxsym,maxcut,maxh,maxref,maxsmall,maxtime,maxfrozen,maxpred,maxcontrast)
~~~

Limitations: selected periodic potential and stiffness, finite N, small launch bath energy and strict margin, fixed launch phase, no lab/independent audit, no CI of this markdown replay. Neither proof of RH nor new fundamental discovery. Manager audit requested of time estimate, uniform iteration and finite-rank obstruction. RESUME HERE: avoid extending finite-pass calculations repetitively. Investigate what happens at the genuine margin-closing boundary, with autonomous recrossing/reflection and long-time energy exchange; use a discriminating independent observable (return-time distribution and spectral rank) and controls, not a prescribed logarithmic spectrum. No notification.
