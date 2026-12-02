# PS17 — 2026-12-02: causal broadband Hecke interface response, threshold/pole separation

Status OPEN for continuum waveform convergence and physical identification; completed scoped finite-model calculation. P1 OPEN. No new fundamental-law evidence. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (e201b242), SCATTERING_PS15.md (88fcf417), PS16 and PS12. Manager P-M18 specifically requests full causal Hecke pulse, not common-phase loading (manager lane). Older full transcripts and unrelated Cathedral state not reread. Old gates, files, queue and workflows untouched. Independent manager audit requested.

## Independently calibrated physical drive and response

Use PS15's even Neumann Hecke triangle q=3 (modular) or q=7 (nonarithmetic), normalized H=1.25, same curvature -1/ell² and cusp cross section, different cone angles and areas. Dimensionless t=c_wave*t_phys/ell. Wave energy E=(1/2) integral (u_t²+|grad_g u|²) dmu_g is nonnegative. A real uniform surface force on the interface horocycle couples to the constant boundary trace v. Normalize force per dimensionless half-cusp circumference c=(w/2)/Y=1/(2H); work rate E'=c f(t) v_t(t), with zero initial field. This fixes physical source projection, not just the incident scattering spectrum. In dimensional variables force and readout must be converted with the calibrated wave energy and time scales. No prime or zeta amplitudes in the solver.

Let p be the ordinary time Laplace variable, Re p>0, z=sqrt(p²+1/4) on Re z>0. The exterior decaying constant solution after y^(1/2) conjugation is exp(-zr). In PS15 notation d(k)=D(k)/c, k=-iz. The force jump equation is (d(-iz)+z)v(p)=F(p); hence the exact interface transfer for the chosen finite core and transparent modal exterior is G(p)=1/(d(-iz)+z). Exterior higher-mode DtN uses the PS15 Bessel integral, evaluated at complex k, not real-axis windowing. Core discretization remains straight P1 triangles and J=4 modal trace truncation, not a continuum proof. Passivity follows from the positive wave energy and boundary work; in the exact positive form realization pG is a mechanical admittance with nonnegative real part. The full response retains any visible discrete modes as well as continuum, unlike PS16 threshold-only projection. No assertion that all other modes are absent.

Choose causal signed force f(t)=(1/25) d²/dt² [5^14 t^13 exp(-5t)/13!] for t>=0, zero before. Its transform F(p)=(p/5)^2(5/(p+5))^14. This is a predetermined smooth gamma-pulse derivative, not a fit, and has zero integral and first moment. A constant spatial zero mode gives a p^-2 pole in G; this force cancels it and does not leave secular motion or static displacement once the source has died away (the gamma tail itself never exactly vanishes). Other visible bound modes are not removed artificially. Same force, not equal injected energy, is used for both geometries; source work generally differs. At late time this is a displacement comparison, not flux or energy-gain comparison.

The threshold p0=i/2 yields z=sqrt(2p0)*sqrt(p-p0)+..., d(-iz)=a+b z²+... at a regular even analytic Schur point, a=d(0) !=0. The nonanalytic leading coefficient of F G is C1=-F(p0)sqrt(2p0)/a². Leading real tail is 2 Re[C1 exp(p0 t)/Gamma(-1/2)] t^-3/2. For next-order asymptotic, C3= -sqrt(2p0)(F'(p0)+F(p0)/(4p0))/a² + F(p0)(2b/a³-1/a⁴)(2p0)^(3/2). Add 2 Re[C3 exp(p0 t)/Gamma(-3/2)] t^-5/2. These are local branch contributions, not a theorem that all other terms decay faster. At q7 pole k_p determined independently by d(k_p)+ik_p=0, p_p=i sqrt(k_p²+1/4) has negative real part. Its residue in the *driven displacement* is r=F(p_p)/[(d'(k_p)+i)(-p_p/k_p)], since dk/dp=-p/k. Real pole term 2 Re[r exp(p_p t)]. This is a different residue from PS15 reflected packet. Compare sum of branch and pole with full causal response without fitting either.

