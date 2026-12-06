# I116 — Reciprocal quartic chain: kinetic allocation and exceptional invariant orbit
2026-12-06. WRITE-AHEAD / NOT VERIFIED. M117 integration assignment: reciprocal interactions and stationary measure selection without prescribed mode allocations. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 7ab48088, manuscript 64e16108, obligations e92a3903, I115 4ce36bb6. Cathedral CI c6e08aeb9 at 15:56:21Z is unrelated. M117 analytically accepts I115; I107 pending. Prior M68 homogeneous gravity virial, M97 exceptional nonlinear normal modes, M99 disconnected-shell measures, I110 pendulum/bath shell, I115 linear ensemble correlations, X110 quartic single oscillator spectral scaling; present target same connected quartic energy shell, identical virial mean, different kinetic allocation variance. Historical conversation recovery located earlier arithmetic cone/spirals, prescribed prime resonators and six-wave charge models; no exact same allocation comparison recovered, auxiliary files and full transcripts not exhaustive. No literature novelty claimed.

## Derivation and falsifiable prediction (pending audit)
N>=2 identical masses, positive quartic onsite restoring force and reciprocal quartic nearest-neighbor bonds on a periodic chain: H=K+V, K=sum p_i²/2, V=(sum q_i^4+sum b_i(q_(i+1)-q_i)^4)/4, all b_i>0. Dimensionless units q/a, p/(a sqrt(m k0)), time sqrt(m/k0), energy k0 a², where physical onsite quartic coefficient k0/a² and bond coefficients b_i k0/a². Compact regular energy shell at E>0. No arithmetic input.
Under normalized Liouville delta shell, kinetic fraction X=K/E is Beta(N/2,N/4): momentum sublevel volume proportional K^(N/2), configuration sublevel volume proportional V^(N/4) by homogeneous rescaling; convolution of their derivatives yields the beta density. E[X]=2/3 and Var X=8/[9(3N+4)] independently of every positive bond. Exact canonical-to-microcanonical sampler: propose independent p normal and signed q=(4 Gamma(1/4,1))^(1/4), accept with probability exp(-sum b_i(q_(i+1)-q_i)^4/4), then scale p by (E/H)^(1/2) and q by (E/H)^(1/4). Homogeneous phase-volume scaling implies energy and rescaled shell coordinate independent, so accepted scaled sample is exact shell distribution.
On every trajectory, G=sum q_i p_i is bounded and G'=2K-4V=6K-4E. Thus finite-window mean X=2/3+[G(T)-G(0)]/(6ET), independently of whether the trajectory thermalizes. Synchronous subspace q_i=q,p_i=p is invariant for arbitrary bond profile because every bond strain is zero. Uniform physical time along its nonconstant periodic quartic orbit gives X~Beta(1/2,1/4): time density follows d q /sqrt(2(e-q^4/4)), e=E/N, and substitution q^4/(4e)=1-X. Mean same 2/3 but variance 8/63, irrespective of N. Its ratio to shell variance (3N+4)/7 grows linearly. This is a scoped obstruction to universal kinetic fluctuation selection from energy conservation and reciprocal nonlinear coupling alone, even with no assigned normal-mode energies. Exceptional orbit is measure zero and no stability, typical nonergodicity or experimental spontaneous synchronization is established. The virial identity and beta law are conventional statistical mechanics, not new fundamental physics.
Physical test: calibrate quartic onsite and bond forces, measure kinetic fraction across long windows for synchronized preparation versus independently sampled shell preparation, and compare uniform, inverse-power and random positive bonds at equal total energy. Predict same long-window kinetic mean but distinct invariant variance. Test generic preparations and small perturbations separately; no claim that generic time averages equal shell law. No fitted parameters or zeta data.
RESUME HERE: run exact rejection sampler and velocity-Verlet comparison (N=4,8,16; E=N; b=.2 flat, .2/(1+j/N) power, seeded [.1,.3] random; 16384 shell draws per case; sync and 16 generic trajectories, T=120, dt=.005 with selected .0025 refinement). Check shell mean/variance against beta moments, finite-window virial residual and energy error; record script, results, limits; request manager audit.

## Executed local certificate
Container Python NumPy, nine shell samples of 16,384 each, nine batches of 17 trajectories (one identical synchronous preparation per profile and 16 distinct shell starts) plus three synchronous step-halving replays. All programmed assertions passed on first numerical execution; an initial streaming container invocation failed before code execution, then ordinary execution succeeded. No tolerance adjustment. All energies E=N. Maximum sampled relative energy residual 3.489992713e-5, finite-window virial residual 1.656024231e-5, synchronous mean/variance refinement discrepancy 2.420621176e-6. The following are measured finite-window/ensemble values, not proof of generic thermalization.

|N|profile|shell mean|shell variance|exact shell variance|generic time-variance range|
|---|---|---:|---:|---:|---:|
|4|flat|.66461884|.05577186|.05555556|.03677537–.08717004|
|4|power|.66370286|.05580188|.05555556|.03326982–.09293140|
|4|random|.66613326|.05497055|.05555556|.03487071–.10914959|
|8|flat|.66656912|.03208296|.03174603|.02360558–.04693450|
|8|power|.66456987|.03198014|.03174603|.02083549–.05078148|
|8|random|.66833132|.03201767|.03174603|.02579855–.06854748|
|16|flat|.66735887|.01704524|.01709402|.01147273–.03115192|
|16|power|.66685149|.01704965|.01709402|.01286875–.02256645|
|16|random|.66686051|.01715223|.01709402|.01296025–.02270222|

