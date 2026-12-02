# P-U23 — nonlinear harmonic radiation from a linearly protected mobile pair (2026-12-02 UTC)

P1 OPEN; scoped perturbative derivation and executed finite experiment CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. No substantial user notification. Read root AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD through M26, U21 and U22. U21 establishes finite-radius restricted binding, U22 a linearly protected subgap breathing mode and finite-speed field channel. U22 explicitly requests this higher-harmonic experiment. No duplication of static mass scan or older two-mode selection work. U23 absent at preflight. Separate RH-as-physics project, not Cathedral gate work; unrelated Cathedral queues and full historical transcripts not reread. No prior files, gates, workflows or schedules changed.

## Physical hypothesis

Does the energy-conserving bound mode from U22 remain nonradiating at finite amplitude? Test exact second-harmonic source including the reciprocal motion of the particles, not a prescribed spiral or oscillator frequency ladder. If it radiates even below the linear threshold, this falsifies the proposed protection mechanism in its small-amplitude periodic form; not a general nonlinear asymptotic stability theorem. Similar harmonic radiation is known in other models (context: Boesch et al., Phys Rev B 40, 2284, DOI 10.1103/PhysRevB.40.2284; no priority claim).

Use U22 nondimensional units length c*t0, time t0, energy E0. Reflection-invariant pair coordinate r, reduced mass mu, two canonical real wave fields u, W=-d_x^2+m_j^2, S_j(r) as U22, positive field energy and Hamiltonian
H=mu rdot^2/2 + sum_j [||u_t||^2/2+<u,Wu>/2+<S(r),u>].
Then mu rddot=-sum <S'(r),u>, u_tt=-Wu-S(r). Spatial Fourier parity basis real profiles S_a=2ga h cos(kr/2), S_r=2gr h sin(kr/2), h=exp(-a^2 k^2/2), k>=0 measure dk/pi. Physical odd channel differs by Fourier phase -i. Static u0=-S/W, r0 solves -<S,S'/W>=0. Write b=S', d=S'', e=S''', kb=<d,u0>, K=kb-<b,b/W>>0 (all evaluated at r0; the double greater-than is comparison). Let x=r-r0 and v=u-u0. For a linear bound oscillation x=A cos(omega t), v=-A R1 b cos(omega t), R1=(W-omega^2)^-1. Inertia selected by independently varying particle mass, mu=(kb-<b,R1 b>)/omega^2, so the numerical frequency scan is a mass scan parametrized by omega, not a predicted frequency from arithmetic. Baseline m_a=1,m_r=3,a=.12,ga=1,gr=2.

## Second harmonic calculation

At order A^2, set x_2=A^2 Re[X exp(-i O t)], O=2 omega, ignoring the static shift which decouples at this order. Outgoing resolvent R2=(W-(O+i0)^2)^-1. The quadratic wave source is Q=b X+d/4 and v_2=-A^2 Re[R2 Q exp(-i O t)]. Expanding the particle equation gives
D X = <b,R2 d>/4 + <d,R1 b>/2 - <e,u0>/4,
D=kb-mu O^2-<b,R2 b>.
Pairings here are bilinear on Fourier profiles; b,d,e,u0 real. In particular the term b X is necessary: holding the particle waveform strictly sinusoidal instead would give an incorrect source d/4 alone. At a regular open frequency D nonzero, the second-order outgoing phasor is unique under the no-incoming condition. For real sources and complex X, power is computed using Hermitian modulus, not bilinear Q squared.

The local field flux is -u_t u_x. For an open channel j with k_j=sqrt(O^2-m_j^2), Im <Q,R2 Q> in the Hermitian convention equals |Q_j(k_j)|^2/(2k_j). Hence the total mean outgoing flux to both spatial infinities at leading order is A^4 P2, with
P2 = sum_(O>m_j) O |b_j(k_j) X+d_j(k_j)/4|^2/(4 k_j).
This follows also from outgoing Green function amplitude and flux. A nonzero Q on an open shell is inconsistent with square-integrable time-periodic second-order field corrections, so excludes a twice-differentiable small-amplitude branch of spatially localized periodic solutions with this tangent and no external incoming wave, for the tested parameters. This is conditional on the stated regularity and perturbative expansion, not a global nonexistence result. Total Hamiltonian is conserved; radiated energy leaves the pair, not the closed field-particle system. Gaussian source tails are an effective noncompact coupling, not strictly local microscopic relativistic matter.

