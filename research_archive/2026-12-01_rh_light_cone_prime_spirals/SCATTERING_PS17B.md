# PS17B — 2026-12-02: independent slow-drive full causal cusp response to t=1000

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact source-projection identity and executed finite-model check; continuum-certified asymptotics and P1 remain OPEN. Manager audit requested. Root AGENTS.md (8db0201d), CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (8cca8650), PS12 (346971b2), PS14 (2a4ccf26), PS15 (88fcf417), PS16 (e8f22080) read before calculation. An attempt to create PS17 found a preexisting file (blob 9156373e24a6e17b87dc2453117f33b04335c154), subsequently read. Preserve it unchanged: its faster drive and pole/branch crossover complement this independent slow-drive calculation to t=1000 with direct full matrix solve and explicit zero-mode residue verification. No changes to old queues, gates, workflows, schedules or manager board. Earlier unrelated Cathedral archives and complete historical transcripts not reread. No CI or laboratory execution.

## Exact model and independently testable source

Use PS15's even Neumann Hecke triangle of curvature -1/ell², w=2cos(pi/q), x in [0,w/2], y>=sqrt(1-x²), normalized cusp height Y=wH with H=1.25. Let c=(w/2)/Y=.4 (not wave speed); dimensionless time t=c_wave*t_phys/ell; m=1/2 is the cusp threshold frequency in these units. The operator L=-Delta_g is nonnegative. Apply a real uniform force at the internal reference horocycle, weak load c f(t) on the constant trace coefficient, and measure that same displacement U. Positive full-field wave energy obeys dE/dt=c f U_t, including energy in the exterior. For unit load, the Laplace weak equation tested against conjugate(p u) gives
    c Re[p G(p)] = Re(p) (||grad u||²+|p|² ||u||²) >= 0,
where G=U and Re p>0. This is a passive admittance, not a universal decay law.

Choose g(t)=1_(t>=0) t^11 exp(-t)/11!, f=g'', F(p)=p²/(1+p)^12. No boundary distributions at zero. Total force impulse and first moment vanish. Triangle area A=pi/2-pi/q. The normalized constant eigenfunction is 1/sqrt(A), so the zero-mode contribution to G is (c/A)/p², and the exact contribution to the driven measured displacement is (c/A)g(t). Thus a physical choice of causal force suppresses persistent static displacement and drift without filtering data or a noncausal mode projection. Ordinary g forcing would instead cause linear drift. The exact cancellation does not remove any nonzero discrete modes.

In Laplace p=a+i omega use Z=sqrt(p²+1/4), Re Z>0, k=-iZ in PS15 convention. The outgoing exterior constant derivative is (1/2-Z)/Y; retained higher mode DtN uses PS15 complex Bessel integral. Solve the entire matrix C(p)u=c e_last, including the exterior constant impedance, rather than eliminating interior degrees before the solve. This keeps any visible discrete modes, continuum and resonances. Finite P1 curved-boundary approximation and J=4 modal trace truncation remain. No frequency taper or threshold-only response projection. PS16 predicts, for real nonzero d0=1/G(i/2),
    y_branch(t) ~ (2/pi) sqrt(2m) Gamma(3/2) t^(-3/2) Im[F(im) exp(i(mt+3pi/4))]/d0².
No proof of complete continuum asymptotic from the threshold alone.

Inversion by vertical-line Fourier series p_j=a+2pi i j/T, j<=floor(WT/(2pi)), negative frequencies by conjugation, y=exp(at)/T sum_j F(p_j)G(p_j)exp(2pi i jt/T). Untruncated sum aliases future values with weights exp(-a r T) for r>=0 and 0<t<T (Poisson summation under convergence conditions); finite-frequency error also matters. Vary contour and bandwidth. Standard method context: https://doi.org/10.1137/0903022. Zero padding does not add resolution.

## Executed receipts

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Seven inversion commands completed, exit 0. Six geometry inversions totaling 14,670 spatial frequency solves, plus 624 zero-residue/admittance checks and six threshold solves; Robin 3912 analytic samples. Three settings for each q=3 modular, q=7 nonarithmetic: (N,T,W,aT)=(16,1536,6,12),(24,3072,8,12),(24,1536,8,10). Robin passive control G=1/(.8+Z) at main settings. No prime or zeta input. Same curvature and normalized cusp circumference but different triangle areas; equal normalized force, not equal injected energy. Earlier synthetic power/random controls PS6–8/12 retained; this geometry and Robin comparison is the targeted new control.

Coarse d0 q3=-.5778457002004, q7=-1.0393842781355; main d0 q3=-.5778272919648, q7=-1.0386635254585. Min Re(pG) on 101 samples at Re p=.02 across all settings >=.0064769 q3, >=.0189469 q7. At p=.0005 main measured p²G=.7639101236101 and .3563198318878; exact continuum c/A=.7639437268411 and .3565070725258. Curved-boundary approximation accounts for a plausible systematic discrepancy; not interval-certified.

