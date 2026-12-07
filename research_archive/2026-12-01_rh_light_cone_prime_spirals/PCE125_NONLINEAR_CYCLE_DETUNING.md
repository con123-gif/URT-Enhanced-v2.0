# PCE125 — exact nonlinear loss of the matched cycle harmonic line; separatrix clock control
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact local identity and invariant uniform-ring solution; P1/G1 OPEN. Manager audit requested via this owned note. Handoff PCE124_CYCLE_SPECTRAL_LINE_SPLITTING.md (commit 9e45f79898b902798621162085e34555c6eadc5d, blob 4708adf7c5cdd5e8ea79a21d1714f09ecd5422b9). Board M131 (blob 3525a6382d914859edb922b7dcb090f04b312a15), root AGENTS a45bff80, state 91e1c96f, research log 4fccb595, protocol ca67d897, continuity 61459cfd and CONE_ENERGY 66f5f61a inspected. Native CI summary 19401d1c, run 47754537616, 2026-12-07 05:36 UTC, reports PASS for older commit 320cffe, not this result. Current conversation and prior handoff recovered; not exhaustive older transcripts, queue/registry or archived literature reconciliation. Separate model, no Cathedral substitution. No old gates, workflows, registry, manager board or schedules changed. No literature novelty claim.

## Exact prediction
Same finite graph Hamiltonian as PCE124. Oriented edges u->v, B has -1 at u, +1 at v; b_e=g_e a_u* exp(i theta_e) a_v. H=-2 sum Re b_e + sum P_e²/(2I_e). Dynamics a'=i Adj(theta)a, theta'=P/I, P'=-2 Im b, n=|a|², Q=n+B P conserved, as are H and sum n. All g,I positive. At positive Perron equilibrium r of adjacency (normalized norm squared N), q=r², K_e=2g_e r_u r_v. Let alpha_e=theta_e+arg a_v-arg a_u. Let c be a nonzero real cycle Bc=0. Calibrate I_e=K_e/d for d>0. Prepare a=r, theta=0, P=p c (p nonzero). Exact conserved Q=q. This preparation has no encoded prime or zeta inputs; the matching is deliberately calibrated, not spontaneous.

Define C=sum c²/K, receiver F(t)=sum (c_e/K_e) P_e(t)/(p C). PCE124 gives F_linear=cos(sqrt(d)t). The new exact finite-amplitude identity is
 F(0)=1, F'(0)=0, F''(0)=-d, F'''(0)=0,
 F''''(0)=d² + p² d³ (sum c_e^4/K_e³)/(sum c_e²/K_e) > d².
This rules out any exact zero-offset monochromatic cosine for nonzero p, even allowing a different frequency. This is a local response identity, not a stationary spectral-measure variance or proof of long-term dephasing.

Proof. Near the initial point occupations are positive. Write f_i=phase velocity=sum_j g_ij sqrt(n_j/n_i) cos(alpha_ij). Then alpha'=P/I+B^T f, and P'=-K(n) sin(alpha) where K(n)_e=2g_e sqrt(n_u n_v). At t=0, f is constant across vertices, alpha'=p d c/K, P'=0, n'=0, P''=-d p c, n''=0 by Bc=0. Hence K(n)'=K(n)''=0, f'=0, alpha''=0, P'''=0. Put w_i=(1/(2q_i)) sum of c_e²/K_e over incident edges. Direct differentiation gives f''=-p²d² w. Thus alpha'''=-p d² c/K - p²d² B^T w. Three derivatives of P' yield
 P''''=d² p c + p³ d³ c³/K² + p² d² K B^T w,
