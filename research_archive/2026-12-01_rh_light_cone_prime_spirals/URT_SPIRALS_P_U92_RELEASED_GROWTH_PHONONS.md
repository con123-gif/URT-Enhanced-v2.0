# P-U92 — reciprocal release of thermally deposited helices
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (numerical model only). U90 live file read (including original JS source); U91 exact commit a942473d1421dfbdc26e41821d05527130ae3640 read. AGENTS, research state, log, protocol, continuity, BOARD and URT_SPIRALS openings read. CI PASS at 23:07 UTC for e0567c5 predates this calculation. Historical tails and other archives incomplete. User's independent physics directive takes precedence over Cathedral queue; no protected files, schedules or earlier evidence changed.

Hypothesis: thermally grown near-golden local order may survive reciprocal release and produce a distinct collective wave spectrum without encoding arithmetic. This extends U91's uniform reference helices to actual U90 growth dynamics. Reimplemented U90 LCG and continuous-time nearest-neighbor Metropolis deposition in Python/Numba; the two original long-anneal h=.64,p=2 seeds 17,91 match event counts (579939,581678), diffraction (0.3136073309,0.3140101449) and near-golden fractions (.8,.8947368421). Four seeds in every group now, N=144, G=72, M=48. Compare 20/80 time annealing, global greedy, random, and shuffled signed increments from anneal80 (preserves increment multiset, not end energies). Generic power-law exponents 2,4; h=.32,.64. No zeta, primes or golden target in growth or relaxation. Golden angle used only as diagnostic.

Upon release use open-chain reciprocal Hamiltonian H/E*=sum dot(theta)^2/2 + sum_{i<j,j-i<=M} D_ij^(-p/2), D_ij=(h(j-i))^2+2-2cos(theta_j-theta_i), time tau=t sqrt(E*/I). Free angular ends, fixed axial/radial constraints; unlike U91, no imposed total twist. Pair forces conserve angular momentum; isolated dynamics conserves energy exactly analytically. Here relaxation is a numerical energy minimization (not an isolated time evolution and not physical cooling kinetics); energy lost to an unspecified bath. Equilibrium wave frequencies computed only after minimization. Hessian K_ij=-p cos(d)D^(-p/2-1)+p(p+2)sin²(d)D^(-p/2-2); off-diagonal -K, diagonal sum K. Initial Hessian negative directions are curvature diagnostics, NOT normal modes of nonstationary configurations. IPR=sum |v_i|^4, 1/N extended uniform, 1 single-site. For ordinary open acoustic chain f10/f1 near 10; diagnostic only, not prime spectral test.

Executed 60 minimizations and 120 symmetric eigendecompositions in container, numpy/scipy/numba, OPENBLAS_NUM_THREADS=1. 8,577,727 thermal transitions; all optimizer success flags true; maximum absolute gradient 9.03005e-7 (numerical near-stationarity); no eigenvalues below -1e-8 after release, exactly one zero mode per case (check receipts), all energy nonincrease, row sum, gradient finite-difference checks passed. No dynamic conservation measurement in this run. Mean results over four seeds (initial/final diffraction peak, initial/final fraction within 3 degrees of golden, high-band IPR after release, f10/f1):
h=.64,p=2
anneal20 .159011/.160236, .444737/.342105, .194441, 9.938893
anneal80 .472916/.440260, .860526/.739474, .110692, 9.963285
greedy .977015/.977610, 1/.947368, .014100, 9.930334
random .058523/.113730, .055263/.213158, .282382, 9.747330
shuffled80 .214288/.137155, .839474/.107895, .209303, 10.054410
h=.64,p=4
anneal20 .139520/.141443, .378947/.226316, .197878, 10.012471
anneal80 .282599/.317377, .605263/.171053, .204896, 9.903750
greedy 1/.993976, 1/.010526, .015206, 9.916165
random .058523/.097019, .055263/.197368, .294061, 9.777358
shuffled80 .160752/.168930, .631579/.152632, .264231, 9.844349
h=.32,p=2
anneal20 .079495/.104931, .105263/.065789, .210033, 10.907020
anneal80 .098317/.113442, .168421/.078947, .166938, 10.497002
greedy .998573/.996077, 1/.010526, .015713, 9.907489
random .058523/.086328, .055263/.023684, .269306, 10.130440
shuffled80 .149545/.099268, .147368/.052632, .272046, 10.599603