All synchronous trajectories had mean .66509776317 and variance .12714631858 (exact periodic mean 2/3, variance 8/63=.12698412698). Acceptance proportions .091–.634; measured including discarded surplus accepted candidates. One seeded random bond profile per size. The generic trajectories started in the exact shell ensemble, so the experiment checks finite-time variability, not autonomous preparation or convergence to it. No near-synchronous perturbation, generic trajectory step refinement, thermodynamic limit, independent solver, CI or lab replay. The energy shell is connected by radial anisotropic rescaling from the Euclidean unit sphere, hence the exceptional orbit is not an example of disconnected accessible components. Even this connected shell supports distinct invariant probability measures with different kinetic fluctuations. Positivity and quartic homogeneity are model assumptions, not derived from URT. No logarithmic or arithmetic spectrum or broad decisive falsification.

Executed replay:
~~~python
import numpy as np
rng=np.random.default_rng(116)
def V(q,b):return (np.sum(q**4,axis=-1)+np.sum(b*(np.roll(q,-1,axis=-1)-q)**4,axis=-1))/4
def force(q,b):
 d=b*(np.roll(q,-1,axis=-1)-q)**3
 return -q**3+d-np.roll(d,1,axis=-1)
def shell(N,b,n):
 qq=[];pp=[];count=0;accepted=0
 while accepted<n:
  q=(4*rng.gamma(.25,size=(8192,N)))**.25*rng.choice([-1,1],(8192,N));p=rng.normal(size=q.shape)
  ok=rng.random(len(q))<np.exp(-np.sum(b*(np.roll(q,-1,axis=-1)-q)**4,axis=-1)/4)
  qq.append(q[ok]);pp.append(p[ok]);count+=len(q);accepted+=ok.sum()
 q=np.concatenate(qq)[:n];p=np.concatenate(pp)[:n];H=np.sum(p*p,axis=1)/2+V(q,b);q*= (N/H[:,None])**.25;p*= (N/H[:,None])**.5
 assert np.max(abs(np.sum(p*p,axis=1)/2+V(q,b)-N))/N<1e-12
 return q,p,accepted/count
def run(q,p,b,dt,T=120):
 q=q.copy();p=p.copy();N=q.shape[1];H=np.sum(p*p,axis=1)/2+V(q,b);G0=np.sum(q*p,axis=1);a=force(q,b);X0=np.sum(p*p,axis=1)/2/H;s=X0/2;s2=X0**2/2;err=0.;mxsync=0
 steps=round(T/dt)
 for i in range(steps):
  p+=dt*a/2;q+=dt*p;a=force(q,b);p+=dt*a/2
  K=np.sum(p*p,axis=1)/2;X=K/H;weight=.5 if i==steps-1 else 1;s+=weight*X;s2+=weight*X*X
  if i%20==0 or i==steps-1:
   err=max(err,np.max(abs(K+V(q,b)-H)/H));mxsync=max(mxsync,np.ptp(q[0]),np.ptp(p[0]))
 mean=s/steps;var=s2/steps-mean**2;res=np.max(abs(mean-2/3-(np.sum(q*p,axis=1)-G0)/(6*H*T)))
 assert err<.0004 and res<.0004 and mxsync<1e-12,(err,res,mxsync)
 assert abs(var[0]-8/63)<.004
 return mean,var,err,res
mx=[0.,0.,0.]
for N in [4,8,16]:
 for kind in ['flat','power','random']:
  b={'flat':np.full(N,.2),'power':.2/(1+np.arange(N)/N),'random':np.random.default_rng(116+N).uniform(.1,.3,N)}[kind]
  q,p,acc=shell(N,b,16384);X=np.sum(p*p,axis=1)/2/N;mean=X.mean();var=X.var();tar=8/(9*(3*N+4));assert abs(mean-2/3)<.006 and abs(var-tar)<.003
  q0=np.vstack([np.zeros(N),q[:16]]);p0=np.vstack([np.full(N,np.sqrt(2)),p[:16]])
  a=run(q0,p0,b,.005);mx[0]=max(mx[0],a[2]);mx[1]=max(mx[1],a[3]);print(N,kind,'accept',acc,'shell',mean,var,tar,'sync',a[0][0],a[1][0],'generic var range',a[1][1:].min(),a[1][1:].max(),'err',a[2],a[3],flush=True)
  if kind=='flat':
   c=run(q0[:1],p0[:1],b,.0025);ref=max(abs(a[0][0]-c[0][0]),abs(a[1][0]-c[1][0]));mx[2]=max(mx[2],ref);assert ref<.0002
print('MAX',mx)
~~~

RESUME HERE: author experiment executed and theorem pending independent manager audit. Check delta-shell scaling, exact rejection/rescaling and virial identity, exceptional invariant orbit time law and connectedness. No more allocation sweeps unless a genuinely distinct stability observable is identified; if manager requests, examine finite-amplitude transverse stability of synchronous orbit without assuming the vanishing quartic-bond linearization implies nonlinear stability. P1/G1 OPEN. No notification.