Fit two quadratures of the independently derived t^-3/2 waveform over center t +/-8pi solely to validate amplitude and phase, not fit exponent. Main ratios alpha+i beta of total output:
t | q3 | q7 | Robin
80 | 1.236547-.148100i | 1.227088-.205559i | 1.252779-.069510i
160 | 1.100183-.051148i | 1.098899-.071688i | 1.102446-.022695i
320 | 1.046728-.022432i | 1.046409-.031705i | 1.047271-.009563i
640 | 1.022875-.010719i | 1.022803-.015149i | 1.022997-.004569i
1000 | 1.014568-.006737i | 1.014538-.009524i | 1.014618-.002867i
Relative quadrature residual RMS at t1000: q3 .00024745, q7 .00025566, Robin .00021770. Ratios differ ~1.5% from leading term (not an exact fit). Main q7/q3 leading amplitude ratio .3094897994, consistent with late total-output ratio. Coarse t1000 q3 1.014577-.006740i, q7 1.014545-.009536i; coarse q7 residual .003451. Independent contour setting at fixed mesh changes waveform by relative RMS:
window | q3 | q7
0..30 | 1.51e-9 | 9.93e-10
80..120 | 5.85e-7 | 5.85e-7
300..400 | 3.56e-6 | 3.46e-6
600..700 | 9.82e-6 | 9.53e-6
950..1050 | 4.06e-4 | 2.91e-4
Main peaks before t30 q3 .08101609, q7 .03914336, Robin .01204822. Main max sampled before t=.5 <=6.55e-11 (small physical early output plus numerical error). Last frequency |FG| q3 3.80e-11, q7 1.45e-12, Robin 1.06e-10; edge value is not a bound on omitted tail. No separately resolved high-frequency q7 pole with this slow forcing (see PS17 faster drive and PS15). Finite observation cannot exclude arbitrarily weak visible discrete modes. No continuum-certified waveform.

Physical prediction: equal normalized force ports driven by second derivative of calibrated gamma pulse should suppress static drift and exhibit late oscillations at c_wave/(2ell) with q7/q3 displacement amplitude ratio near .31 at matched ell,c_wave,H. Ordinary passive Robin system gives the same exponent. Control finite truncation, material loss, phase calibration and forcing moment errors. This complements PS17 and retires generic threshold decay as a standalone arithmetic indicator. No new fundamental law, RH proof or spontaneous prime statistics. No routine notification.

## Reproduction
Use PS15 mesh assembly through F1=F*ch, explicit H=1.25,J=4. Replace solve(k) and return with direct Laplace solve (executed script used identical P1 assembly and formulas):
~~~python
rhs=np.zeros(ni+J+1,complex);rhs[-1]=c
def solve(p):
    Z=np.sqrt(complex(p*p+.25));k=-1j*Z
    cc=np.cos(k*t);d=.5-z*(F1@cc)/(F@cc)
    diag=np.r_[np.zeros(ni),c/2*d,c*(.5-Z)]
    C=K+p*p*M-diags(diag,format='csc')
    return spsolve(C,rhs)[-1]
return solve
~~~
Then execute:
~~~python
import numpy as np
from scipy.special import gamma
m=.5
F=lambda p:p*p/(1+p)**12
def inversion(G,T,W,aT=12,nfft=32768):
    a=aT/T;dw=2*np.pi/T;j=int(W/dw)
    p=a+1j*dw*np.arange(j+1);v=F(p)*np.array([G(x) for x in p])
    assert np.isfinite(v).all()
    A=np.zeros(nfft//2+1,complex);A[:j+1]=v
    t=T*np.arange(nfft)/nfft
    y=np.fft.irfft(A,nfft)*nfft/T*np.exp(a*t)
    return t,y,j+1,abs(v[-1])
def measure(t,y,d):
    for center in [80,160,320,640,1000]:
        mask=abs(t-center)<=8*np.pi;tt=t[mask];yy=y[mask]
        scale=(2/np.pi)*np.sqrt(2*m)*gamma(1.5)/d**2*tt**(-1.5)
        z=F(1j*m)*np.exp(1j*(m*tt+3*np.pi/4))
        mat=scale[:,None]*np.c_[z.imag,z.real]
        v=np.linalg.lstsq(mat,yy,rcond=None)[0]
        res=np.linalg.norm(yy-mat@v)/np.linalg.norm(mat[:,0])
        print('center',center,'complex ratio',v,'res',res)
    print('early',np.max(abs(y[t<.5])),'peak',np.max(abs(y[t<30])))
out={}
for q,N,T,W,aT in [(3,16,1536,6,12),(7,16,1536,6,12),(3,24,3072,8,12),(7,24,3072,8,12),(0,0,3072,8,12),(3,24,1536,8,10),(7,24,1536,8,10)]:
    G=mesh(q,N,1.25,4) if q else lambda p:1/(.8+np.sqrt(p*p+.25))
    d=(1/G(.5j)).real
    print('q,N,T,W,aT,d0',q,N,T,W,aT,d)
    if q:
        for v in [.01,.002,.0005]:print('zero residue',v,v*v*G(v))
        pp=.02+1j*np.linspace(0,W,101)
        ps=np.array([x*G(x) for x in pp]);print('min admittance real',ps.real.min())
        assert ps.real.min()>-1e-8
    t,y,n,edge=inversion(G,T,W,aT)
    print('nodes',n,'edge',edge);measure(t,y,d);out[q,N,T]=(t,y,d)
for q in (3,7):
    t,y,d=out[q,24,3072];s,z,e=out[q,24,1536]
    for lo,hi in [(0,30),(80,120),(300,400),(600,700),(950,1050)]:
        idx=np.arange(len(t))[(t>=lo)&(t<=hi)]
        print(q,lo,hi,np.linalg.norm(y[idx]-z[2*idx])/np.linalg.norm(y[idx]))
~~~

RESUME HERE: full causal finite-model pulse obligation satisfied in PS17 and corroborated here with longer observation, independent source and direct solve. Do not continue generic decay for precision. Next arithmetic-specific discriminator (coordinate with manager): derive and test sensitivity of the arithmetic scattering harmonic to compact passive mass loading using PS14 dwell variational identity and independent internal field overlap measurement on q3/q7. Distinguish optical material perturbation from a deformation of the rigid modular group; do not infer spontaneous arithmetic selection. P1 OPEN; independent manager audit requested.
