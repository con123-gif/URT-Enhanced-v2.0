# C127 — M123 full joint angular-momentum shell and physical-core control (2026-12-06)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic result and executed local numerical check. P1/G1 remain open. Certification handoff to manager: BOARD.md blob 0379e471d3aada0118936fd15370214a37aac1ce, M123. C125 and C126 preserved. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected (leading sections for native Cathedral records); Cathedral CI summary 62fe8811 (21:49:46Z, ce1f5fc) predates this result. Independent RH lane, not native Cathedral; no gate, workflow, old research or schedule edits. Full historical retrieval incomplete.

## Hypothesis and prediction

Does the ideal fixed angular-momentum density and its tunable power tail persist when actual physical pair distances have a nonzero hard core? This is the manager's M123 certification assignment, not another isolated orbit or local collision asymptotic. Equal masses, COM removed, planar three-body reciprocal log forces, G=1 and E=0 in reference units. Normalize joint shell by 4 pi sqrt(2) times area(S3). From the manager coarea derivation, the normalized density J(L)=mean_n Rm^3 integral exp(-3t) sqrt((t-L^2 exp(2t)/(2 Rm^2))_+) dt, t=-log(R/Rm), Rm=exp(-U(n)). A physical hard-core constraint r_ij>=b for all pairs restricts t<=log(Rm min d_ij/b), with d_ij the normalized shape distances. This is a restricted phase-space density; specular elastic collision would be a possible hard-core dynamics, not simulated. Angular integration covers all three collision circles by assigning each point to its unique closest-pair sector (ties measure zero; chart and area test from C126). Integrate full angular domains, not merely a small-u approximation. Compute the radial square-root integral with both turning points, not the manager's fixed small-a approximation; also compare with that approximation separately.

Exact bound for a finite physical core b<1: sum r_ij^2=3R^2, hence largest separation >=R and second largest >=R/2 by triangle inequality. If smallest pair has normalized coupling h, then V >= h log b + (1-h) log(R/2), so R<=2 b^(-h/(1-h)). Also V>=log b and |p|<=sqrt(-2 log b). Consequently |L|<=max_i(2 b^(-h_i/(1-h_i))) sqrt(-2 log b). This bound is sufficient and deliberately loose, not the actual support edge. All angular-momentum moments at fixed b are finite since configuration and momentum support are bounded; density can be bounded via coarea and R bounded away from zero. Thus the ideal infinite-variance prediction is a singular physical-core limit, not a universal instability of finite systems. An ordinary positive homogeneous confining power-force law is a separate analytic control with bounded q,p even without core (M122/M123); numerical power and random controls below vary log bond strengths. No primes, zeta amplitudes, or fitted constants used.

## Executed local certificate

Python/NumPy/SciPy in container, 108 full three-sector density evaluations (4 profiles x (5 ideal L x 3 numerical variants + 2 cores x 3 L x 2 resolutions)). Angular/radial resolutions (20,36) vs (40,72); small-a approximation separately switched on at high resolution. All programmed assertions passed. SciPy emitted an IntegrationWarning about extremely bad integrand behavior at some points during power-profile evaluation; no rigorous absolute quadrature error claimed. Cross-resolution agreement, small-a comparison and asymptotic checks are not substitutes for interval quadrature. Fixed radial truncation t=35 has pointwise omitted F <= integral_35^infinity exp(-3t)sqrt(t)dt; ideal angular tail truncated at exponent at least 40. Extremely small a uses log-domain upper-root iteration and negligible lower root, not exact interval arithmetic. Core angular cutoff below support from C126 argument. No actual sampled dynamics, smooth finite core, lab or independent CI replay. All parameters, seed, tolerances, L samples and core choices investigator-selected.

Normalized J(L) at L=0,.5,2,8,32:
- uniform: .312730923970, .178234616357, .00257138414626, .0000401736387692, .000000627713950546; measured tail slope -2.999999029 vs -3.
- inverse-index power bonds: .491765217272, .355126196916, .113945008712, .0451612124173, .0179220969107; slope -.666672387 vs -2/3.
- seeded random: .328184883732, .193381680988, .00818558465084, .000619483798925, .0000493898001254; slope -1.824390759 vs -1.820430604.
- between thresholds (.6,.2,.2): .790195867442, .652395262914, .375890914004, .236709680363, .149117229402; slope -.333335873 vs -1/3.

Physical core b=.1 and .01 respectively, J(.5), J(2):
- uniform: (.150954522989,0), (.177148795248,.001800393044)
- power bonds: (.253383469060,.030457934232), (.339588909221,.098677023270)
- random: (.161482241154,0), (.191827840583,.006946831360)
- between: (.359845601552,.099260716944), (.560729199687,.284478154476).
All 8 finite-core evaluations above analytic L bound returned exactly zero at both resolutions. Numerical zeros within loose bound are not certified support edges. Max combined mesh discrepancy 2.811499921762106e-10 (relative for ideal, normalized absolute for core); max relative small-a approximation discrepancy 1.3988810110276972e-14. No supercritical fixed-L quadrature (analytic divergence already M123). No discovery of arithmetic spectrum or fundamental RH physical law. Manager handoff: full joint shell supports M123 within scope, finite physical core removes ideal infinite-tail extrapolation. Retire static ensemble as direct temporal arithmetic generator per M123; no notification warranted.

