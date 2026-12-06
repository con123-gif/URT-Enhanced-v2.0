# P-U93 — reciprocal wave transport through released helical growth
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, numerical model only. Preflight: read root AGENTS, beginnings of research state/log/protocol/continuity and independent BOARD/URT_SPIRALS, live U92 and pinned U92 fee3c62ffa12c49f3414ee3d69eb834db95d836d. Full archive/CI not inspected this run. Independent physics directive supersedes Cathedral queue. No protected files or peer notes changed. Prior work U90–92 established local order, release-dependent stability and IPR, but no actual transport. This run tests transport rather than equating IPR with localization.

Hypothesis: thermally grown helical correlations support collective wave transport relative to shuffled increments, even after matching overall stiffness. No primes, zeta amplitudes, golden target or RH encoded. U92 thermal deposition and energy release (same h=.64, G=72, M=48, 80 annealing time) at N=96,192,288; p=2 and generic p=4; seeds 17,91,223. Controls: shuffled signed increments (principal values, preserves increment multiset pre-release) and greedy deposition, separately relaxed. 54 relaxations, 108 exact modal wavepacket evolutions, one time-sampling refinement. All optimizer, residual, positive spectrum and energy assertions passed in container Python NumPy/SciPy/Numba, OPENBLAS_NUM_THREADS=1. No laboratory evidence.

Hessian H as in U92. Normalize H and all pair curvatures by tr(H)/N (mean squared frequency); time measured in inverse normalized frequency unit, so this comparison removes global stiffness scale, not differences in individual stiffness or group velocity. Dimensionless displacement u, normalized velocity v, harmonic H_total=(v·v+u·H u)/2. Physical small-amplitude limit follows by multiplying u,v by an arbitrarily small amplitude; all energy ratios invariant. Initial displacement zero, initial velocity localized near site 12 with Gaussian envelope width 4 and carrier q=.35 or 2.3 rad/site; subtract mean to eliminate rigid rotation, creating small uniform background, especially for low q. Unit total energy. Carrier is spatial, not an exact frequency filter in disordered chains. Free ends, observation time 2N in normalized units; includes reflections. Long-range interactions up to 48 sites, not relativistic causal propagation.

Assign half of each pair quadratic energy to each endpoint. For right quarter R, E_R=sum(v_j²/2,j in R)+sum(Kij(u_j-u_i)²/2 times fraction of endpoints in R). Exact flux from left to right dE_R/dt=-sum_cross Kij(u_j-u_i)(v_i+v_j)/2. Some Kij negative, so this local partition is signed; not positive particle probability nor scattering transmission coefficient. Compare time-average and sampled maximum of E_R (total energy=1). Exact modal sampling means no time integration error in trajectory; trapezoidal flux integral tests energy accounting. Max total energy error 1.2024e-13; max flux residual 6.6657e-4 (dt=.5). Representative dt=.5 to .25 refinement (N96,p2,seed17,anneal,q2.3) mean E_R .01071597449 -> .01070151764; peak .04340279113 unchanged; flux residual 4.9718882e-5 ->1.22493935e-5. No uniform refinement across all cases.

Mean over 3 seeds; each cell mean(time-mean E_R), mean(sampled max E_R):
| N | p | q | anneal | shuffled | greedy |
|---|---|---|---|---|---|
|96|2|.35|.24061,.83004|.20933,.56786|.25227,.94694|
|96|2|2.3|.04177,.15528|.01601,.04719|.08239,.29388|
|96|4|.35|.22143,.67345|.15534,.43470|.24198,.93683|
|96|4|2.3|.00145,.00336|.00261,.00700|.04404,.31004|
|192|2|.35|.23057,.76478|.09663,.28347|.25067,.98345|
|192|2|2.3|.00805,.03254|.00005,.00012|.07740,.29715|
|192|4|.35|.20349,.61153|.11997,.29785|.23917,.97991|
|192|4|2.3|.00018,.00049|.00006,.00013|.02363,.26558|
|288|2|.35|.19973,.67102|.05781,.17996|.25009,.98970|
|288|2|2.3|.00104,.00518|.00003,.00007|.07647,.29748|
|288|4|.35|.17996,.55164|.07978,.24104|.23815,.98857|
|288|4|2.3|.00007,.00016|.00005,.00012|.01916,.29003|

Interpretation: coherent growth is associated with greater low-q energy penetration than shuffled controls at all tested sizes and both p values; high-q penetration becomes small with length for annealed and shuffled samples, unlike greedy. No universal golden-specific effect: p=4 also shows low-q advantage; p=4 N96 high-q shuffled exceeds annealed. This is a finite-model transport trend, not a proof of localization, universality, arithmetic spectrum, critical energy, or physical RH. No significance claim with three seeds; time window proportional to N, not group-velocity matched; not open-boundary transmission; finite angular-only model; no thermal energy budget match, finite interaction range, investigator-selected parameters, no measured pitch in this run, no native URT derivation, incomplete historical and CI retrieval. No substantial discovery or decisive general falsification warranting notification.

Manager handoff: audit signed flux and stiffness normalization; no advance in arithmetic emergence. Next worthwhile test: open-lead transmission with uniform reference leads and frequency-resolved matching, separating impedance from localization, with independently specified geometry and an explicit arithmetic-spectrum diagnostic against generic controls. Do not claim this trend as a golden law. Existing evidence/schedules unchanged.

