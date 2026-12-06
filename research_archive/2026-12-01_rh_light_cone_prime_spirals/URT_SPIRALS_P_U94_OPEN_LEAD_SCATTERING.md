# P-U94 — open-lead wave scattering through released helical structures
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (numerical model only). Independent physics lane. Preflight: root AGENTS, beginnings of research state/log/protocol/continuity, BOARD and URT_SPIRALS, pinned and live P-U93 (a11a101ff0960f0e443eb252a0dde4aba7093b3c). Incomplete archive and CI retrieval; no claim of novelty. No protected or peer files modified. User physics directive supersedes Cathedral queue.

Hypothesis: the low-frequency penetration of P-U93 reflects real transmission through a grown structure, rather than reflections from finite ends or a signed local energy partition. Independently grown, then relaxed angular geometry, same physical model and controls as P-U93. No primes, zeta or golden target encoded. 54 relaxations, 108 open scattering spectra of 2001 samples, 12 refined spectra of 8001 samples, two matched uniform-chain controls (1001 samples each), 14 independent direct-solve checks. Executed in container Python (NumPy 2.3.5, SciPy 1.17.0, Numba 0.65.1), OPENBLAS_NUM_THREADS=1. Reproduction source below uses identical prior growth/release definitions from pinned U93, rather than the specialized equivalent copied functions of the executed script. It prints full rows; archived version itself not rerun.

Each unit-mass sample H is normalized by tr(H)/N. Couple each endpoint with spring stiffness k to a semi-infinite, unit-mass nearest-neighbour lead of stiffness k, with k=.5 or 1. Lead passband 0<omega<2 sqrt(k). Leads and contacts identical for every preparation, though internal impedance is not matched. The lead surface self-energy for squared frequency z is s=(z-2k-i sqrt(4k^2-(omega^2-2k)^2))/2 in the band (infinitesimal positive imaginary regulator added to z). Effective resolvent G=[zI-H-(k+s)D]^-1, D projects onto endpoints. Gamma=-2 Im s; energy transmission T=Gamma^2 |G_1N|^2; reflection R=|1-i Gamma G_11|^2. At zero regulator, Hermiticity of H and Im self-energy identity yield R+T=1. The actual numerical regulator is 1e-12 in squared frequency units; it introduces negligible absorption in sampled audit cases. The inverse is computed by rank-two endpoint update of resolvent of H+kD. No signed interior energy assignment or reflecting boundary is involved.

## Measurements
Frequency bins in omega/sqrt(k): [.01,.2), [.2,.5), [.5,1), [1,1.5), [1.5,1.99). Means over equally spaced frequency samples, then three seeds per cell. Entries are [anneal,shuffle,greedy] band means for N=288:
| p | lead k | low | low-mid | mid | upper-mid | upper |
|---|---|---|---|---|---|---|
|2|.5|.91729,.79130,.91885|.85643,.12830,.91767|.26387,.00528,.86353|.03088,.00004,.50160|.01854,.00000,.33299|
|2|1|.96980,.63567,.99249|.69318,.04226,.95723|.06420,.00035,.57777|.01219,.00000,.17662|.00000,.00000,.00000|
|4|.5|.91428,.83668,.89822|.74979,.27355,.88841|.12285,.01265,.82092|.00063,.00001,.44094|.00000,.00000,.32751|
|4|1|.95864,.78006,.98531|.50067,.10848,.93319|.01239,.00199,.50999|.00000,.00000,.16681|.00000,.00000,.00000|

Low-mid means by length (N=96,192,288):
| p,k | anneal | shuffle | greedy |
|---|---|---|---|
|2,.5|.89297,.86328,.85643|.69374,.32714,.12830|.91597,.91825,.91767|
|2,1|.84715,.72606,.69318|.47853,.12867,.04226|.95834,.95700,.95723|
|4,.5|.84306,.79651,.74979|.57766,.28609,.27355|.89313,.89002,.88841|
|4,1|.72603,.60507,.50067|.38093,.13380,.10848|.93539,.93362,.93319|

All matched uniform reference values within 1e-7 of unity; no T>1 in main samples. Max absolute band-mean change on 4x frequency refinement: .0026947694 (seed 17, N288 only). Direct audit agreement 2.743e-14, R+T residual 3.900e-9, reciprocity residual 2.140e-14. Initial direct audit using scipy solve automatic structure detection failed R+T (residual 2.3742; returned real diagonal at two high frequencies); explicit general complex solve corrected it and independent conservation assertion passed. Primary rank-two spectra unchanged. Do not use default solver for this complex symmetric, non-Hermitian resolvent.

