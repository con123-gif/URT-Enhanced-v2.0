# PCE124 — exact cycle-response spectral line splitting under inertia intervention
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear identity and local nonlinear small-signal validation; P1/G1 OPEN. Manager audit requested. Direct handoff PCE123_FIXED_CHARGE_CYCLE_TORQUE.md at beb2145512f7dbb26421fd926f458104688fc575 and BOARD M130 tail (blob 174778472e289b41d20dbe7913deee937de863c4). Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, registry 6b2eba5c, CONE_ENERGY 66f5f61a inspected. Native CI summary cb049eea at cdaba11, run 47748393825, predates this work. Current conversation and prior note recovered, not complete historical transcripts. Separate physical model, not native Cathedral substitution. No registry, old queue, gates, peer files, workflows or schedules changed; no literature novelty claim.

## Exact physical result
Same finite conservative mobile-gauge graph as PCE123: connected simple graph, positive symmetric hopping g, positive rotor inertias I (diagonal), complex wave a, edge phase theta, rotor momentum P, H=-2 sum Re b + sum P_e^2/(2 I_e), b_e=g_e a_u* exp(i theta_e) a_v. B has -1 at u and +1 at v. a'=i Adj(theta)a, theta'=P/I, P'=J=-2 Im b, conserved Q=n+B P, n=|a|^2, N=sum n. Units: wave action n, P action, g inverse time, I action*time; H energy, K below energy, hence K/I inverse time squared. All numerical units dimensionless reference units.

At theta=P=0 choose the positive Perron eigenvector r of weighted adjacency, scaled to r^T r=N. The relative equilibrium is a=r exp(i lambda t), Q=q=r^2. Define invariant edge phase alpha_e=theta_e+arg a_v-arg a_u (local coordinates near r), and K_e=2 g_e r_u r_v. Write x=n-q. Linearize at fixed charge, so x=-B P. The wave phase rate at vertex i is sum_j g_ij sqrt(n_j/n_i) cos(alpha_ij). Its density derivative matrix is D=-(1/4)diag(q)^(-1) B diag(K) B^T diag(q)^(-1); off-diagonal edge entry is g/(2 r_u r_v) and diagonal follows from differentiation. At equilibrium all phase rates equal lambda. Linearized P'=-K alpha and alpha'=I^(-1)P+B^T D x=(I^(-1)-B^T D B)P. K denotes diagonal when multiplying. In coordinates y=K^(-1/2)P, y''=-A y with
A=diag(K_e/I_e)+G, G=-K^(1/2) B^T D B K^(1/2) >=0.
Thus stable positive frequencies in this reduced linear system, not a global nonlinear stability assertion. Any nonzero cycle c with B c=0 gives unit z=K^(-1/2)c/||K^(-1/2)c|| with Gz=0. Prepare P(0)=epsilon K^(1/2)z, alpha(0)=0, n=q, and read z^T K^(-1/2)P(t)/epsilon. This excitation preserves exact Gauss charges even at finite epsilon. Linear prediction F(t)=z^T cos(sqrt(A)t)z=sum_j w_j cos(omega_j t), w_j=|v_j^T z|^2, omega_j^2=eigenvalues A. Weights are nonnegative and sum to one. Exact first two moments of squared frequency:
  mu=sum_j w_j omega_j^2=sum_e z_e^2 K_e/I_e;
  V=sum_j w_j (omega_j^2-mu)^2=sum_e z_e^2 (K_e/I_e-mu)^2.