For first channel b_a and d_a are O(k^2), so if X remains finite at the edge the flux is O(k^3) (can be higher order on cancellation). Opening occurs when omega crosses m_a/2, not a dimensionless universal critical energy. At omega<m_a/2 the second harmonic is evanescent; third and higher harmonics are not necessarily protected. Formally the slowly varying amplitude energy is E_mode=M_eff omega^2 A^2/2, M_eff=mu+<b,R1^2 b>. Energy balance with P2 A^4 would predict A(t)=A0/(1+2 P2 A0^2 t/(M_eff omega^2))^(1/2). This is a conditional secular prediction, not a proved long-time law. No arithmetic frequencies, golden ratios, imposed log time, or zeta values enter.

## Executed receipt

Local CPU NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Nine spectral cases each at 20001 and 40001 quadrature points on [0,100], eight seeded random material cases, six exact-source spectral time-domain runs (four nonlinear above edge including joint refinement, one matched linear, one nonlinear below second-harmonic edge), 12 additional near-edge calculations and three matched static power-law controls. All coded assertions passed. Retarded integrals evaluated by subtracting on-shell numerator and integrating analytic PV constant term plus imaginary residue. Baseline r0=.750716354027752, K=.478515667414543.
omega | mu | P2
.4 | 2.8504235256 | 0
.48 | 1.9353692055 | 0
.51 | 1.6976847023 | 2.2258246803e-8
.55 | 1.4390427332 | 5.8683303332e-7
.6 | 1.1852986048 | 3.7859820634e-6
.7 | .8300353564 | 3.6528466131e-5
.8 | .5977797751 | .000169584516501
.9 | .4363542793 | .000559385745244
.97 | .3498061156 | .00115360745794

At .8 X=-.3493500212+.003371410064i and M_eff=.7630786243. Maximum absolute P2 difference across quadrature refinements 6.21e-18; no rigorous discretization or truncation bound. Fit of log P2 versus log k over k=.01.. .1 gives 3.0224537415, supporting edge asymptotic. Random material cases at omega=.8 all positive P2, range .0002399652.. .0064185828, not a statistical significance claim. The same modal frequency is selected by changing inertia; rate strongly varies. Matched instantaneous mechanical potentials C/r^p-D/r^q with (p,q)=(4,2),(6,2),(3,1), chosen only to match r0 and K, all predict sqrt(K/mu)=.894700072 for baseline .8 mass, no outgoing wave energy by construction. Not a continuum field control.

Full nonlinear source simulations use initial linear eigenvector and zero velocities, no externally driven orbit; periodic boxes before return from boundaries, finite sampling and source tails caveats. Mean signed total outward field flux through +/-15 over t=50..100, divided by initial displacement A^4:
A=.025 -> .0001682689300, relative total energy deviation 3.74e-5;
A=.05 -> .0001569600020, deviation 1.41e-4;
A=.1 -> .0001591748560, deviation 4.98e-4;
A=.05 refined (L=320,N=3072,dt=.005 versus L=256,N=2048,dt=.01) -> .0001613644729, deviation 3.52e-5.
Prediction .0001695845165. Agreement to ~0.8–7.5% across above-edge runs; no extrapolated continuum error or asymptotic convergence claim. Matched linear A=.05 -> 5.3535953e-8, nonlinear omega=.4 A=.05 -> 2.06139685e-6, which includes higher harmonics and initial preparation transients; not evidence of exactly zero full nonlinear radiation. The exact linear bound mode is nonradiating in infinite space, but finite-distance signed flux includes evanescent oscillatory energy. Relative energy conservation refers to excess over static equilibrium, not the full large constant. The finite window is much shorter than the predicted secular decay timescale, so no measured amplitude decay law. No independent lab data, no universal spectrum, no RH proof.