## Interpretation / manager handoff
P-U93 transport trend survives replacing reflecting ends with open leads and varying lead impedance. At N288,p2,k=.5, low-mid transmission .85643 vs .12830 (6.68x); p4 likewise .74979 vs .27355 (2.74x). Greedy control generally transmits better. This is ordinary correlation-dependent scattering, not evidence specific to golden geometry. Suppression at high frequency can be due to mismatch/evanescence as well as disorder; no localization exponent established. Three seeds per condition, finite device, external growth parameters, angular-only harmonic approximation, unmatched contact impedance, no measured golden fraction this cycle, finite frequency resolution and limited audit. Frequency bins across different k do not represent identical absolute frequencies. No independent log-arithmetic spectral diagnostic executed this run; no RH connection established. No substantial discovery or decisive falsification of the physical RH hypothesis. Next: remove imposed deposition geometry and test a genuinely autonomous dynamical model, or test a spectral statistic with preregistered arithmetic and generic controls, not additional transport sweeps alone. Manager independent audit requested. Schedules and prior evidence unchanged.

## Reproduction
Extract Python block into u94.py and run OPENBLAS_NUM_THREADS=1 python u94.py. Full numerical rows printed on execution. Prior definitions are from pinned U93, equivalent to specialized executed code.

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

def trans(H,k):
    N=len(H);D=H.copy();D[0,0]+=k;D[-1,-1]+=k
    w,Q=eigh(D);a=Q[0];b=Q[-1]
    def f(om):
        z=om**2+1e-12j
        s=(z-2*k-1j*np.sqrt(np.maximum(0,4*k*k-(om**2-2*k)**2)))/2
        R=1/(z[:,None]-w[None,:]);g11=R@(a*a);g22=R@(b*b);g12=R@(a*b)
        den=(1-s*g11)*(1-s*g22)-s*s*g12*g12
        return (-2*s.imag)**2*abs(g12/den)**2
    return f

def chain(N,k):
    return np.diag(np.r_[k,np.full(N-2,2*k),k])-np.diag(np.full(N-1,k),1)-np.diag(np.full(N-1,k),-1)

def run():
    rows=[];ref=[];worst=0
    for k in [.5,1.]:
        t=trans(chain(96,k),k)(np.linspace(.01,1.99,1001)*np.sqrt(k))
        assert max(abs(t-1))<1e-7
    for N in [96,192,288]:
      for p in [2,4]:
       for seed in [17,91,223]:
        a,_=grow(.64,p,72,48,N,seed,0,80);g,_=grow(.64,p,72,48,N,seed,1,80)
        rng=np.random.default_rng(seed);d=np.angle(np.exp(1j*np.diff(a)));rng.shuffle(d);s=np.r_[a[0],a[0]+np.cumsum(d)]
        for mode,x in [('anneal',a),('shuffle',s),('greedy',g)]:
          H,*_=release(x,p)
          w=eigh(H,eigvals_only=True);assert w[0]>-1e-8 and w[1]>1e-8
          H/=np.trace(H)/N
          for k in [.5,1.]:
            f=trans(H,k);om=np.linspace(.01,1.99,2001)*np.sqrt(k);t=f(om)
            assert np.isfinite(t).all() and t.min()>=0 and t.max()<1+1e-7
            worst=max(worst,max(t)-1)
            bins=[(.01,.2),(.2,.5),(.5,1),(1,1.5),(1.5,1.99)]
            def stats(om,t):
                return [float(np.mean(t[(om/np.sqrt(k)>=l)&(om/np.sqrt(k)<r)])) for l,r in bins]
            z=stats(om,t);rows.append([N,p,seed,mode,k,z])
            if seed==17 and N==288:
                om2=np.linspace(.01,1.99,8001)*np.sqrt(k);t2=f(om2);ref.append([N,p,seed,mode,k,z,stats(om2,t2)])
    print(json.dumps({'rows':rows,'refine':ref,'max_excess':worst}))

def audit():
    from scipy.linalg import solve
    a,_=grow(.64,2,72,48,96,17,0,80)
    H,*_=release(a,2);H/=np.trace(H)/len(H)
    errs=[];cons=[];recip=[]
    for k in [.5,1.]:
     f=trans(H,k)
     for y in [.031,.17,.39,.87,1.31,1.77,1.95]:
      om=y*np.sqrt(k);z=om**2+1e-12j;s=(z-2*k-1j*np.sqrt(4*k*k-(om**2-2*k)**2))/2;gam=-2*s.imag
      A=z*np.eye(len(H))-H;A[0,0]-=k+s;A[-1,-1]-=k+s
      B=np.eye(len(H))[:,[0,-1]];G=solve(A,B,assume_a="gen")
      t=gam**2*abs(G[-1,0])**2;r=abs(1-1j*gam*G[0,0])**2
      errs.append(abs(t-f(np.array([om]))[0]));cons.append(abs(r+t-1));recip.append(abs(G[-1,0]-G[0,1]))
    print('direct agreement',max(errs),'energy flux residual',max(cons),'reciprocity',max(recip))
    assert max(errs)<1e-7 and max(cons)<1e-7 and max(recip)<1e-7

if __name__=='__main__':run();audit()

```
