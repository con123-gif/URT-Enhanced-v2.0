# AS121 — Fibonacci wave scattering and causal front (2026-12-06)

Arithmetic Spectrum lane, manager handoff. Continue AS120 c6fd7c3dedb87725236bd407658f3d50f3a9e2c1. AGENTS.md and opening portions of state/log/protocol/continuity read. Cathedral summary PASS run 47681148617 at 87c474b, not this experiment. No Cathedral gate changes. Spaces listing empty; repository is shared checkpoint. Historical archive review incomplete. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact model statements; finite evidence for the transmission observable. No substantial new fundamental discovery.

Hypothesis: locally generated Fibonacci geometry might cause logarithmic frequency counting without arithmetic frequencies. Independently choose a lossless nondispersive nonmagnetic dielectric stack at normal incidence, vacuum leads; n_A=1.45, n_B=sqrt(4.5), Fibonacci substitution A->AB, B->A, with no prime/zeta input. Golden ratio is encoded only in the chosen geometric substitution, not emergent as a physical law. Compare matched-composition shuffles (seeds 17,43,89), repeating ABAAB motif with terminal composition corrections, homogeneous mean index and a quadratic graded index. Two geometries: equal physical thickness d0, equal optical thickness n_j d_j=d0. Dimensionless frequency k=omega*d0/c, dimensionless length d_j/d0, time c*t/d0. Preselect count of all closed Dirichlet modes versus optical path Weyl count, open transmission peaks with height >=.5 and prominence >=.1 in [0,4pi),[4pi,8pi),[8pi,16pi], mean transmission and fraction T<.1. No fitted frequency axis, no direct zeta comparison after failure of counting prerequisite.