Interpretation: for h=.64,p=2 anneal80, shuffling destroys released coherence despite nearly identical starting local golden fraction (tail histogram not exactly preserved because full-chain shuffle). High-frequency mode concentration changes strongly with preparation; low modes similar extended IPR ~.0104-.0168. The p=4 and narrow h=.32 greedy controls retain diffraction but lose near-golden angle almost entirely upon reciprocal release; coherence and golden pitch are independent. Anneal80 h=.64,p=2 individual final diffraction .314474,.272517,.904856,.269192; high IPR .156768,.087101,.090728,.108172. No statistical significance claim. This does not establish an independently generated logarithmic spectrum, 1/4 energy threshold, RH mechanism or golden tunnel. Finite angular-only model, finite interaction cutoff, local minimization, grid, arbitrary parameters, small seed count, no size convergence or actual dynamical transport, no physical validation. Eigenvector IPR is not a proven transport localization length. Next: test actual wavepacket transmission through released histories against stiffness-matched shuffled controls, with size scaling and energy flux accounting, only if this adds physical discrimination. Manager handoff: audit U90 replay and note distinction between local order, global coherence, and high-mode concentration. No routine notification.

## Executable reproduction (Python; actual sandbox code)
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

def geom(x):
    tail=x[-96:]; d=np.angle(np.exp(1j*np.diff(tail)))
    peak=float(np.max(np.abs(np.fft.fft(np.exp(1j*tail),512))**2)/len(tail)**2)
    close=float(np.mean(abs(abs(d)*180/np.pi-GOLD)<=3))
    return peak,close

def test(h,p,M,x0):
    N=len(x0);i,j=np.triu_indices(N,1);m=j-i<=M;i=i[m];j=j[m];h2=(h*(j-i))**2
    def eg(x):
        d=x[j]-x[i];D=h2+2-2*np.cos(d);g=-p*np.sin(d)*D**(-p/2-1)
        grad=np.bincount(j,g,minlength=N)-np.bincount(i,g,minlength=N)
        return float(np.sum(D**(-p/2))),grad
    def spec(x):
        d=x[j]-x[i];D=h2+2-2*np.cos(d)
        K=-p*np.cos(d)*D**(-p/2-1)+p*(p+2)*np.sin(d)**2*D**(-p/2-2)
        H=np.zeros((N,N));H[i,j]=-K;H[j,i]=-K;H[np.diag_indices(N)]=-H.sum(1)
        assert np.max(abs(H.sum(1)))<1e-10
        v=np.random.default_rng(777).normal(size=N);eps=1e-5
        assert np.max(abs(H@v-(eg(x+eps*v)[1]-eg(x-eps*v)[1])/(2*eps)))<1e-6*max(1,np.max(abs(H@v)))
        w,Q=eigh(H);return w,Q
    E0,g0=eg(x0);w0,_=spec(x0)
    r=minimize(eg,x0,jac=True,method='L-BFGS-B',options={'gtol':1e-10,'ftol':1e-15,'maxiter':6000,'maxcor':30})
    x=r.x;E,g=eg(x);w,Q=spec(x)
    assert E<=E0+1e-9 and abs(g.sum())<1e-9
    tol=1e-8;pos=w>tol;f=np.sqrt(w[pos]);ipr=np.sum(Q[:,pos]**4,axis=0)
    out=dict(E0=E0/N,E=E/N,g0=float(np.max(abs(g0))),g=float(np.max(abs(g))),neg0=int(np.sum(w0<-tol)),neg=int(np.sum(w<-tol)),zero=int(np.sum(abs(w)<=tol)),peak0=geom(x0)[0],close0=geom(x0)[1],peak=geom(x)[0],close=geom(x)[1],lowIPR=float(np.mean(ipr[:10])),highIPR=float(np.mean(ipr[-10:])),f1=float(f[0]),fmax=float(f[-1]),ratio=float(f[9]/f[0]),nit=r.nit,success=bool(r.success))
    return out

def main():
    rows=[];N=144;M=48
    for h,p in [(.64,2),(.64,4),(.32,2)]:
      for seed in [17,91,223,991]:
        a20,e20=grow(h,p,72,M,N,seed,0,20);a80,e80=grow(h,p,72,M,N,seed,0,80)
        gr,_=grow(h,p,72,M,N,seed,1,20);ra,_=grow(h,p,72,M,N,seed,2,20)
        rng=np.random.default_rng(seed);ds=np.diff(a80);rng.shuffle(ds);sh=np.r_[a80[0],a80[0]+np.cumsum(ds)]
        for mode,x,ev in [('anneal20',a20,e20),('anneal80',a80,e80),('greedy',gr,0),('random',ra,0),('shuffled80',sh,0)]:
          z=test(h,p,M,x);z.update(h=h,p=p,seed=seed,mode=mode,events=ev);rows.append(z)
    print(json.dumps(rows))
if __name__=='__main__':main()
```