## Executed computation

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Complex right-half-plane Laplace quadrature by inverse FFT of Hermitian samples F(a+i omega)G(a+i omega), spacing 2pi/P, 8192-point inverse transform, exponential deweighting exp(a t). Use raw cutoff and seventh-degree C³ taper on last 20% of positive-frequency band, then compare. P=320,a=.045,W=24 (1223 positive including zero nodes), and P=400,a=.04,W=28 (1783 nodes) independent contour/cutoff comparison at N24. Both invert the full transfer, not a prescribed pole/threshold model. Periodization error is exponentially damped but not rigorously bounded; cutoff is not mathematically infinite bandwidth. Reported initial t<.3 displacement magnitude ~1.0e-8 (gamma pulse already nonzero and numerical alias/truncation possible), not an exact causality proof. Causality follows from wave initial-value model; quadrature is its numerical approximation.

Completed q3,q7 N16/N24 and q7 N36 at P320; q3,q7 N24 P400. The combined initial process timed out in its last N36 case, which was separately rerun successfully in 11.1 s. Do not claim the interrupted combined command exited successfully. All seven case outputs obtained. No laboratory/CI run, no interval certification.

N24 a threshold d(0): q3 -0.5778272919647165; q7 -1.0386635254584764. N36 q7 -1.0383396292777292. q7 N16,N24,N36 poles p respectively -0.0227971831+4.7209253149i, -0.0236196718+4.7082527375i, -0.0240960173+4.7018948660i. N36 driven residue -7.65319792e-7 -5.90347050e-5 i. No use of fitted decay slopes.

Window | q7 N36 full RMS | independent pole RMS | leading branch RMS | RMS residual/full | raw/taper RMS difference/full
20..40 | 5.26879391e-5 | 4.12528184e-5 | 2.41632642e-5 | .140351 | 2.96e-7
40..80 | 2.27706223e-5 | 2.11602988e-5 | 8.11377371e-6 | .048559 | 4.12e-7
80..120 | 8.91698086e-6 | 8.06808290e-6 | 3.59648740e-6 | .047676 | 2.75e-6
120..160 | 3.82297779e-6 | 3.08147223e-6 | 2.16783008e-6 | .063409 | 3.44e-5
160..200 | 1.86642310e-6 | 1.17787096e-6 | 1.41184059e-6 | .076547 | 4.46e-4

Thus the independently predicted branch contribution exceeds the selected pole in the last window, while both are visible in one causal driven calculation. It is not a universal exponential tail. q3 N24 full RMS by same windows: 9.32449749e-5, 2.84652707e-5, 1.21493296e-5, 7.22025047e-6, 4.66827260e-6. q3 leading branch residual/full .166665,.080971,.044466,.030627,.023490; adding the next-order branch gives .028851,.006694,.001952,.000917,.0005353. Finite-difference b estimated at z=.001: q3 .3135831150, q7 2.5795864733; no rigorous error enclosure for this derivative. For q7 N24 pole plus two branch terms residual/full .065473,.024927,.041333,.063725,.087611. Other spectral contributions/mesh error remain unpaid, particularly at late q7 times.

Independent contour comparison (cubic interpolation to common times, N24) relative waveform RMS by windows: q3 4.30e-8,5.56e-8,1.20e-7,7.79e-7,1.25e-5; q7 3.74e-6,4.46e-6,4.53e-6,4.42e-6,4.72e-6. Cutoff end amplitudes <=2.35e-10 at W24, <=2.91e-11 at W28. This is strong finite-model quadrature consistency, not spatial convergence. N16 vs N24 waveform relative differences q3 <=.000212; q7 .2524,.5988,1.0073,1.2368,1.2049: the long-lived oscillatory phase is extremely mesh sensitive even though RMS envelope/pole-branch crossover is qualitatively stable. Therefore no continuum q7 waveform claim or high-precision physical pole frequency. The q7 continuum issue remains open, and neither the branch asymptotic nor the model's resonance selects arithmetic.

Physical prediction: equal calibrated signed forces at the cusp interface (not equal incident packets), measure real displacement in q3/q7 analogues, normalize t using measured c_wave/ell, separately measure energy supplied by force. A damped high-frequency oscillation near 4.7 c_wave/ell and low-frequency threshold tail near .5 c_wave/ell should coexist in q7, with crossover at O(10² ell/c_wave) for this drive, while q3 is branch dominated in these windows. Finite loss, geometry error, force coupling, detector response and other modes may shift this crossover. It is ordinary wave physics; no independent prime statistics, zeta modes, or new fundamental law. No notification warranted.

## Reproduction (executed using same core mesh as PS15)