with edge operations componentwise. Project with c/K; last term cancels since c^T B^T=0. The strict correction is positive. Time reflection about the preparation maps a(t) to conjugate(a(-t)), theta to -theta(-t), P to P(-t); uniqueness implies P is even, allowing an O(t^6) expansion. Dimensions: p,P have wave action for dimensionless c, K energy, d inverse time squared; F'''' has inverse time to fourth power. No choice of amplitude is inferred from arithmetic.

The projected line can fail even if the cycle is exactly invariant. On a homogeneous directed ring g,I constant, r uniform and c=1, the nonlinear invariant solution has P_e=P, alpha_e=alpha, n=q. Wave phase velocities are equal, hence alpha'=P/I, P'=-K sin(alpha), exact pendulum. Start alpha=0, P=p. The positive conserved relative pendulum energy is P²/(2I)+K(1-cos alpha). For 0<m=p²d/(4K²)<1, the period is
 T=4/sqrt(d) * integral_0^(pi/2) (1-m sin² v)^(-1/2) dv.
Derivation: at the turning point sin²(alpha_max/2)=m; use energy conservation and substitute sin(alpha/2)=sqrt(m) sin v in quarter-period integral. As m approaches 1 from below T diverges logarithmically (leading T ~ (2/sqrt(d)) log(1/(1-m)), by endpoint comparison near v=pi/2). Consequently even exact cycle coherence can produce an ordinary amplitude-controlled logarithmic clock. This is a separatrix period, not a discrete hierarchy, prime logarithm, or zeta mode; m is an independently prepared energy ratio. The uniform ring has no leakage at any amplitude in exact invariant dynamics, not a claim of transverse stability. Nonuniform cases need not preserve the cycle: the above vector derivative may have components outside span(c). No general claim that every nonuniform graph leaks.

## Executed certificate and physical discriminator
Local container Python NumPy/SciPy, /tmp/pce125.py, OPENBLAS_NUM_THREADS=1, exit 0. 36 full nonlinear local-response trajectories (three sizes 5,8,13; ring/chorded; uniform, index-power, seeded random g; two amplitudes), plus 18 uniform-ring period measurements (six m values, three sizes). Max relative vector fourth-derivative discrepancy 1.805561750721906e-05 (finite differences with cancellation and Richardson extrapolation); all programmed checks passed. Maximum absolute energy drift 9.119816013480886e-12, charge drift 4.134470543704083e-13. Maximum relative period discrepancy 9.272582701669307e-13. For m=.01,.25,.75,.95,.99,.999 the periods at d=1 were 6.298982246069469, 6.743001419250342, 8.626062589998483, 11.633348993777973, 14.782549451958307, 19.364530242189346. Over the sampled times 0..6, maximum relative off-cycle momentum norm (subtracting c times the weighted receiver amplitude) was 4.81e-15 for uniform rings; range across configurations .0499–.4309 for power rings, .0141–.2345 random rings, .01397–.9134 uniform chorded, .04272–1.36579 power chorded, .00925–.44373 random chorded. This is a receiver-defined residual, not an energy fraction; sampled finite-time result only. All model geometry, scales, d, amplitudes, profile exponents, seed, tolerances and sampling times were investigator-selected, no fit. Period measurements are quarter-period zero-momentum events, not a measured stationary frequency spectrum. Finite differences are not interval certified; only analytic identities exact. No laboratory experiment, long-time stability assessment, independent audit or fresh CI of this note.

Physical protocol: independently calibrate coupling, equilibrium wave amplitude and inertia; prepare cycle momentum at fixed charges, measure early receiver curvature and fourth derivative versus amplitude squared. Use a homogeneous ring control to measure the period from momentum crossing and test the separatrix logarithm by varying injected kinetic energy; compare matched but nonuniform/chorded controls at fixed d. Finite bandwidth, noise, charge leakage, imperfect matching, finite observation window and transverse stability must be assessed. No arbitrary physical constant calibrated to RH.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
rng=np.random.default_rng(125)
max_err=max_H=max_Q=max_per=0.; runs=0; leak={}
for n in (5,8,13):
 for chord in (False,True):
  es=[(i,(i+1)%n) for i in range(n)]+([(0,2),(1,3)] if chord else [])
  u,v=np.array(es).T;m=len(u);B=np.zeros((n,m));B[u,np.arange(m)]=-1;B[v,np.arange(m)]=1
  c=np.r_[np.ones(n),np.zeros(m-n)]
  for profile in ('uniform','power','random'):
   g={'uniform':np.ones(m),'power':(1+np.arange(m))**(-.35),'random':rng.uniform(.7,1.3,m)}[profile]
   adj=np.zeros((n,n));adj[u,v]=adj[v,u]=g
   r=abs(np.linalg.eigh(adj)[1][:,-1])*np.sqrt(n);q=r*r;K=2*g*r[u]*r[v];d=1.;I=K/d
   w=abs(B)@(c*c/K)/(2*q);den=np.sum(c*c/K);receiver=c/K/den
   def rhs(t,y):
    a=y[:n]+1j*y[n:2*n];th=y[2*n:2*n+m];P=y[2*n+m:];b=g*np.exp(1j*th);da=np.zeros(n,complex);np.add.at(da,u,1j*b*a[v]);np.add.at(da,v,1j*b.conj()*a[u]);J=-2*np.imag(a[u].conj()*b*a[v]);return np.r_[da.real,da.imag,P/I,J]
   def run(p,t,event=None):
    global runs,max_H,max_Q
    y0=np.r_[r,np.zeros(n+m),p*c]
    sol=solve_ivp(rhs,(0,t[-1]),y0,t_eval=t,events=event,method='DOP853',rtol=2.3e-14,atol=2.3e-15);assert sol.success;runs+=1
    a=sol.y[:n]+1j*sol.y[n:2*n];th=sol.y[2*n:2*n+m];P=sol.y[2*n+m:];H=-2*np.sum(g[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0)+np.sum(P*P/(2*I[:,None]),axis=0)
    eH=np.max(abs(H-H[0]));eQ=np.max(abs(abs(a)**2+B@P-q[:,None]));max_H=max(max_H,eH);max_Q=max(max_Q,eQ);assert max(eH,eQ)<1e-8
    return sol,P
   for f in (.15,.35):
    p=f*min(K[c!=0]);ts=np.array([0.,.025,.05,.1,1.,3.,6.]);sol,P=run(p,ts)
    target=d*d*p*c+p**3*d**3*c**3/K**2+p*p*d*d*K*(B.T@w)
    h=.05
    def estimate(i,t):return 24*(P[:,i]-p*c+d*p*c*t*t/2)/t**4
    approx=(4*estimate(1,h/2)-estimate(2,h))/3
    err=np.linalg.norm(approx-target)/np.linalg.norm(target);max_err=max(max_err,err);assert err<2e-4,(n,chord,profile,f,err)
    F4=receiver@target/p;theory=d*d+p*p*d**3*np.sum(c**4/K**3)/den
    assert abs(F4-theory)<1e-12 and F4>d*d
    rel=np.max(np.linalg.norm(P-c[:,None]*(receiver@P),axis=0))/np.linalg.norm(p*c)
    leak.setdefault((chord,profile),[]).append(rel)
    if not chord and profile=='uniform': assert rel<1e-9
   if not chord and profile=='uniform':
    for par in (.01,.25,.75,.95,.99,.999):
     p=2*K[0]*np.sqrt(par/d)
     def cross(t,y): return y[2*n+m]
     cross.direction=-1;cross.terminal=True
     period=4*ellipk(par)/np.sqrt(d)
     sol,P=run(p,np.linspace(0,period/2,1001),cross)
     measured=4*sol.t_events[0][0];err=abs(measured/period-1);max_per=max(max_per,err);assert err<1e-8,(par,err)
     if n==5:print('pendulum',par,'period',period,'measured',measured)
print('runs',runs,'max relative vector fourth derivative error',max_err,'max H,Q',max_H,max_Q,'max period rel error',max_per)
for k,x in leak.items():print('cycle leakage',k,min(x),max(x))
~~~

RESUME HERE: PCE124 matching gives a linear line, PCE125 proves finite amplitude removes the exact harmonic response even under matching. Uniform-ring ordinary separatrix logarithm is a negative control for attributing logarithmic clocks to arithmetic. Next concrete question: test a conservative two-cycle system with autonomous exchange across a separatrix, asking whether discrete recurrence ratios persist under independent energy preparation, rather than another fixed matching sweep. No substantial RH-specific physical discovery or decisive falsification of broad hypothesis; no notification. Manager audit requested.