## Reproduction (executed Python, standalone)

```python
import numpy as np
from scipy.special import roots_legendre,lambertw,gamma,gammainc
from scipy.integrate import quad
from functools import lru_cache
F0=gamma(1.5)/3**1.5
@lru_cache(None)
def nodes(n):
    x,w=roots_legendre(n);return x,w

def radial(loga,tcap,n,approx):
    tcap=np.broadcast_to(tcap,loga.shape)
    out=np.zeros_like(loga); mask=(loga < -np.log(2)-1)&(tcap>0)
    if approx:
        low=mask&(loga<np.log(1e-12));out[low]=F0*gammainc(1.5,3*tcap[low]);mask &= ~low
    la=loga[mask]
    if not len(la):return out
    lo=np.zeros_like(la);hi=np.zeros_like(la)
    safe=la>-650
    lo[safe]=-lambertw(-2*np.exp(la[safe]),0).real/2
    hi[safe]=-lambertw(-2*np.exp(la[safe]),-1).real/2
    hi[~safe]=-la[~safe]/2
    for _ in range(10):hi[~safe]=(np.log(hi[~safe])-la[~safe])/2
    hi=np.minimum(np.minimum(hi,tcap[mask]),35.)
    span=np.maximum(hi-lo,0.)
    x,w=nodes(n);theta=(x+1)*np.pi/4
    t=lo[:,None]+span[:,None]*np.sin(theta)**2
    jac=span[:,None]*np.sin(2*theta)
    rad=np.maximum(t-np.exp(la[:,None]+2*t),0)
    out[mask]=np.sum(w*jac*np.exp(-3*t)*np.sqrt(rad),axis=1)*np.pi/4
    return out

def sector(h,i,L,core,na,nr,approx=False):
    h=np.roll(h,-i); x,w=nodes(na); slope=1-1.5*h[0]
    if core==0 and slope<=1e-12:return np.inf
    if core:
        zmin=min(-60.,2*np.log(core)/(1-h[0])-10)
    else:zmin=-max(60.,40/slope)
    def integrand(z):
        u=np.exp(z);b=np.sqrt(3*u*(1-u));A=1.5-u
        lo=np.arccos(np.clip((1.5-3*u)/b,0,1));width=np.pi-2*lo
        c=np.cos(lo+(x+1)*width/2)
        logs=np.stack((np.full(na,np.log(2)+z),np.log(A+b*c),np.log(A-b*c)))
        lr=-.5*(h@logs);cap=lr+.5*logs[0]-np.log(core) if core else np.full(na,np.inf)
        weight=np.exp(z+3*lr)
        if L==0: val=F0*gammainc(1.5,3*np.maximum(cap,0))
        else:val=radial(2*np.log(abs(L))-np.log(2)-2*lr,cap,nr,approx)
        return width/(2*np.pi)*np.dot(w,weight*val)
    cuts=np.unique(np.r_[zmin,np.arange(np.ceil(zmin/10)*10,-1,10),np.log(.25),np.log(.5)])
    return sum(quad(integrand,a,b,epsabs=2e-11,epsrel=3e-7,limit=100)[0] for a,b in zip(cuts[:-1],cuts[1:]))

def full(h,L,core,na,nr,approx=False):
    h=np.array(h)/sum(h)
    return sum(sector(h,i,L,core,na,nr,approx) for i in range(3))

def lbound(h,b):
    h=np.array(h)/sum(h)
    return max(2*b**(-h/(1-h)))*np.sqrt(-2*np.log(b))

if __name__=='__main__':
    rng=np.random.default_rng(123)
    profiles={'uniform':[1,1,1],'power':[1,.5,1/3],'random':rng.uniform(.7,1.3,3),'between':[.6,.2,.2]}
    maxmesh=maxapprox=0.
    for k,h in profiles.items():
        vals=[]
        for L in [0.,.5,2.,8.,32.]:
            a=full(h,L,0,20,36);b=full(h,L,0,40,72);c=full(h,L,0,40,72,True)
            err=abs(a/b-1);ap=abs(c/b-1);maxmesh=max(err,maxmesh);maxapprox=max(ap,maxapprox)
            assert err<2e-4 and ap<2e-5,(k,L,a,b,c,err,ap)
            vals.append(b)
        assert np.all(np.diff(vals)<0)
        power=3-2/(max(h)/sum(h));slope=np.log(vals[-1]/vals[-2])/np.log(4)
        print(k,'ideal',vals,'tail slope',slope,'pred',power,flush=True)
        assert abs(slope-power)<.1
        for core in [.1,.01]:
            Lb=lbound(h,core)
            for L in [.5,2.,Lb*1.01]:
                a=full(h,L,core,20,36);b=full(h,L,core,40,72)
                err=abs(a-b)/max(1,abs(b));maxmesh=max(err,maxmesh);assert err<2e-4
                if L>Lb: assert a==b==0
                else: assert b<=vals[[.5,2.].index(L)+1]+1e-7
                print(k,'core',core,'L',L,'bound',Lb,'density',b,flush=True)
    print('maxmesh',maxmesh,'maxapprox',maxapprox,flush=True)
```