Proof: Az=diag(K/I)z, hence z^T A z=mu and ||(A-mu)z||^2=V. No restriction on degeneracies; the measure is basis independent. The same moments equal -F''(0), F''''(0)-F''(0)^2. Thus one cycle-only line occurs iff K/I is constant on the support of that cycle. The graph contribution can redistribute lines but cannot remove this exact spread. In particular an independent inertia change on one edge of a matched cycle splits its observable line: if original common squared frequency d0 and changed edge value d1, weight a=z_e^2 in (0,1), V=a(1-a)(d1-d0)^2; the normalized spread V/mu^2 is invariant under time-unit rescaling. A matched cycle of any positive g gives a single line by selecting I=K/d0, not spontaneous selection. This exact physical discriminator is stronger than merely observing conserved charges or full-spectrum ratios: it pertains to one calibrated gauge-invariant source and receiver, and its squared-frequency variance does not contain the geometry Hessian except through the independently measurable equilibrium K. On a fixed connected graph with at least two edges, decreasing one inertia toward zero makes lambda_max(A) diverge while Rayleigh quotients on the subspace with zero changed edge remain bounded, so even the full spectral ratio cannot be universal across independent inertia interventions. Does not exclude different nonlinear mechanisms, dynamically adjusted masses, or arithmetic on other geometries.

## Local executed certificate
Python NumPy/SciPy /tmp/pce124.py, OPENBLAS_NUM_THREADS=1, exit 0. 54 eigensystems: n=5,8,13 ring and chorded ring, uniform, index-power-law, seeded random g and I, three controls original/matched/one-edge inertia divided by 10. 36 full nonlinear trajectories at n=5 (18 configurations, two amplitudes 1e-3 and 1e-4); 201 samples over reference time 0..8. Exact charge preparation, energy and charge drift checks, measured readout versus linear cosine, reduction of amplitude. All programmed assertions passed. Maximum spectral moment absolute discrepancy 1.1368683772161603e-13; energy drift 1.7819168363075732e-10; charge drift 2.0285773061345935e-11; normalized nonlinear response discrepancy 0.0004888934594201588. Uniform 5-ring original mu=2, V=0, full frequency ratio 2.74683181; single inertia intervention mu=5.6, V=51.84, ratio 3.32189237. Power 5-ring original V=.47501166, intervention V=47.91014104; random V=.70869217 versus 100.2878334. All matched controls V=0 within tolerance, line at frequency 1. Larger power controls have localized Perron vector, very small K and large condition ratios (e.g. 13-chord full ratio 2471.89131916 after intervention); no thermodynamic claim. Numerical moments measured from eigensystems, not resolved from finite time FFT; nonlinear validation over finite window only. Graphs, scales, mass profiles, amplitudes, time, seed and matching control investigator-selected without fitting. No laboratory observation, fresh CI or independent audit. Exact physical test: independently measure g,r,I; apply cycle-only momentum impulse preserving occupations and charge; record weighted momentum, extrapolate small-signal response, compare squared-frequency variance to the formula; independently vary one inertia and retain matched control. Finite readout bandwidth, finite amplitude and detuning require calibration.

## Replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(124)
maxmom=maxH=maxQ=maxlin=0.; runs=0
for n in (5,8,13):
 for chord in (False,True):
  es=[(i,(i+1)%n) for i in range(n)]+([(0,2),(1,3)] if chord else [])
  u,v=np.array(es).T;m=len(u);B=np.zeros((n,m));B[u,np.arange(m)]=-1;B[v,np.arange(m)]=1
  for profile in ('uniform','power','random'):
   g={'uniform':np.ones(m),'power':(1+np.arange(m))**(-.5),'random':rng.uniform(.6,1.4,m)}[profile]
   Adj=np.zeros((n,n));Adj[u,v]=g;Adj[v,u]=g
   ev,V=np.linalg.eigh(Adj);r=abs(V[:,-1])*np.sqrt(n);q=r*r;K=2*g*r[u]*r[v];sk=np.sqrt(K)
   D=-(B*K)@B.T/(4*q[:,None]*q[None,:]);G=-(sk[:,None]*B.T)@D@(B*sk)
   c=np.r_[np.ones(n),np.zeros(m-n)];z=c/sk;z/=np.linalg.norm(z);assert np.linalg.norm(G@z)<1e-10
   I0={'uniform':np.ones(m),'power':(1+np.arange(m))**.6,'random':rng.uniform(.6,1.8,m)}[profile]
   for control,I in [('original',I0),('matched',K.copy()),('intervention',I0*np.r_[.1,np.ones(m-1)])]:
    d=K/I;A=G+np.diag(d);w,U=np.linalg.eigh(A);assert min(w)>0
    weight=(U.T@z)**2;mu=z*z@d;var=z*z@((d-mu)**2)
    err=max(abs(weight@w-mu),abs(weight@((w-mu)**2)-var));maxmom=max(maxmom,err);assert err<1e-9
    if control=='matched':assert var<1e-20 and np.sum(weight[abs(w-1)>1e-8])<1e-20
    if n==5:
     t=np.linspace(0,8,201);pred=np.cos(np.sqrt(w[:,None])*t).T@weight
     def rhs(t,y):
      a=y[:n]+1j*y[n:2*n];th=y[2*n:2*n+m];p=y[2*n+m:];b=g*np.exp(1j*th);da=np.zeros(n,complex);np.add.at(da,u,1j*b*a[v]);np.add.at(da,v,1j*b.conj()*a[u]);j=-2*np.imag(a[u].conj()*b*a[v]);return np.r_[da.real,da.imag,p/I,j]
     errs=[]
     for eps in (1e-3,1e-4):
      y0=np.r_[r,np.zeros(n+m),eps*sk*z];sol=solve_ivp(rhs,(0,t[-1]),y0,t_eval=t,method='DOP853',rtol=2e-12,atol=2e-14);assert sol.success;runs+=1
      a=sol.y[:n]+1j*sol.y[n:2*n];th=sol.y[2*n:2*n+m];p=sol.y[2*n+m:];H=-2*np.sum(g[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0)+np.sum(p*p/(2*I[:,None]),axis=0)
      eH=np.max(abs(H-H[0]));eQ=np.max(abs(abs(a)**2+B@p-q[:,None]));errlin=np.max(abs((z/sk)@p/eps-pred));maxH=max(maxH,eH);maxQ=max(maxQ,eQ);maxlin=max(maxlin,errlin);errs.append(errlin);assert max(eH,eQ)<1e-8 and errlin<.005
     assert errs[1]<errs[0]+1e-7
    print(n,chord,profile,control,'mean',round(mu,8),'var',round(var,8),'ratio',round(np.sqrt(max(w)/min(w)),8))
print('max moment error, H, Q, nonlinear response error, trajectories',maxmom,maxH,maxQ,maxlin,runs)
~~~

RESUME HERE: exact observable line-splitting rule closes the specific linear inertia-protection test, not broad RH physics. Next ask whether a cycle with matched linear frequency can acquire amplitude-dependent collective detuning from reciprocal dynamics without changing calibrated inertia, separating phase coherence from exact resonance. Avoid generic additional linear gap sweeps. No RH-specific discovery or decisive broad falsification; no notification. Manager audit requested through this owned note.
