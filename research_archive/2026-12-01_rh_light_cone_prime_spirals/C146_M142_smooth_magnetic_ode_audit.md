# C146 — independent M142 smooth magnetic strip ODE audit (2026-12-07)

Manager handoff: BOARD.md M142, branch newtons-cathedral, preflight head 18444c5f176d04b5e2675c68753034b2b0c5c5d9. Root AGENTS and latest board read. C145 audited M141; this is a different direct time-domain experiment requested by M142. No changes to previous work, gates, schedule, or manager-owned board. Historical archive directory listing capped at 1000 entries; not a complete novelty search. Status: executed local computational certificate, scoped ordinary magnetic dynamics; independent CI/lab replay pending. No prime/zeta inputs.

Physical hypothesis: a smooth periodic local magnetic field can switch off x winding at constant kinetic energy, without implying return to the same point or generating arithmetic modes. Use a unit torus in x, unwrapped y, dimensionless unit charge/mass and initial speed. Choose a C1 potential A with support [a,a+w], a=.17,w=.6, height H; on left/right monotone flanks A=H sin^p(u), where u runs 0 to pi/2 then back, with peak fraction f. B=dA/dx. ODE x'=vx,y'=vy,vx'=-B vy,vy'=B vx. Exactly d(vx²+vy²)/dt=0 and d(vy-A)/dt=0. Initial section x=0, vy=s, vx=direction*sqrt(1-s²). Passing if s+H<1, otherwise turning at A=1-s. No claim at the measure-zero equality. Flux weighting uniform in s as M142; our four fixed s are test points, not Monte Carlo flux estimates. Independently propagate ODE with event x=+/-1 (passing) or x=0 (reflected), check crossing direction. For full point recurrence y displacement must additionally be integer multiples of transverse period; section crossing by itself is insufficient. We integrate unwrapped y directly and compare with independent quadrature, not infer y from a section count.

Reference for the traversed x interval [l,r], with multiplicity m=1 passing or 2 reflected: time=m integral dx/sqrt(1-(s+A)^2); y displacement=m integral (s+A)dx/sqrt(1-(s+A)^2). Integrable square-root endpoint at simple turning points. Reversal changes vx not vy. Random control shifts peak f while preserving height/support and normalized flank shape. For these controls, the mean of two directional quadratures at fixed s is independent of f: rescale each flank to unit length and add, giving total width w times one identical integral (outside lengths similarly sum). This is an exact restricted shape invariance, not a universal spectrum.

Executed Python/NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1, exit 0. 40 initial conditions, 80 event integrations plus 80 short departure integrations to exclude initial root, 80 independent adaptive quadratures. Two tolerances and max steps. Results (name, passing out of 8, mean time over fixed test set, mean unwrapped y, max abs y):
flat 8 1.3265490048122663 -0.19562919000335777 1.488086191826294
weak 4 1.1810153951916227 0.09286960427157967 0.8828698892820077
strong 0 0.8847622374514175 0.033798833063197975 0.7202125601951619
power 0 0.9980848459097711 0.0021018870726619843 0.8955825464457045
random 0 0.8847622374518188 0.03379883306228376 0.7073415229867916
random peak fraction 0.680302425642733.
Maximum fine absolute time or y discrepancy 8.40307601e-10, speed squared error 2.93360891e-11, canonical error 2.02397166e-09, coarse/fine discrepancy 5.39994257e-08. Assertions passed. Note events target analytically expected section but solver evolves without analytic trajectory inputs; direction and invariants checked. This validates M142 winding mechanism on smooth approximations; does not independently verify full flux-averaged statistics or near-grazing limits, and does not test two-coordinate perturbations (manager lane). External prescribed field, fixed test points away from separatrix, selected H, finite integration interval, single random peak, no autonomous field source or lab validation. No substantial fundamental discovery or decisive broad RH-as-physics falsification. Manager audit request: accept only the scoped time-domain certificate; no user notification.

Replay:
```python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from math import pi
rng=np.random.default_rng(146)
a=.17; w=.6
profiles=[('flat',0.,2,.5),('weak',1.,2,.5),('strong',3.,2,.5),('power',3.,4,.5),('random',3.,2,float(rng.uniform(.2,.8)))]
ss=[-.83,-.39,.12,.71]
maxes=np.zeros(4);rows=[]
for name,H,p,f in profiles:
 def field(x):
  z=(x%1-a)/w
  if z<=0 or z>=1:return 0.,0.
  if z<=f: u=pi*z/(2*f); du=pi/(2*f*w)
  else: u=pi*(1-z)/(2*(1-f)); du=-pi/(2*(1-f)*w)
  return H*np.sin(u)**p,H*p*np.sin(u)**(p-1)*np.cos(u)*du
 for s in ss:
  for d in [-1,1]:
   passing=s+H<1
   if passing: left,right=(0.,1.) if d==1 else (-1.,0.); mult=1
   elif d==1: left,right=0.,brentq(lambda x:s+field(x)[0]-1,a,a+w*f,xtol=1e-14);mult=2
   else: left,right=brentq(lambda x:s+field(x)[0]-1,a+w*f-1,a+w-1,xtol=1e-14),0.;mult=2
   def g(x,kind):
    q=s+field(x)[0];return (q if kind else 1.)/np.sqrt(max(1-q*q,1e-300))
   cuts=[x for k in [-1,0,1] for x in [a+k,a+w*f+k,a+w+k] if left<x<right]
   ref=np.array([mult*quad(lambda x:g(x,k),left,right,points=sorted(cuts),epsabs=2e-10,epsrel=2e-10,limit=200)[0] for k in [0,1]])
   def rhs(t,z):
    x,y,vx,vy=z;B=field(x)[1];return [vx,vy,-B*vy,B*vx]
   def event(t,z):return z[0]-(d if passing else 0)
   event.terminal=True;event.direction=d if passing else -d
   init=[0.,0.,d*np.sqrt(1-s*s),s];out=[]
   for tol,step in [(1e-9,.02),(1e-11,.007)]:
    # Initial departure excludes the t=0 root; no analytic trajectory input to propagation.
    dep=solve_ivp(rhs,[0,1e-5],init,rtol=tol,atol=tol*.1)
    sol=solve_ivp(rhs,[1e-5,30],dep.y[:,-1],events=event,rtol=tol,atol=tol*.1,max_step=step)
    assert sol.status==1
    tt=sol.t[-1];x,y,vx,vy=sol.y[:,-1];assert np.sign(vx)==(d if passing else -d)
    E=np.max(abs(np.sum(sol.y[2:]**2,axis=0)-1));S=max(abs(v-field(x)[0]-s) for x,v in zip(sol.y[0],sol.y[3]));out.append(np.array([tt,y]))
    if tol==1e-11:maxes[:3]=np.maximum(maxes[:3],[max(abs(out[-1]-ref)),E,S])
   maxes[3]=max(maxes[3],max(abs(out[0]-out[1])));rows.append((name,s,d,passing,*ref,*out[-1]));
 for name2 in [name]:
  rr=[r for r in rows if r[0]==name2];print(name2,'passing',sum(r[3] for r in rr),'/8','mean time',np.mean([r[4] for r in rr]),'mean y',np.mean([r[5] for r in rr]),'max |y|',max(abs(r[5]) for r in rr))
print('random peak fraction',profiles[-1][-1]);print('max fine abs time/y, speed squared error, canonical error, coarse-fine',maxes)
assert maxes[0]<2e-7 and maxes[1]<2e-8 and maxes[2]<2e-8 and maxes[3]<3e-6
print('PASS',len(rows)*2,'main integrations')
```