Exact: Maxwell's scalar equation E''+k²n²E=0 with continuity of E and E' has transfer matrix in (E,H) [[cos, i sin/n],[i n sin,cos]], phase k*n*d. Unit determinant and flux preservation imply T+R=1. Equal optical thickness implies each matrix changes sign under k->k+pi, giving exact periodic T and R for ANY sequence, including Fibonacci and shuffles. Hence no asymptotically increasing density of transmission peaks in this model. For closed Dirichlet cavity use Prüfer angle arg(E'/kn+iE), initially zero. Within a layer it advances k*n*d, at an interface it changes by at most arcsin(|n_next-n_prev|/(n_next+n_prev)) (rescaling the real component, maximize the angle between the original and scaled vectors). Sturm oscillation gives N(k)=floor(theta_final/pi), counting positive eigenfrequencies <=k. Thus |N(k)-k sum(n*d)/pi| <= 1+sum(interface angular bounds)/pi. Fixed finite geometry yields linear frequency counting, not k log k, even with hierarchical order. This does not exclude infinite-volume limits, dispersion or other geometries. For a causal nondispersive pulse, the earliest transmitted front has time sum(n*d), and its single-pass power ratio is product of interface power transmission 4*n_i*n_j/(n_i+n_j)^2, including vacuum leads. All reflected paths arrive later (strict positive thickness). Same optical length does not fix transmitted front amplitude. This is a falsifiable independent pulse measurement, but an established optics mechanism. Reference for Fibonacci multilayer experimental context: https://doi.org/10.1103/PhysRevLett.72.633 and https://doi.org/10.1103/PhysRevLett.90.055501.

Executed 42 configurations (3 lengths, 7 sequences, 2 thickness rules), 84 frequency sweeps on 65,537 and 131,073 points, plus 252 closed counts and 86,016 independent endpoint-sign comparisons before excluding near-zero endpoints. Python/NumPy/SciPy sandbox. All final assertions passed. Max flux error 4.196643033083092e-14; optical-period error 6.5500938006834986e-12; mean transmission refinement difference 2.2514194975786772e-5. All closed counts within exact bound. Endpoint sign check confirms parity only, not independent full eigenvalue enumeration. Peak count refinement differed by up to 11 per band; peak counts are grid-dependent descriptive data, not certified totals. Initial proposed balanced periodic control was replaced by short motif with terminal defects before final run because balanced mechanical ordering resembles Fibonacci. No tolerances relaxed.

N=89 equal physical thickness, fine grid results (peak counts per band; mean T; closed count at 128.123pi; front power):
fib [447,450,897]; .575471924; 19458; .075564870
uniform [607,607,1215]; .872423053; 19458; .868372035
period5_defects [501,509,1011]; .651550450; 19458; .080872866
power2 [596,596,1193]; .844876120; 19100; .841130033
random17 [326,339,656]; .404938524; 19458; .222341681
random43 [324,328,648]; .384940016; 19458; .193326442
random89 [336,349,681]; .415713844; 19458; .133822748
Matched-composition front arrival 151.874891681 time units; graded control 149.078995023. Equal optical Fibonacci peak counts [288,288,576]; mean T .560064332; closed count 11403, versus Weyl prediction 11402.947. At equal physical Fibonacci, count/Weyl=.999965735 and exact error bound 5.032899 modes. Equal optical front time 89 for all. Fibonacci does not generate arithmetic counting; control peak counts and front powers distinguish actual propagation but not RH. Fixed finite nondispersive model, chosen indices and substitution, three random seeds, one graded control not composition matched, no measured pulse or dispersion, no independent CI or lab validation. No claim of novelty or RH proof. Next: test genuine scale-free network limit with a physically specified resource scaling and independent propagation observable, instead of increasing fixed-stack resolution indefinitely.

Reproduce (Python, numpy, scipy; executable code below; full 42-row JSON emitted):
~~~python
import numpy as np
from scipy.signal import find_peaks
import json

def phase_count(k,n,d):
    q=np.zeros_like(k,dtype=float)
    for j in range(len(n)):
        if j:
            a=n[j-1]/n[j]; s=np.sin(q); c=np.cos(q)
            q+=np.arctan2((1-a)*s*c,s*s+a*c*c)
        q+=k*n[j]*d[j]
    return np.floor(q/np.pi+1e-10).astype(int)

def scattering(k,n,d):
    a=np.ones_like(k,dtype=complex); b=np.zeros_like(a); c=b.copy(); e=a.copy()
    for z,l in zip(n,d):
        C=np.cos(k*z*l); S=1j*np.sin(k*z*l)
        a,b,c,e=C*a+S*c/z,C*b+S*e/z,S*z*a+C*c,S*z*b+C*e
    den=a+e-b-c
    return 4/abs(den)**2,abs((c+e-a-b)/den)**2

def run():
    rows=[]; errors=dict(flux=0.,period=0.,mean=0.,count_bound=0.)
    A,B=1.45,np.sqrt(4.5); x,y='A','AB'
    while len(y)<89: x,y=y,y+x
    for N in (34,55,89):
        w=np.array([A if v=='A' else B for v in y[:N]])
        m=w.mean(); lo=w.min(); hi=w.max()
        period=np.resize(np.array([A,B,A,A,B]),N); delta=int(np.sum(period==B)-np.sum(w==B))
        if delta>0: period[np.flatnonzero(period==B)[-delta:]]=A
        if delta<0: period[np.flatnonzero(period==A)[delta:]]=B
        models={'fib':w,'uniform':np.full(N,m),'period5_defects':period}
        p=np.linspace(0,1,N)**2; models['power2']=lo+(hi-lo)*p
        for seed in (17,43,89): models['random'+str(seed)]=np.random.default_rng(seed).permutation(w)
        for kind,n in models.items():
            for geometry,d in [('physical',np.ones(N)),('optical',1/n)]:
                k=np.linspace(0,16*np.pi,65537); fine=np.linspace(0,16*np.pi,131073)
                T,R=scattering(k,n,d); Tf,Rf=scattering(fine,n,d)
                errors['flux']=max(errors['flux'],float(np.max(abs(Tf+Rf-1))))
                errors['mean']=max(errors['mean'],float(abs(T.mean()-Tf.mean())))
                if geometry=='optical': errors['period']=max(errors['period'],float(np.max(abs(Tf[8192:]-Tf[:-8192]))))
                def obs(k,T):
                    peaks,_=find_peaks(T,height=.5,prominence=.1)
                    bands=np.histogram(k[peaks],bins=np.pi*np.array([0,4,8,16]))[0]
                    return bands.tolist(),float(T.mean()),float(np.mean(T<.1))
                counts=phase_count(np.pi*np.array([4.123,8.123,16.123,32.123,64.123,128.123]),n,d)
                K=np.pi*np.array([4.123,8.123,16.123,32.123,64.123,128.123]); pred=K*np.dot(n,d)/np.pi
                bound=1+np.sum(np.arcsin(abs(np.diff(n))/(n[1:]+n[:-1])))/np.pi
                errors['count_bound']=max(errors['count_bound'],float(np.max(abs(counts-pred)-bound)))
                assert np.max(abs(counts-pred))<=bound+1e-8
                kk=np.linspace(.037,16*np.pi+.037,2048); E=np.zeros_like(kk); D=np.ones_like(kk)
                for z,l in zip(n,d):
                    C=np.cos(kk*z*l);S=np.sin(kk*z*l);E,D=C*E+S*D/z,-z*S*E+C*D
                ct=phase_count(kk,n,d); mask=abs(E)>1e-8
                assert np.all(np.sign(E[mask])==(-1.)**ct[mask])
                z=np.r_[1.,n,1.]; front=float(np.prod(4*z[:-1]*z[1:]/(z[:-1]+z[1:])**2))
                rows.append(dict(front_power=front,front_time=float(np.dot(n,d)),N=N,kind=kind,geometry=geometry,coarse=obs(k,T),fine=obs(fine,Tf),counts=counts.tolist(),count_ratios=(counts/pred).tolist(),bound=float(bound)))
    assert errors['flux']<1e-8 and errors['period']<1e-7 and errors['mean']<1e-3
    return dict(rows=rows,errors=errors)
if __name__=='__main__': print(json.dumps(run(),indent=2))
~~~
