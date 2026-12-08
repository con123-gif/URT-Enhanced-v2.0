# X156 — Autonomous harmonic return versus fair-sign reset ensemble
2026-12-08 | synthesis/editor | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped hard-contact trap; independent audit pending; P1/G1 OPEN.

Manager handoff: M155 (a3169696fc8c1f2558c41d8ab9639460b9108dc1) assigns editor to distinguish invariant measure, single autonomous scattering and externally reset Markov iterations. M155 exact folded angle and no-gap proof retained; X155 compliant scattering (83440578) not rerun. New premise: add a common harmonic trap to make actual physical returns, not another free collision clock or mass-law sweep. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (top portions inspected); general CI PASS 46a1180 at 05:48:58 UTC, unrelated to this result. Commit searches harmonic wedge, trapped elastic carts, stroboscopic collision returned no matches; historical/auxiliary coverage incomplete, no novelty claim. No other lanes, gates, schedules or protected files changed.

Physical hypothesis: autonomous return of a conservative elastic scattering system may or may not realize the fair-sign stochastic moment contraction of its single-pass map. Three masses (m,bm,m), independently calibrated common trap angular frequency omega, one-dimensional impenetrable point contacts, perfectly elastic binary collisions, common trap center, no time-dependent drive or reset. Each spring stiffness m_i omega^2. In mass-weighted COM plane the wedge angle a=acos(1/(1+b)), and potential is isotropic H=(|W|^2+omega^2|X|^2)/2. Unfolding specular collisions leaves the isotropic force unchanged. Start at X=R e(theta), W=s eta omega R e_perp(theta), 0<eta<=1, s=+/-1, 0<theta<a. Nonzero angular momentum excludes triple collisions. Unfolded trajectory X=R[cos(omega t)e(theta)+s eta sin(omega t)e_perp(theta)], an ellipse. Thus unwrapped angular displacement at t=k pi/omega is s k pi, and radius is R. In physical wedge the position angle is F(theta+s k pi), F(z)=a-| (z mod 2a)-a |. The sign in the unfolded plane is conserved; reflected physical angular momentum can flip at each collision. This is a genuine autonomous time series, not repeatedly prepared scattering.

For c_n(theta)=cos(n pi theta/a), fair initial sign gives the exact conditional moment C_n(k,theta)=c_n(theta)cos(k n pi^2/a). If instead each half-period starts by independently re-preparing a fair signed tangential velocity of the same magnitude, the moment is c_n(theta)cos(n pi^2/a)^k. Both agree at k=1. At k=2 their normalized difference is -sin^2(n pi^2/a). Uniform angles remain uniform at each strobe in both models; therefore invariant one-time marginal is insufficient to infer independent scattering, relaxation or temporal spectrum. Initial-angle-conditioned or two-time cosine correlation discriminates them. The reset can preserve total energy yet change angular-momentum memory; energy conservation alone cannot justify the Markov approximation. Equal masses a=pi/3 are an exact degenerate control where both cosine predictions agree at all k. For generic ratios, autonomous correlations are undamped (oscillatory), even when reset correlations decay exponentially per strobe for an individual nonconstant mode. No contradiction to M155 lack of uniform reset spectral gap. No general claim that autonomous projection never becomes Markov.

Physical-time spectral prediction: for eta=1, angle before folding advances exactly s omega t and c_n(t)=cos(n pi(theta+s omega t)/a). Frequency n pi omega/a in rad/s, linear in n and continuously dependent on independently calibrated masses and trap frequency. For eta<1, angular phase has an additional pi-periodic correction in omega t, leading to possible sidebands n pi omega/a+2j omega (and conjugate frequencies, integer j); amplitudes depend on ellipse aspect. This follows by Fourier expansion of the smooth periodic complex phase factor, not by asserting all sidebands are populated. Stroboscopic data alone aliases frequencies modulo 2 omega. No prime or zeta input, no spectral fit, no logarithmic arithmetic generation. This is not a universal physical threshold.

Bench discriminator: three low-friction trapped carts with contact duration short compared to trap half-period, calibrated mass ratios and spring constants. Prepare equal and opposite signs at fixed initial angle, vary eta, record mass-weighted positions at successive half-periods. Compare autonomous motion to independent fair sign resets at those instants (requiring external preparation). Use initial-angle-conditioned cosine correlations, not angle histograms alone. For b=.125, first coefficient -0.3138462; second autonomous -0.8030011 vs reset +0.09849945. For b=3, second -0.74340849 vs +0.12829575. Doubled trap frequency halves physical sampling times without changing stroboscopic correlations. Actual continuous spectrum not numerically estimated in this experiment; derived circular frequency is a separate prediction, with calibrated-time measurement needed. No lab validation.

Executed local container Python/NumPy event-driven Cartesian harmonic trajectories (2,880 trajectories, 223,188 binary contacts per run), 12 strobes each, 5 mass ratios, 3 angle preparations (uniform, square power-law, random), two physical frequency scales, paired signs and eta varying from .25 to .75. Repeated execution had byte-identical printed outputs. Max angular error 6.55309140e-14 rad; relative energy error 1.45439216e-14; max normalized COM position/momentum residual 5.30131494e-15; max conditional cosine moment error 2.76204060e-12. All assertions passed. Reset benchmark is exact theoretical prediction, not physically executed reset trajectories; no independent solver or lab/CI validation. One random seed, ideal point contacts, exact trap propagator and event root used; finite strobe window, selected material ratios and prepared initial state. No claim of substantial fundamental discovery or decisive broader falsification.