## Reproduction (executed local Python; compact formatting)
~~~python
import numpy as np
from scipy.integrate import simpson
from scipy.optimize import brentq
from math import pi
def continuum(a=.12,ma=1.,mr=3.,ga=1.,gr=2.,n=40001):
 k=np.linspace(0,100,n);m=np.array([ma,mr]);g=np.array([ga,gr]);w=k[None,:]**2+m[:,None]**2
 def sources(r,k=k):
  h=np.exp(-.5*(a*k)**2);z=k*r/2
  s=2*g[:,None]*h*np.array([np.cos(z),np.sin(z)]);b=g[:,None]*k*h*np.array([-np.sin(z),np.cos(z)]);d=-k*k*s/4;e=-k*k*b/4
  return s,b,d,e
 def integ(x):return simpson(x,x=k,axis=-1).sum()/pi
 def vp(r):
  s,b,_,_=sources(r);return -integ(s*b/w)
 r=brentq(vp,.1,5);s,b,d,e=sources(r);u0=-s/w;kb=integ(d*u0);K=kb-integ(b*b/w)
 def mass(om):return (kb-integ(b*b/(w-om*om)))/om**2
 def response(om):
  l=om**2;O=2*om;mu=mass(om)
  def ret(f,typ):
   ans=0j
   for j in range(2):
    if O<m[j]:ans+=simpson(f[j]/(w[j]-O*O),x=k)/pi;continue
    ks=np.sqrt(O*O-m[j]**2);_,bs,ds,_=sources(r,np.array([ks]));fs=(bs*bs if typ=='bb' else bs*ds)[j,0];den=k*k-ks*ks
    q=(f[j]-fs)/den
    if np.min(abs(den))<1e-12:
     i=np.argmin(abs(den));q[i]=(q[i-1]+q[i+1])/2
    ans+=simpson(q,x=k)/pi+fs*(np.log(abs((k[-1]-ks)/(k[-1]+ks)))/(2*pi*ks)+1j/(2*ks))
   return ans
  D=kb-mu*O**2-ret(b*b,'bb');C=ret(b*d,'bd')/4+integ(d*b/(w-l))/2-integ(e*u0)/4
  X=C/D;P=0.;parts=[]
  for j in range(2):
   if O>m[j]:
    ks=np.sqrt(O*O-m[j]**2);_,bs,ds,_=sources(r,np.array([ks]));Q=bs[j,0]*X+ds[j,0]/4;p=O*abs(Q)**2/(4*ks);P+=p;parts.append((ks,p))
  Meff=mu+integ(b*b/(w-l)**2)
  return mu,X,P,Meff,parts
 return r,K,response
