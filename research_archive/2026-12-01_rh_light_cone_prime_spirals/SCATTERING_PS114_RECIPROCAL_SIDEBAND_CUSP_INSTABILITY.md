# PS114 — reciprocal cusp radiation can amplify a geometric displacement
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified surrogate, broad P1/G1 open. Manager audit requested. No notification-level discovery. Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, manager BOARD and PS113 fetched. Separate folder AGENTS absent (404). CI summary dd3d77d1 reports PASS on earlier 2495d92; no CI claim for this work. Prior PS113 a958d5f934376043026367aa6d2df7b6b1718c55: prescribed junction dark-mode lifetime versus ground-mode force, not autonomous force. Recovered Nov30–Dec2 discussions on echo, threshold, passive all-pass counterexample, geometry twist and detector dependence; P-G84 (Dec5, conversation summary) already reports upper/lower sideband density instability in another model. Thus sideband mechanism NOT novel; present explicit cusp impedance sign boundary and autonomous finite-lead check are model-specific extension, not independent fundamental discovery. Full transcripts and raw historical receipts not recovered. Established optomechanical analogy: https://physics.aps.org/articles/v2/40 and https://doi.org/10.1103/PhysRevX.12.021062 (sideband imbalance). No priority claim.

## Autonomous action and physical prediction
Use curvature and wave speed units R=c_wave=1, m=1/2. Real displacement x with mass M>0 and bare frequency O>0; complex core oscillator q of frequency w>O; massive half-line complex field v(y,t), y>=0. Positive boundary spring stiffness C>0 and real coupling g. Lagrangian:
L=M/2 (xdot^2-O^2 x^2)+1/2(|qdot|^2-w^2|q|^2)+1/2 int_0^infty (|v_t|^2-|v_y|^2-m^2|v|^2)dy - C/2 |g x q-v(0)|^2.
The displacement is a fixed-domain movable coupling surrogate (linearized nodal overlap), not full moving metric. The bare spring, coupling, core oscillator and preparation are investigator-selected. Scale frequencies by c_wave/R and impedance C by 1/R if dimensional coordinates restored; normalization absorbs the dimensions of x,q,v into g,M. E is the corresponding sum of positive kinetic and potential terms, exact for closed system; total U(1) charge -Im(q* qdot+int v* v_t) conserved (flux at infinity included). No external pump. At x=v=0, q=A exp(-i w t) is exact periodic dark-state solution. Linearize in displacement: q perturbations decouple at first order; define epsilon=g^2 |A|^2/M. Boundary condition v_y(0)=C(v(0)-g x q), reciprocal mechanical force -C g Re(q*(g x q-v(0))). Lead wave equation v_tt=v_yy-m^2 v.
For complex Laplace exponent z with Re z>0, lead decaying solution for sidebands has lambda_±=sqrt(m^2+(z±iw)^2), Re lambda>0; v(0)=C/(C+lambda) gxq for corresponding harmonic. Analytically continue locally to outgoing sheets near z=iO, away from branch points. With K(lambda)=C lambda/(C+lambda), characteristic determinant
D(z)=z^2+O^2+epsilon/2 [K(lambda_-)+K(lambda_+)].
This follows by including both q and its conjugate in the real force. The mechanical perturbation exponent z=iO+ i epsilon H(iO)/(2O)+O(epsilon^2) by the implicit function theorem, H=average of K. For positive physical frequency nu>m set k(nu)=sqrt(nu^2-m^2), B(nu)=C^2 k/(C^2+k^2), and B=0 below threshold. On the outgoing boundary K(-ik) has Im=-B, K(ik) has Im=+B. Hence
Re z = epsilon [B(w-O)-B(w+O)]/(4O)+O(epsilon^2).
The unstable branch with Re z>0 is a genuine growing linear perturbation with decaying spatial field on physical sheet; negative rate is a continued resonance and not a uniform all-time decay law. Positive total energy does not forbid this excited-orbit instability; core loses energy and charge at quadratic order, and finite initial energy bounds eventual growth. For w-O<m<w+O only upper sideband propagates and damping sign is negative. When both propagate,
sign(Re z to first order)=sign(k(w-O)k(w+O)-C^2).
The exact leading-order sign boundary is wcrit^2=m^2+O^2+sqrt(C^4+4m^2 O^2), above m+O. For w+O<m no leading radiation damping; thresholds and equality require higher-order analysis. Static frozen spring stiffness is nonnegative, but radiation may reinforce displacement instead of restoring it. A physical test would prepare a compact circular mode, introduce a small displacement, measure the two radiated sidebands and compare log displacement envelope growth with the sign boundary while changing C; no prime inputs. Measure total energy including lead, and distinguish resonance from branch tail. Positive charge flux for a monochromatic propagating lead wave is k|v(0)|^2, proportional to B(nu)|gxq|^2, so the sideband imbalance is directly accessible. Same cusp threshold admits either sign; no universal stabilization or arithmetic selection.