## Reproducible code
Growth source reused from pinned U92 (general parameter signature; calls below reproduce actual U93 specialized arguments). Remaining functions reproduce the executed Python script; full row-level numerical results printed on execution.
```python
import numpy as np, json
from numba import njit
from scipy.optimize import minimize
from scipy.linalg import eigh
TAU=2*np.pi; GOLD=360*(3-np.sqrt(5))/2
@njit
def rnd(x):
    x=(1664525*x+1013904223)%4294967296
    return x,(x+.5)/4294967296
@njit
def grow(h,p,G,M,N,seed,mode,tmax):
    d=TAU/G; x=seed; y=seed+90123; hist=np.zeros(N,np.int64)
    x,r=rnd(x);hist[0]=int(r*G)
    V=np.zeros((M+1,G)); events=0
    for k in range(1,M+1):
        for j in range(G):V[k,j]=((h*k)**2+2-2*np.cos(d*j))**(-p/2)
    for n in range(1,N):
        u=np.zeros(G)
        for k in range(1,min(n,M)+1):
            for j in range(G):u[j]+=V[k,(j-hist[n-k])%G]
        x,r=rnd(x);j=int(r*G)
        if mode==0:
            for T in (.5,.2,.08,.025):
                t=0.;nu=T/d**2
                while True:
                    l=(j-1)%G;rr=(j+1)%G
                    a=nu*np.exp(-max(0.,u[l]-u[j])/T);b=nu*np.exp(-max(0.,u[rr]-u[j])/T)
                    y,r=rnd(y);wait=-np.log(r)/(a+b)
                    if t+wait>tmax/4:break
                    t+=wait;y,r=rnd(y);j=l if r*(a+b)<a else rr;events+=1
        if mode==1:j=np.argmin(u)
        if mode==0:
            for k in range(G):
                l=(j-1)%G;rr=(j+1)%G;q=l if u[l]<u[rr] else rr
                if u[q]>=u[j]:break
                j=q
        hist[n]=j
    return hist*d,events

def release(x,p):
    N=len(x);i,j=np.triu_indices(N,1);m=j-i<=48;i=i[m];j=j[m];h2=(.64*(j-i))**2
    def eg(x):
        d=x[j]-x[i];D=h2+2-2*np.cos(d);g=-p*np.sin(d)*D**(-p/2-1)
        return float(np.sum(D**(-p/2))),np.bincount(j,g,minlength=N)-np.bincount(i,g,minlength=N)
    r=minimize(eg,x,jac=True,method='L-BFGS-B',options={'gtol':1e-10,'ftol':1e-15,'maxiter':6000,'maxcor':30}); x=r.x
    d=x[j]-x[i];D=h2+2-2*np.cos(d)
    K=-p*np.cos(d)*D**(-p/2-1)+p*(p+2)*np.sin(d)**2*D**(-p/2-2)
    H=np.zeros((N,N));H[i,j]=-K;H[j,i]=-K;H[np.diag_indices(N)]=-H.sum(1)
    assert r.success and max(abs(eg(x)[1]))<1e-5
    assert np.max(abs(H.sum(1)))<1e-10
    return H,i,j,K

def wave(H,i,j,K,q,dt):
    N=len(H); scale=np.trace(H)/N;H=H/scale;K=K/scale
    w,Q=eigh(H);assert w[0]>-1e-8 and w[1]>1e-8
    f=np.sqrt(np.maximum(w,0)); k=np.arange(N); a=(k-12)/4
    v0=np.exp(-a*a/2)*np.cos(q*(k-12));v0-=v0.mean();v0*=np.sqrt(2)/np.linalg.norm(v0)
    c=Q.T@v0;c[0]=0
    t=np.linspace(0,2*N,round(2*N/dt)+1);arg=f[:,None]*t
    v=Q@(c[:,None]*np.cos(arg));u=Q@(c[:,None]*np.sin(arg)/np.where(f>1e-8,f,1)[:,None])
    E=.5*(np.sum(v*v,axis=0)+np.sum(u*(H@u),axis=0));err=max(abs(E-1))
    R=N*3//4; r=k>=R;cross=(i<R)&(j>=R)
    m=j>=R;i=i[m];j=j[m];K=K[m];cross=cross[m]
    uu=u[j]-u[i];vv=v[i]+v[j];weight=(r[i].astype(float)+r[j].astype(float))/2
    ER=.5*np.sum(v[r]**2,axis=0)+.5*np.sum((weight*K)[:,None]*uu**2,axis=0)
    flux=-.5*np.sum(K[cross,None]*uu[cross]*vv[cross],axis=0)
    cum=np.r_[0,np.cumsum((flux[1:]+flux[:-1])*np.diff(t)/2)];fluxerr=max(abs(ER-ER[0]-cum))
    assert err<1e-8
    return np.mean(ER),max(ER),err,fluxerr,float(scale)

rows=[]
for N in [96,192,288]:
 for p in [2,4]:
  for seed in [17,91,223]:
   a,ev=grow(.64,p,72,48,N,seed,0,80);g,_=grow(.64,p,72,48,N,seed,1,80)
   rng=np.random.default_rng(seed);d=np.angle(np.exp(1j*np.diff(a)));rng.shuffle(d);s=np.r_[a[0],a[0]+np.cumsum(d)]
   for mode,x in [('anneal',a),('shuffle',s),('greedy',g)]:
    H,i,j,K=release(x,p)
    for q in [.35,2.3]:
     z=wave(H,i,j,K,q,.5);rows.append([N,p,seed,mode,q,*map(float,z)])
    if N==96 and p==2 and seed==17 and mode=='anneal':print('refine',wave(H,i,j,K,2.3,.25),flush=True)
print(json.dumps(rows))
```