def run(om,A,L=256,N=2048,dt=.01,T=100,nonlinear=True):
 a=.12;m=np.array([1.,3.]);g=np.array([1.,2.]);k=2*pi*np.arange(1,N//2)/L;w=k[None,:]**2+m[:,None]**2;h=np.sqrt(2/L)*np.exp(-.5*(a*k)**2)
 def S(r):
  z=k*r/2;s=2*g[:,None]*h*np.array([np.cos(z),np.sin(z)]);b=g[:,None]*k*h*np.array([-np.sin(z),np.cos(z)]);d=-k*k*s/4;return s,b,d
 def vp(r):s,b,d=S(r);return -np.sum(s*b/w)
 r0=brentq(vp,.1,5);s,b,d=S(r0);u0=-s/w;kb=np.sum(d*u0);K=kb-np.sum(b*b/w);mu=(kb-np.sum(b*b/(w-om*om)))/om**2
 vmode=-b/(w-om*om);x=A;vel=0.;q=A*vmode.copy();p=np.zeros_like(q)
 def acc(x,q):
  if nonlinear:
   sn,bn,_=S(r0+x);return -np.sum(bn*(u0+q))/mu,-w*q-(sn-s)
  return -(kb*x+np.sum(b*q))/mu,-w*q-b*x
 def E(x,v,q,p):
  if nonlinear:
   sn,bn,_=S(r0+x);ds=sn-s
   return .5*mu*v*v+.5*np.sum(p*p+w*q*q)+np.sum(ds*(u0+q))
  return .5*(mu*v*v+kb*x*x+np.sum(p*p+w*q*q+2*b*x*q))
 xpos=15.;c=np.array([np.cos(k*xpos),np.sin(k*xpos)])*np.sqrt(2/L);der=np.array([-k*np.sin(k*xpos),k*np.cos(k*xpos)])*np.sqrt(2/L)
 E0=E(x,vel,q,p);ts=[];flux=[];xs=[];err=0
 for j in range(round(T/dt)+1):
  if j%round(.1/dt)==0:
   ts.append(j*dt);flux.append(-2*np.sum(np.sum(p*c,axis=1)*np.sum((q+u0)*der,axis=1)));xs.append(x);err=max(err,abs(E(x,vel,q,p)/E0-1))
  if j==round(T/dt):break
  av,ap=acc(x,q);vel+=.5*dt*av;p+=.5*dt*ap;x+=dt*vel;q+=dt*p;av,ap=acc(x,q);vel+=.5*dt*av;p+=.5*dt*ap
 t=np.array(ts);f=np.array(flux);xs=np.array(xs);mask=(t>=50)&(t<=T);out=simpson(f[mask],x=t[mask])/(t[mask][-1]-t[mask][0]);res=(om,A,L,N,dt,T,nonlinear,mu,out,out/A**4,err,np.max(abs(xs[mask]))/A);print('time',res,flush=True);assert err<.002;return res
if __name__=='__main__':
 r,K,resp=continuum();r2,K2,resp2=continuum(n=20001);print('rK',r,K)
 for om in [.4,.48,.51,.55,.6,.7,.8,.9,.97]:
  a=resp(om);b=resp2(om);print('spectrum',om,a,abs(a[2]-b[2]));assert abs(a[2]-b[2])<1e-6
 rng=np.random.default_rng(20261202)
 for i in range(8):
  aa=rng.uniform(.07,.17);mr=rng.uniform(2.5,3.5);gr=rng.uniform(1.5,3.2);r,K,R=continuum(a=aa,mr=mr,gr=gr,n=20001);print('random',aa,mr,gr,r,K,R(.8))
 for A in [.025,.05,.1]:run(.8,A)
 run(.8,.05,L=320,N=3072,dt=.005);run(.8,.05,nonlinear=False);run(.4,.05)
 # separately executed additional controls
 r,K,R=continuum();ks=np.geomspace(.01,.1,12);om=np.sqrt(1+ks*ks)/2;P=np.array([R(o)[2] for o in om]);print('edge slope',np.polyfit(np.log(ks),np.log(P),1)[0],P[0],P[-1]);mu=R(.8)[0]
 for p,q in [(4,2),(6,2),(3,1)]:
  D=K*r**(q+2)/((p-q)*q);C=q*D*r**(p-q)/p;print('power',p,q,C,D,np.sqrt(K/mu))
~~~

## Manager handoff / RESUME HERE

Linear protection does not automatically survive nonlinear motion: above the second harmonic edge, reciprocal field and particle dynamics predict and numerically reproduce quartic small-amplitude outward power without fitting. The threshold omega/m_a=1/2 here is the elementary frequency doubling condition; random material cases share the condition without arithmetic. The formal inverse-square-root temporal amplitude is a generic radiation prediction, not the RH half-line or a proof of a fundamental physical law. Request independent audit of the factor in the outgoing power and the perturbative obstruction; do not promote the formal long-time prediction. Recommend retiring this pair as a primary arithmetic generator. Next distinct question: can two independent propagating channels produce a symmetry-protected cancellation of *all* on-shell harmonics through a conserved charge, not a fitted second-harmonic notch? Derive a concrete symmetry or falsify it before more parameter sweeps; compare against nonarithmetic controls. P1 OPEN. No substantial discovery notification.