## Executed certificate
Local Python, mpmath 45 digits, NumPy, SciPy. Six C values (baseline .5, two power-law variations, three randomized controls seed114), four w values .58,.70,1.30,1.80, O=.15 and three epsilon values 1e-4,1e-5,1e-6. 72 complex roots; all signs agree, max residual 1.967155e-48; at smallest epsilon maximum relative discrepancy in rate coefficient 4.648710e-5. Baseline predicted coefficients respectively -.415871838,-.080812196,+.056549337,+.034120115. All assertions passed.
Autonomous finite-difference Hamiltonian with velocity Verlet, lead length 260, final time 220 (no round trip at continuum wave speed), endpoint quadrature dx/2, A=1, initial x=.001, qdot=-iw, no initial lead field. Four final runs: (w,dx,g, measured rate, continuum pole rate, max sampled relative E discrepancy, max Q discrepancy):
(.58,.2,.2,-.0146699871,-.0147184672,2.2053e-8,4.9960e-15)
(.58,.1,.2,-.0147337371,-.0147184672,1.3579e-9,1.4544e-14)
(1.3,.2,.32,.00563748855,.00571899447,5.5830e-7,1.0769e-14)
(1.3,.1,.32,.00569776943,.00571899447,3.4854e-8,1.0436e-14).
Finest grid errors in fitted rate ~0.104% and 0.371% respectively. Fit log absolute displacement peaks after t=60; finite-window diagnostics not certified bounds. An earlier exploratory w=.7,g=.32 run at both resolutions showed damping ~-.00654 but root search found -.03337; continuation found another resonance -.01405 near a threshold, so single-pole comparison failed. Do not discard this evidence: the near-threshold transient is not captured by a single exponential; root sheet choice and branch continuum matter. Final damped time example was chosen farther from lower-sideband threshold, not a universal convergence claim. Code below reproduces final runs and optionally the exploratory run. Physical model and all controls selected by investigator, no fitted constants to zeta. Full hyperbolic moving geometry, nonlinear late evolution, independent audit and laboratory measurement remain outstanding.

~~~python
import numpy as np
import mpmath as mp
mp.mp.dps=45
m=mp.mpf('.5'); O=mp.mpf('.15')
def k(w): return mp.sqrt(w*w-m*m) if w>m else mp.mpf(0)
def B(w,c):
 t=k(w);return c*c*t/(c*c+t*t)
def H(z,w,c):
 def lam(s,sgn):
  v=mp.sqrt(m*m+s*s)
  if abs(s.imag)>m and sgn*v.imag<0: v=-v
  return v
 a=lam(z-1j*w,-1);b=lam(z+1j*w,1)
 return c/2*(a/(c+a)+b/(c+b))