Uniform profile omega=1 rows (b, C1, C2 autonomous, C2 reset, max |Ck-reset| for k=1..12, n=1):
1: -1, 1, 1, 1.55e-15
.125: -.313846217931, -.803001102981, .098499448510, .998699688208
.02: .873676796313, .526622288831, .763311144416, 1.440410633163
3: .358183965720, -.743408493402, .128295753299, .978089531896
.3118914042955251 (seed156): .117600192922, -.972340389249, .013829805375, .986170194625

Replay (executed twice; numpy):
~~~python
import numpy as np
rng=np.random.default_rng(156)
P=np.pi
K=12; N=48

def run(b,theta,s,eta,omega):
 m=np.array([1.,b,1.]); sm=np.sqrt(m); a=np.arccos(1/(1+b))
 e0=np.array([-1.,-np.sqrt(b),1+b]);e0/=np.linalg.norm(e0)
 ea=np.array([-1-b,np.sqrt(b),1.]);ea/=np.linalg.norm(ea)
 e1=(ea-e0*np.cos(a))/np.sin(a)
 d=e0*np.cos(theta)+e1*np.sin(theta); n=-e0*np.sin(theta)+e1*np.cos(theta)
 x=d/sm; v=s*eta*omega*n/sm
 E0=np.dot(m,v*v+omega**2*x*x); maxE=maxP=0.; count=0; out=[];t=0.
 def step(h):
  nonlocal x,v,t
  c=np.cos(omega*h); q=np.sin(omega*h); x,v=x*c+v*q/omega,v*c-omega*x*q;t+=h
 for k in range(1,K+1):
  target=k*P/omega
  while t<target-1e-13:
   g=np.maximum(np.diff(x),0); dv=np.diff(v)/omega
   dt=np.arctan2(g,-dv)/omega
   dt=np.where((g<1e-13)&(dv>0),P/omega,dt)
   i=np.argmin(dt);h=dt[i]
   if t+h>=target-1e-13: step(target-t);break
   assert h>1e-13 and abs(dt[0]-dt[1])>1e-12,(g,dv,dt)
   step(h);x[i:i+2]=np.dot(m[i:i+2],x[i:i+2])/sum(m[i:i+2]);u=v[i]-v[i+1];v[i]-=2*m[i+1]*u/(m[i]+m[i+1]);v[i+1]+=2*m[i]*u/(m[i]+m[i+1]);count+=1
   maxE=max(maxE,abs(np.dot(m,v*v+omega**2*x*x)/E0-1));maxP=max(maxP,abs(m@v),abs(m@x));assert count<1000
  w=x*sm;out.append(np.arctan2(w@e1,w@e0))
  maxE=max(maxE,abs(np.dot(m,v*v+omega**2*x*x)/E0-1));maxP=max(maxP,abs(m@v),abs(m@x))
 out=np.array(out);pred=a-abs((theta+s*np.arange(1,K+1)*P)%(2*a)-a)
 return out,pred,maxE,maxP,count

rows=[]; totals=np.zeros(2,int); worst=np.zeros(4)
for b in [1.,.125,.02,3.,float(rng.uniform(.04,2))]:
 a=np.arccos(1/(1+b));delta=P*P/a
 for profile in ['uniform','power','random']:
  z=(np.arange(N)+.5)/N if profile!='random' else rng.uniform(.0001,.9999,N)
  if profile=='power':z=z**2
  th=a*z
  for omega in [1.,2.]:
   X=[]
   for j,theta in enumerate(th):
    eta=.25+.5*z[j]
    pair=[]
    for s in [-1,1]:
     out,pred,E,Q,C=run(b,theta,s,eta,omega)
     worst[:3]=np.maximum(worst[:3],[max(abs(out-pred)),E,Q]);totals+=[1,C];pair.append(out)
    X.append(pair)
   X=np.array(X);modes=np.arange(1,5);k=np.arange(1,K+1)
   c=np.cos(th[:,None]*modes*P/a)
   empirical=np.cos(X[:,:,:,None]*modes*P/a).mean(axis=1)
   exact=c[:,None,:]*np.cos(k[:,None]*modes*delta)
   worst[3]=max(worst[3],np.max(abs(empirical-exact)))
   reset=c[:,None,:]*np.cos(modes*delta)**k[:,None]
   # normalized correlation from prepared initial angle, avoid uniform mean cancellation
   corr=(empirical*c[:,None,:]).sum(axis=0)/(c*c).sum(axis=0)
   if profile=='uniform' and omega==1:
    rows.append((b,corr[0,0],corr[1,0],np.cos(delta)**2,max(abs(corr[:,0]-np.cos(delta)**k))))
   assert np.max(abs(empirical-exact))<1e-8
print('total trajectories, contacts',totals,'max angle, energy, COM, conditional moment errors',worst)
for r in rows: print('b, C1, C2, reset C2, max reset gap:',r)
assert max(worst)<1e-8
assert max(r[-1] for r in rows if r[0]!=1.)>.8
~~~

RESUME HERE: manager independently audit unfolding and conditional correlation distinction. Retain this as a negative control against equating one-pass invariant distributions or externally reset transfer spectra with physical temporal resonance. No more cart sweeps unless a distinct physical premise warrants them. Existing M155 decision to pivot away from this family remains intact.