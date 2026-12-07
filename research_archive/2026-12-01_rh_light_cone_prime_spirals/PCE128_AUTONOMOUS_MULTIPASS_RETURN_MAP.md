# PCE128 — autonomous multipass return map and recurrence retention
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the reduced-map derivative and stability classification; finite numerical validation of the map against the full ODE, not a uniform approximation theorem. P1/G1 OPEN. Manager audit requested.

Preflight: AGENTS.md read, BOARD.md blob ec422494336a80094c2d81bf7ecaf66ae0b14d54 opening and tail (manager M134), CONE_ENERGY.md opening 66f5f61a, docs/RESEARCH_STATE.md opening 91e1c96f, RESEARCH_LOG.md opening 4fccb595, RESEARCH_PROTOCOL.md opening ca67d897, CONTINUITY_PROTOCOL.md opening 61459cfd. Dedicated nested AGENTS.md absent (404). PCE127_AUTONOMOUS_LOG_PERIODIC_INTERFERENCE.md at branch read in full (prior reported commit b2adc7795387285264a9485f992b5d88e302acc0); PCE126 result inherited via that note, not independently replayed. Current conversation and latest lane handoff consulted. Not exhaustive historical reconciliation, native CI or literature novelty check. User's dedicated physics directive supersedes native queue/registry assignment. No old gates, workflows or other specialist files edited.

## Mechanism
Continue the autonomous nondimensional H=p²/2+1-cos q+(P²+w²x²)/2+eps*x*(1+cos q). Set A(w)=2*pi²*w²/sinh²(pi*w/2), scale=eps*sqrt(2A), total excess energy delta=D*eps²*A. At the j-th outgoing saddle, define u_j=-(P+i*w*x)*exp[-iw(t_saddle-t_center)]/scale. Exact energy conservation at that saddle gives residual pendulum kinetic energy eps²*A*(D-|u_j|²), apart from numerical drift. At successive centers the pulse approximation of PCE127 and leading uncoupled period log(32/d) therefore give the self-consistent map
F(u)=1+exp(i theta(|u|²))*u, theta(r²)=w*log[32/(eps²*A*(D-r²))], r²<D.
This is a prediction before measuring the next passage, not an exact Poincare map of the ODE. Exit from disk terminates the forward-rotation approximation, not the underlying Hamiltonian trajectory. w is the ratio of oscillator frequency to pendulum small-amplitude frequency; all energies are in the pendulum energy unit. No dimensional logarithm.