rng=np.random.default_rng(114)
cs=[.5,.5*2**.25,.5*3**.25,*rng.uniform(.35,.85,3)]
err=mp.mpf(0); res=mp.mpf(0); n=0; rows=[]
for c0 in cs:
 c=mp.mpf(str(c0))
 for w in map(mp.mpf,['.58','.70','1.30','1.80']):
  pred=(B(w-O,c)-B(w+O,c))/(4*O)
  if w-O>m: assert mp.sign(pred)==mp.sign(k(w-O)*k(w+O)-c*c)
  for e in map(mp.mpf,['.0001','.00001','.000001']):
   z0=1j*O+1j*e*H(1j*O,w,c)/(2*O)
   f=lambda z:z*z+O*O+e*H(z,w,c)
   z=mp.findroot(f,(z0,z0+e*mp.mpf('.0001')),tol=mp.mpf('1e-40'))
   assert mp.sign(z.real)==mp.sign(pred)
   res=max(res,abs(f(z)));n+=1
   if e==mp.mpf('.000001'):
    err=max(err,abs(z.real/e-pred)/abs(pred)); rows.append((float(c),float(w),float(pred),float(z.real/e)))
print('roots',n,'max relative error',float(err),'max residual',float(res));print('rows:',rows)
assert err<.002 and res<mp.mpf('1e-35')
from scipy.signal import find_peaks
def time_run(w,dx,g=.32,c=.5,T=220):
 dt=dx/4; N=int(260/dx); steps=int(T/dt); v=np.zeros(N,dtype=complex); p=v.copy(); q=1+0j; b=-1j*w; x=.001; y=0.;mass=np.full(N,dx);mass[0]=dx/2
 def force(x,q,v):
  r=g*x*q-v[0]; F=np.empty_like(v);F[0]=(v[1]-v[0])/dx+c*r;F[1:-1]=(v[2:]-2*v[1:-1]+v[:-2])/dx;F[-1]=(v[-2]-2*v[-1])/dx;F-=.25*mass*v
  return -.15**2*x-c*g*np.real(np.conj(q)*r),-w*w*q-c*g*x*r,F/mass
 def energy(x,y,q,b,v,p):
  return .5*(y*y+.15**2*x*x+abs(b)**2+w*w*abs(q)**2+np.sum(mass*(abs(p)**2+.25*abs(v)**2))+ (np.sum(abs(np.diff(v))**2)+abs(v[-1])**2)/dx+c*abs(g*x*q-v[0])**2)
 def charge(q,b,v,p):return -np.imag(np.conj(q)*b+np.sum(mass*np.conj(v)*p))
 E=energy(x,y,q,b,v,p);Q=charge(q,b,v,p);ee=qq=0;xs=[];ts=[];a,d,f=force(x,q,v)
 for i in range(steps):
  y+=dt*a/2;b+=dt*d/2;p+=dt*f/2;x+=dt*y;q+=dt*b;v+=dt*p;a,d,f=force(x,q,v);y+=dt*a/2;b+=dt*d/2;p+=dt*f/2
  if i%10==0:
   xs.append(x);ts.append((i+1)*dt);ee=max(ee,abs(energy(x,y,q,b,v,p)/E-1));qq=max(qq,abs(charge(q,b,v,p)/Q-1))
 ts=np.array(ts);xs=np.array(xs);ix=find_peaks(abs(xs))[0];ix=ix[ts[ix]>60];rate=np.polyfit(ts[ix],np.log(abs(xs[ix])),1)[0]
 z=mp.findroot(lambda z:z*z+O*O+mp.mpf(str(g*g))*H(z,mp.mpf(str(w)),mp.mpf(str(c))),(.001+1j*.16,.002+1j*.17));assert np.sign(rate)==np.sign(float(z.real));assert ee<.0001 and qq<1e-11
 return rate,float(z.real),ee,qq
for w in [.58,1.3]:
 for dx in [.2,.1]: print('time',w,dx,time_run(w,dx,g=.2 if w<1 else .32))
# exploratory discrepancy: for dx in [.2,.1]: print(time_run(.7,dx))
~~~

Manager audit: reconcile P-G84 overlap; verify reciprocal sign and physical sheet, finite lead energy and charge, crossover, and distinction between damping pole and branch transient. RESUME HERE: examine the cusp branch-cut contribution to the mechanical Green function and predict detector-independent vs preparation-dependent tail in this autonomous model, then compare full hyperbolic receiver; do not claim all-time decay from a pole. Old files, board and schedules unchanged.
