# Causal double threshold notch and independent collocated pole/work control — 2026-12-02

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact source-selection identities, OPEN for continuum-certified error, laboratory identification and P1. Manager audit requested. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (4111064a, P-M20), PS15 (88fcf417), PS16 (e8f22080), PS12, AUDIT_PA17 (f48f3fdd). PS17 (9156373e) and PS17B (0b28bb88) discovered on attempted creates and preserved unchanged; their broadband responses overlap the broad-drive portion of this run. Distinct increment: causal double threshold notch and independent collocated pole residue/work measurement. Earlier full transcripts and unrelated Cathedral queues not recovered. No protected files, gates, workflows, schedules, board or earlier notes edited. No CI or laboratory claim.

Same PS15 q3 modular and q7 nonarithmetic Neumann half-Hecke triangles, curvature -1/ell^2, t=c_wave*t_phys/ell, H=1.25,J=4, c=(w/2)/Y=.4. Re p>0, z=sqrt(p^2+1/4) with Re z>0. Exterior constant mode sqrt(y/Y) exp(-z log(y/Y)) gives outward logarithmic derivative (1/2-z)/Y; higher modes give (1/2+b K'_z(b)/K_z(b))/Y, b=2pi n H. Spatial FEM PS15, C=K+p^2 M minus exterior DtN form. G(p)=c/(C00-b^T Cint^-1 b) for normalized collocated ring force/displacement, where b in Schur is coupling vector. Full model with transparent exterior retains visible discrete modes. Re[pG]>=0 for nonnegative Laplacian since Re[p/(p^2+lambda)]=Re(p)(|p|^2+lambda)/|p^2+lambda|^2; trace source or smooth collocated source limit. During force E'=c f u_t, after forcing conserved including exterior. Equal force is not equal work.

Broad balanced gamma drive g=t^9 exp(-t)/9! for t>=0, f=g'', F=p^2/(1+p)^10. Constant mode response (c/A)g(t), no secular drift. Direct positive Laplace contour inversion u(t) approx exp(s t) dw/pi Re sum_j' exp(i w_j t) G(s+i w_j)F(s+i w_j), dw=2pi/P, 0<=w_j<=W, half-weight endpoints. Infinite sum includes periodic alias copies of exponentially weighted causal signal, finite W separate error. Negative-time residual tests leakage. No uniform bound, no real-axis spectral window.

Distinct causal notch: g=t^13 exp(-t) cos(Omega t)/13!, t>=0, f=partial_t^2(partial_t^2+m^2)^2 g, m=.5, Omega=4.7 (from prior q7 physical resonance, controlled preparation not autonomous selection). Initial terms vanish. F2(p)=p^2(p^2+m^2)^2[(p+1-i Omega)^(-14)+(p+1+i Omega)^(-14)]/2. Cancels constant secular mode and imposes double zeros at p=+-im. For ordinary finite nonzero d0, local spectral density near threshold sqrt(2m)(omega-m)^(1/2)/d0^2 and F2(i omega)~-4m^4 ghat(im)(omega-m)^2 imply isolated branch endpoint amplitude t^(-7/2) instead of t^(-3/2). This is localized threshold contribution, not global asymptotic. On outgoing continuation near positive-frequency resonance, z continues to negative principal value when Re p<0 and Im p>m. Solve G^-1=0, r=1/(G^-1)'(p_p). Real pole prediction u_p=2Re[r F2(p_p) exp(p_p t)]. Independent complex solve, not fitting time series. No prime/zeta input. Same curvature q3/q7 and same-geometry source variation; earlier power/random controls preserved.

## Executed local results

Python NumPy/SciPy threadpoolctl 1. Nine completed grids, 7,769 positive-side solves (4*382+3*1019+2*1592), threshold and complex root solves additional. N16/24 each q3/q7 P400 W6 s=.025; N24 both P800 W8 s=.015 and P1000 W10 s=.012; q7 N36 P800 W8. PS15 FEM and Bessel truncation limitations apply.
q7 poles p and residues r:
N16 p=-.022797183084512663+4.720925314936508i, r=.004585631364846723-.0022407060319802725i, inverse residual 1.67e-11.
N24 p=-.02361967180898934+4.708252737511722i, r=.004826203788880372-.0022205170247571846i, residual 7.54e-12.
N36 p=-.024096017319379805+4.701894866026648j, r=.0049619990205114674-.0022128646151855914i, residual 5.56e-13.
Agree with PS15 same mesh, not continuum certification.

Broad force at t=[20,40,80,120,160,200], N24 P1000 W10:
q3 [2.10921015e-4,7.37118209e-4,1.27989375e-5,-1.05223773e-4,-5.57856276e-5,1.54776722e-5];
q7 [6.79061144e-4,2.31494326e-4,6.61070275e-6,-3.21662737e-5,-1.75282317e-5,4.57163671e-6].
Leading branch predictions q3 [-1.53372559e-3,4.94836846e-4,-3.98619579e-6,-9.70023167e-5,-5.00129675e-5,1.58750545e-5]; q7 [-4.74672427e-4,1.53146956e-4,-1.23368694e-6,-3.00212275e-5,-1.54785033e-5,4.91316742e-6]. Near carrier zero at t80 signed leading approximation poor; not evidence for extra mode. W8/W10 changes ~1e-9, negative time t=-20,-10 residual ~1e-11. Overlaps PS17, not a new discovery.

Narrow causal source RMS displacement N24 P1000 W10, dt=.25:
window | q3 RMS | q7 RMS | q7 relative RMS independent pole error
40..60 | 5.34255559e-5 | 17.51917502 | 2.068413e-5
60..100 | 2.05437779e-8 | 9.09722202 | 1.275529e-6
100..140 | 2.13144762e-8 | 3.53200875 | 2.204058e-6
140..180 | 2.47797554e-8 | 1.37131984 | 3.818743e-6.
q7 N36 P800 W8 RMS [17.45403921,8.95409696,3.40709673,1.29938651], relative errors [2.088406e-5,1.490392e-6,2.351036e-6,3.680630e-6]. N24 W8 q7 RMS [17.51917502,9.09722202,3.53200875,1.37131984], nearly same as W10. Mesh shifts pole and phase, independently predicted waveform accurate within each model. q3 tiny late signal cutoff-dependent (W8 ~1.6e-6..2.35e-6 RMS after t60), so no calibrated late ratio or exact absence of other modes. Coarse W6 false q3 late oscillations ~.02-.036 RMS and q7 pole errors up to .08: failed cutoff diagnostic preserved.

N24 W10 peak q3 33.77644215, q7 107.60934670. Max pre-onset [-20,0) magnitudes 2.75e-7,1.62e-7. Minimum Re(pG) .00389465,.01118540; q7 N36 W8 .01394460. Normalized work integral f u_t from 0..200 dt=.25 (omits common c): q3 95069.5037923, q7 1483026.4709909, q7 N36 1490370.4053346; common force peak 1192.41804. Positive work and cutoff stability, not independent full spatial energy check. Equal-work experiment can reduce q7 force by sqrt(95069.5/1483026.47)~.2532; relative pole error unchanged. Larger displacement is not gain.

Physical test: same geometry, calibrated ell,c_wave,H, ordinary balanced and double-threshold notched drives; measure force, velocity/work, real collocated displacement separately. Predict ordinary branch in both, weaker branch for second source, resolved q7 pole-dominated interval with rate ~.0241 c_wave/ell (N36), no comparable resolved q3 ringdown in this band. Control losses, cusp reflections, source uniformity, DC, notch depth, frequency/time resolution. No new fundamental law or independent arithmetic generation.

## Replay

Copy PS15 mesh assembly up to F1=F*ch, rename Bessel argument array z to arg including use in F. Replace nested solve/return (import scipy.sparse.diags):

~~~python
    def solve(p):
        z=np.sqrt(p*p+.25+0j)
        if p.real<0 and p.imag>.5:z=-z
        cc=np.cosh(z*t); d=.5-arg*(F1@cc)/(F@cc)
        diag=np.r_[np.zeros(ni),c/2*d,c*(.5-z)]
        C=K+p*p*M-diags(diag,format='csc')
        b=C[:-1,-1].toarray().ravel()
        v=spsolve(C[:-1,:-1],-b)
        return c/(C[-1,-1]+b@v)
    return solve
~~~

Actual run separate contour/pole copies, combined condition identical on used domains. Then:

~~~python
import numpy as np
from scipy.special import gamma
from scipy.optimize import root
from threadpoolctl import threadpool_limits
threadpool_limits(1)
ts=np.array([-20.,-10.,0.,2.,5.,10.,20.,40.,80.,120.,160.,200.])
tt=np.arange(0.,201.,.25)
def broad(p):return p*p/(1+p)**10
def narrow(p,a=1.,O=4.7):
    return p*p*(p*p+.25)**2*.5*((p+a-1j*O)**-14+(p+a+1j*O)**-14)
def inv(w,v,s,t,F):
    dw=w[1]-w[0]; y=v*F(s+1j*w); y=y.copy();y[[0,-1]]*=.5
    return dw/np.pi*np.real(np.exp(1j*t[:,None]*w)@y)*np.exp(s*t)
def pole(N):
    G=mesh(7,N,1.25,4)
    fun=lambda p:1/G(p)
    def r(x):
        v=fun(complex(*x));return [v.real,v.imag]
    sol=root(r,[-.024,4.7],tol=1e-9); p=complex(*sol.x)
    h=1e-5; R=1/((fun(p+h)-fun(p-h))/(2*h))
    print('pole',N,p,R,abs(fun(p)));assert abs(fun(p))<1e-7
    return p,R
poles={N:pole(N) for N in (16,24,36)}
for q in (3,7):
    grids=[(16,400,6,.025),(24,400,6,.025),(24,800,8,.015),(24,1000,10,.012)]
    if q==7:grids.append((36,800,8,.015))
    for N,P,W,s in grids:
        G=mesh(q,N,1.25,4); dw=2*np.pi/P
        w=dw*np.arange(int(W/dw)+1); pgrid=s+1j*w
        v=np.array([G(x) for x in pgrid])
        d0=(1/G(1j*.5+0j)).real
        pred=np.imag(2/np.pi*gamma(1.5)*broad(.5j)*np.exp(1j*(.5*ts[6:]+3*np.pi/4))/(d0*d0*ts[6:]**1.5))
        print(q,N,P,W,s,len(w),d0,inv(w,v,s,ts,broad),pred)
        y=inv(w,v,s,tt,narrow);pre=inv(w,v,s,np.arange(-20,0,.25),narrow)
        print('peak/pre/passivity',max(abs(y)),max(abs(pre)),min((pgrid*v).real))
        if q==7:
            p,R=poles[N];yp=2*np.real(R*narrow(p)*np.exp(p*tt))
        for l,h in [(40,60),(60,100),(100,140),(140,180)]:
            m=(tt>=l)&(tt<=h)
            err=np.linalg.norm(y[m]-yp[m])/np.linalg.norm(y[m]) if q==7 else None
            print(l,h,np.sqrt(np.mean(y[m]**2)),err)
            if q==7 and W>=8:assert err<1e-4
        f=inv(w,np.ones_like(v),s,tt,narrow);vel=inv(w,v,s,tt,lambda p:p*narrow(p))
        work=np.trapezoid(f*vel,tt)
        print('work normalized',work,'force peak',max(abs(f)))
        if W>=8:assert min((pgrid*v).real)>0 and work>0
~~~
Combined replay includes added assertions; original execution printed receipts directly, work/passivity on five finer grids. No executed combined replay claim.

RESUME HERE: prior PS17/17B already address broadband crossover; this note extends with causal notch and work. Retire generic decay as standalone arithmetic generator. Next distinct local compact passive material perturbation and measured phase sensitivity versus actual nonarithmetic PDE, coordinating with manager's global common-phase lane; assess whether arithmetic-specific invariant survives. P1 OPEN. Manager audit requested. No routine notification.