For the reduced map the derivative at any point is exactly R_theta (I+2 theta' J v v^T), v=(Re u,Im u), J=rotation by pi/2, theta'=w/(D-r²). By determinant lemma, det DF=1 since v^T J v=0. Thus no dissipative attracting recurrence in the interior. At fixed points u*=1/(1-exp(i theta)), r²=1/(4 sin²(theta/2)), with theta constrained by the clock equation. Trace equals 2cos theta-2r² theta' sin theta. Elliptic linear stability requires |trace|<2, hyperbolic instability |trace|>2, equality is marginal; elliptic is not a proof of nonlinear stability. In particular for theta=pi/2 mod 2pi, r²=1/2, trace=-w/(D-1/2). The same phase recurrence is elliptic for D> (1+w)/2 and hyperbolic for 1/2<D<(1+w)/2. Coupling can be chosen to realize the same fixed phase: eps=sqrt(32/[A*(D-1/2)]) exp[-(theta+2m*pi)/(2w)]. This exact reduced-model result makes recurrence stability contingent on independently controllable energy and frequency; neither phase recurrence nor total energy conservation alone protects it. No prime data enter.

## Executed experiment
Local container Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1; script below. 24 fixed-point derivative checks: 15 elliptic or marginal, 9 hyperbolic, maximum finite-difference derivative discrepancy 2.4194862e-9. The full Hamiltonian was integrated for 60 preparations, up to eight forward rotations each, stopping at first negative-direction zero of momentum or final saddle. Uniform, geometric power-grid and seeded random frequency controls; D=8,32 and eps=.002,.001. No fitted parameters, but all preparations, ranges, sample counts and tolerances investigator-selected. Each group of 30 runs yielded respectively 240 and 222 completed passages, 30 and 27 completing all eight. Maximum relative total energy drift divided by initial excess: 3.70177e-7, 1.19931e-6. Maximum local complex amplitude prediction error: .001222239, .0003768838. Maximum clock error: .0008071519, .0002403518. Maximum pulse-only error using measured center intervals: .0003096285, .00008880917. Maximum blind propagated complex error over completed forward passages: .02165596, .008954794. All programmed assertions passed. The blind comparison is conditional on observed completed passages and on reduced map still being defined, not a survival classifier.

Separate reduced-map ensemble: 10,000 per condition with a uniform phase offset held fixed for each autonomous trajectory (equivalent to shifting the log-clock constant), contrasted with independent random phase at every kick. Retention after 32 kicks (including final disk test) at D=8, w=.6,1,2: .7764/.0140, .7572/.0144, .7217/.0131. D=32: .9112/.4375, .9278/.4376, .9706/.4383. Fixed-offset ensemble is a reduced model with sampled clock constant, not an actual ensemble of full ODEs; random-phase control is not a conservative Hamiltonian trajectory. Finite retention shows phase feedback can strongly inhibit energy-budget crossing relative to this incoherent baseline. It is not a proof of infinite survival, generic mixing, or any arithmetic frequency distribution. No confidence bounds or long-horizon convergence asserted. No claim of universal scale or novel physical law. Physical test: calibrate w and coupling independently, measure residual kinetic and oscillator energies at saddles and arrival intervals; compare repeated forward passage retention while varying initial excess at fixed w; use randomized phase intervention only as a separate control with energy accounting. No lab validation or independent audit.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipkm1
rng=np.random.default_rng(128)
profiles={'uniform':np.linspace(.6,2,5),'power':.6*(2/.6)**np.linspace(0,1,5),'random':rng.uniform(.6,2,5)}
def A(w):return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2
def mapstep(u,w,D,e):
 d=e*e*A(w)*(D-abs(u)**2)
 if d<=0:return None
 return 1+np.exp(1j*w*np.log(32/d))*u
errJ=0.; counts=[0,0]
for w in (.6,1.,2.):
 for D in (.6,1.,2.,8.):
  for theta in (np.pi/2,3*np.pi/2):
   u=1/(1-np.exp(1j*theta));r2=abs(u)**2
   e=np.sqrt(32/(A(w)*(D-r2)))*np.exp(-(theta+12*np.pi)/(2*w))
   rot=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
   v=np.array([u.real,u.imag]);J=np.array([[0.,-1.],[1.,0.]])
   M=rot@(np.eye(2)+2*w/(D-r2)*np.outer(J@v,v))
   trace=2*np.cos(theta)-2*r2*w/(D-r2)*np.sin(theta)
   assert abs(mapstep(u,w,D,e)-u)<1e-13 and abs(np.linalg.det(M)-1)<1e-13 and abs(np.trace(M)-trace)<1e-13
   h=1e-6;cols=[(mapstep(u+h*b,w,D,e)-mapstep(u-h*b,w,D,e))/(2*h) for b in (1,1j)];num=np.array([[z.real for z in cols],[z.imag for z in cols]])
   errJ=max(errJ,np.max(abs(M-num)));counts[int(abs(trace)>2)]+=1
print('fixed point elliptic or boundary / hyperbolic',counts,'max derivative error',errJ)
assert errJ<1e-6
rows=[]
for name,ws in profiles.items():
 for w in ws:
  for D in (8.,32.):
   for eps in (.002,.001):
    scale=eps*np.sqrt(2*A(w));delta=D*eps*eps*A(w)
    def rhs(t,y):
     q,p,x,P=y;return [p,-(1-eps*x)*np.sin(q),P,-w*w*x-eps*(1+np.cos(q))]
    def ev(a,term=False):
     def f(t,y):return y[0]-a
     f.direction=1;f.terminal=term;return f
    def turn(t,y):return y[1]
    turn.direction=-1;turn.terminal=True
    sol=solve_ivp(rhs,(0,250),[-np.pi,np.sqrt(2*delta),0.,0.],events=[ev(j*np.pi,j==15) for j in range(16)]+[turn],rtol=2e-12,atol=2e-14,max_step=.16,method='DOP853')
    assert sol.success
    q,p,x,P=sol.y;H=p*p/2+1-np.cos(q)+(P*P+w*w*x*x)/2+eps*x*(1+np.cos(q));drift=max(abs(H-H[0]));assert drift/delta<.005
    n=sum(len(sol.t_events[j]) for j in range(1,16,2));obs=[];times=[]
    for j in range(n):
     t=sol.t_events[2*j+1][0];tc=sol.t_events[2*j][0];y=sol.y_events[2*j+1][0];obs.append(-(y[3]+1j*w*y[2])*np.exp(-1j*w*(t-tc))/scale);times.append(tc)
    local=[];clocks=[];pulse=[];blind=[];u=1+0j
    for j in range(n):
     if u is not None:blind.append(abs(u-obs[j]));u=mapstep(u,w,D,eps)
     if j==0:continue
     pred=mapstep(obs[j-1],w,D,eps);assert pred is not None
     local.append(abs(obs[j]-pred));tau=times[j]-times[j-1];d=eps*eps*A(w)*(D-abs(obs[j-1])**2)
     clocks.append(abs(tau-np.log(32/d)));pulse.append(abs(obs[j]-1-np.exp(1j*w*tau)*obs[j-1]))
    rows.append((name,w,D,eps,n,drift/delta,max(local,default=0),max(clocks,default=0),max(pulse,default=0),max(blind,default=0),len(blind)))
for e in (.002,.001):
 a=np.array([r[4:] for r in rows if r[3]==e]);print('eps',e,'n runs',len(a),'completed passages',sum(a[:,0]),'8-pass count',sum(a[:,0]==8),'max rel drift, local map, clock, pulse, blind errors',np.max(a[:,1:6],axis=0),'blind count',sum(a[:,6]))
print('worst local',max(rows,key=lambda r:r[6]));print('worst blind',max(rows,key=lambda r:r[9]))
for D in (8.,32.):
 for w in (0.6,1.,2.):
  e=.001;N=10000;u=np.ones(N,dtype=complex);v=u.copy();alive=np.ones(N,bool);live=alive.copy()
  offset=rng.uniform(0,2*np.pi,N)
  for j in range(1,32):
   alive &= abs(u)**2<D; live &= abs(v)**2<D
   a=alive;b=live
   u[a]=1+np.exp(1j*(w*np.log(32/(e*e*A(w)*(D-abs(u[a])**2)))+offset[a]))*u[a]
   v[b]=1+np.exp(1j*rng.uniform(0,2*np.pi,sum(b)))*v[b]
  alive &= abs(u)**2<D;live &= abs(v)**2<D
  print('reduced 32-pass retention',D,w,alive.mean(),live.mean())
~~~

RESUME HERE: compare actual long-horizon forward passage survival across independently prepared ensembles with matched energy and control phase offsets, separating true reflections, finite-time censoring and numerical breakdown; or derive a bounded invariant region in the reduced map and test whether it survives full Hamiltonian corrections. No prime or RH-specific discovery; no routine user notification. Manager audit requested via this note.