Copy PS15 mesh(q,N,H,J), whose solve(k) returns R,den/c,res; define d(k)=solve(k)[1]-1j*k. In the run the equivalent direct Schur evaluation was used to avoid unused R/res calculation, especially at k=0. All core assembly, Bessel quadrature, trace and Schur formulas otherwise identical. The following reproduces all seven completed cases and contour/mesh comparisons. No new external package apart from SciPy/NumPy.

~~~python
import numpy as np
from scipy.special import gamma
from scipy.optimize import root
from scipy.interpolate import CubicSpline
# import mesh from PS15
m=.5
def drive(p): return (p/5)**2*(5/(p+5))**14
def g(d,p):
    z=np.sqrt(p*p+m*m+0j)
    return 1/(d(-1j*z)+z)
def solvepole(d):
    def f(x):
        k=complex(*x); y=d(k)+1j*k
        return [y.real,y.imag]
    rr=root(f,[4.68,.025],tol=1e-9); k=complex(*rr.x)
    assert np.linalg.norm(f(rr.x))<1e-6
    p=1j*np.sqrt(k*k+.25); h=1e-5
    dp=((d(k+h)-d(k-h))/(2*h)+1j)*(-p/k)
    return p,drive(p)/dp
def invert(d,P,a,W,nfft=8192):
    om=2*np.pi*np.arange(nfft//2+1)/P; use=om<=W
    vals=np.zeros(len(om),complex); ps=a+1j*om[use]
    vals[use]=[drive(p)*g(d,p) for p in ps]
    t=np.arange(nfft)*P/nfft
    def inv(v):return np.fft.irfft(v,nfft)*nfft/P*np.exp(a*t)
    x=np.clip((om-.8*W)/(.2*W),0,1)
    taper=1-35*x**4+84*x**5-70*x**6+20*x**7
    return t,inv(vals),inv(vals*taper),max(abs(vals[use][-20:])),len(ps)
def branch(d,t):
    a=d(0).real; b=(d(-1j*.001).real-a)/1e-6
    p0=.5j; F=drive(p0); Fp=F*(2/p0-14/(p0+5))
    C1=-F*np.sqrt(2*p0)/a**2
    C3=-np.sqrt(2*p0)/a**2*(Fp+F/(4*p0))+F*(2*b/a**3-1/a**4)*(2*p0)**1.5
    ans=[]
    for j,C in [(1,C1),(3,C3)]:
        power=-1-j/2
        ans.append(np.r_[0,2*np.real(C/gamma(-j/2)*np.exp(p0*t[1:])*t[1:]**power)])
    return ans
cases=[(3,16,320,.045,24),(7,16,320,.045,24),
       (3,24,320,.045,24),(7,24,320,.045,24),
       (7,24,400,.04,28),(3,24,400,.04,28),(7,36,320,.045,24)]
wins=[(20,40),(40,80),(80,120),(120,160),(160,200)]
out={}
for q,N,P,a,W in cases:
    s=mesh(q,N,1.25,4)
    d=lambda k:s(k)[1]-1j*k
    p,r=solvepole(d) if q==7 else (0j,0j)
    t,y,yt,edge,ns=invert(d,P,a,W)
    b1,b2=branch(d,t)
    pole=2*np.real(r*np.exp(p*t))
    print(q,N,P,ns,d(0),p,r,edge)
    for lo,hi in wins:
        ix=(t>=lo)&(t<=hi); rms=lambda z:np.sqrt(np.mean(z[ix]**2))
        v=rms(yt)
        print(lo,hi,v,rms(pole),rms(b1),rms(yt-pole-b1)/v,
              rms(y-yt)/v,rms(yt-pole-b1-b2)/v)
    out[q,N,P]=(t,yt)
for q in [3,7]:
    t,y=out[q,24,320];t2,z=out[q,24,400];_,c=out[q,16,320]
    v=CubicSpline(t2,z)(t)
    for lo,hi in wins:
        ix=(t>=lo)&(t<=hi);norm=lambda z:np.linalg.norm(z[ix])
        print(q,lo,hi,'contour',norm(y-v)/norm(y),'mesh',norm(y-c)/norm(y))
~~~

RESUME HERE: full causal finite-model response now computed; pole/branch crossover reproduced across N16/24/36, but q7 phase is not mesh converged. For a stronger continuum observable, use phase-insensitive time-frequency energy in independently specified physical bands or higher-order geometry-conforming discretization; compare against passive random/power-law controls only if arithmetic-specific signal is predicted. Do not spend further cycles refining generic decay merely for precision. P1 remains open; no protected edits.
