# PS115 — branch continuum resolves the near-threshold mechanical response
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the local branch asymptotic; numerical model comparison executed, no fundamental discovery. Manager audit requested. Prior PS114 e7fe42a1a81b7aff669fad64067cbd20072c2c6b, exact note fetched: near-threshold w=.7,g=.32, C=.5, O=.15 gave apparent rate ~-.00654 versus two continued poles -.03337 and -.01405. This run explains that discrepancy without changing model parameters. Preflight root AGENTS, BOARD, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and CI summary 31df415d (earlier 06c505c PASS; no CI assertion here). Folder AGENTS absent. User's separate RH lane overrides Cathedral queue. Recovered conversation summaries Nov30-Dec1 cusp operator, resonance vs echo, detector filtering; Dec5–6 other specialists' sideband imbalance, quadratic band contact and feedback; raw old certificates not all retrieved. General branch tails are established wave physics, not a novelty claim.

## Derivation and prediction
Use exactly PS114 action and units (curvature radius and wave speed =1, cusp mass m=1/2). In linearization about q=A exp(-i w t), epsilon=g^2 |A|^2/M, mechanical initial displacement normalized to 1, initial velocity and lead field zero. The perturbation amplitude tends to zero before the late-time limit; nonlinear depletion is not included. Elimination of half-line wave yields Laplace transform X(z)=z/D(z), D=z^2+O^2+epsilon C/2 sum_{±} lambda_±/(C+lambda_±), lambda_±=sqrt(m^2+(z±iw)^2), Re lambda_±>0 for Re z>0. For the initial displacement problem no boundary source term besides x appears (zero initial lead data). The same characteristic determinant as PS114 therefore governs forced response but not by its poles alone.

For w>m, the positive imaginary branch endpoints are b_s=i(w+s m), s=±1, and their conjugates. Use horizontal leftward cuts and analytic continuation lambda(s0)=sqrt(s0-im)sqrt(s0+im), principal factors. Near b_s,
lambda_- = a_s (z-b_s)^(1/2)+O((z-b_s)^(3/2)), a_s=sqrt(2 i s m).
The other channel is regular and outgoing there, lambda_+(b_s)=i sqrt((2w+s m)^2-m^2)=i k_s. Define d_s=b_s^2+O^2+(epsilon C/2)i k_s/(C+i k_s). For epsilon,C>0 its imaginary part is positive because k_s>0. In particular a threshold pole cannot coincide exactly with this endpoint in this model while the other channel remains open.
Expansion X(z)=b_s/d_s - b_s epsilon a_s/(2 d_s^2) (z-b_s)^(1/2)+O(z-b_s). Analytic integer terms make no local cut jump. The inverse Laplace contribution of the local cut is
2 Re[A_s exp(b_s t)] t^(-3/2)+O(t^(-5/2)), A_s=b_s epsilon a_s/(4 sqrt(pi) d_s^2).
Proof: across z=b_s-r, r>0, upper sqrt=+i sqrt(r), lower=-i sqrt(r). Inverse cut integral uses lower-minus-upper divided by 2 pi i. Integrate r^(1/2) exp(-rt), Gamma(3/2)=sqrt(pi)/2. The conjugate gives real signal. This is a local endpoint asymptotic, not a global bound on X if growing or undamped poles exist. If all isolated pole contributions decay and the remainder is faster, the displacement displays these two algebraic tones. A detector applying d^2/dt^2+(w+s m)^2 cancels the leading term at that endpoint, leaving its t^(-5/2) contribution, but not generally the other endpoint. This follows by differentiating the endpoint integral for t>0. Hence measured late tail depends on detector even in the same physical field. For general real initial displacement and velocity numerator z x0+v0, no nontrivial real pair cancels a nonzero imaginary endpoint. Nonzero initial lead preparations may change this conclusion.

The frequencies of the tones move linearly with independently adjustable core frequency w, their spacing 2m=c_wave/R in dimensional units. Neither depends on prime logs. Physical experiment: excite a circular core mode, initialize a small static mechanical offset, record the displacement and frequency-resolved tail at w±m, change C (baseline and controls) while holding curvature fixed; compare t^(3/2) demodulated amplitude and sideband phase. Detuning w moves both frequencies but preserves spacing. The apparent short-window damping may be much smaller than either resonance width. The time here is ordinary physical evolution, not assumed equal to arithmetic log n. A spectral gap in spatial Laplacian does not imply exponential mechanical decay.

## Executed local numerical certificate
NumPy/SciPy sandbox. Full inverse on right Laplace line by FFT (period 3276.8, real shift 30/period, subtract 1/(z+1) and add exp(-t) for convergence), and independent continuation using pole residues and adaptive cut integration. Three FFT time steps .05,.025,.0125, same period. For w=.7, apparent fit on absolute peaks t=60–220: -.00653629045, -.00653584238, -.00653584440. This reproduces PS114 exploratory finite-lead rate ~-.00654 without fitting the transfer or changing parameters. Control w=.58,epsilon=.04: -.01471613894,-.01471641703,-.01471609057, near isolated pole -.01471846725.
At w=.7 discovered poles -0.03337384034+0.22113518585i and -0.01405059289+0.19444061181i on horizontal-cut continuation. For normalized x at t=60,100,160,220,400, pole sum = .3463036921,.0658568098,.0629590461,.0162678584,-.0019965474; cuts = -.1173657050,-.0296007292,-.0251864446,-.0199080179,-.0040630953. Thus at t=220 poles alone even predict wrong sign. Full inverse = .2289379866,.0362560800,.0377726010,-.0036401602,-.0060596447. Max absolute reconstruction discrepancy across both baseline cases and all ten samples 2.016e-9. Pole search finite grid, not certified exhaustive. Adaptive cut integral truncated at scaled coordinate 80; error tolerance numerical, not certified. The earlier generalized Laguerre quadrature (180 nodes, alpha=.5) missed near-threshold t=60 by 1.518e-5; adaptive integration fixed it. Preserve failure as evidence of near-pole quadrature sensitivity. FFT not accurate arbitrarily late; use independent cut expansion for asymptotic.

Six C values .5,.5946035575,.6580370065,.7011690121,.6518545357,.6220845305 (two generic power-law impedance variations, three uniform random seed115 controls). Both endpoints at t=1e5 and 1e6, 24 adaptive integrals: max relative complex coefficient error at 1e6 = 1.2442441e-4; max deviation of log-decade branch amplitude exponent from -1.5 = 4.8469552e-4. At baseline .7 lower endpoint A=-14.1032526979-15.0847263072i versus upper A=-.006368149274+.006250453122i, demonstrating near-resonance amplification of the low endpoint. No arithmetic data. Impedance, initial data, fit windows and physical reduced model investigator-selected. No certification of full nonlinear dynamics, detector laboratory measurements, global spectral completeness, full hyperbolic metric PDE or arithmetic specificity. This resolves a concrete prior numerical discrepancy, not a fundamental new law. Manager should independently audit local sheet, numerator, branch jump, pole search completeness and comparison; no board edit.

## Reproduction (core certificate, executed in Python)
~~~python
import numpy as np
from scipy.signal import find_peaks
from scipy.optimize import root
from scipy.integrate import quad
m=.5; O=.15
def D(z,w,c,e,horiz=False):
    def lam(s):
        if horiz: return np.sqrt(s-1j*m)*np.sqrt(s+1j*m)
        return np.sqrt(m*m+s*s)
    a,b=lam(z-1j*w),lam(z+1j*w)
    return z*z+O*O+e*c/2*(a/(c+a)+b/(c+b))
def invert(w,c,e,dt,N):
    P=N*dt; a=30/P; t=np.arange(N//2)*dt
    z=a+2j*np.pi*np.fft.fftfreq(N,dt)
    v=z/D(z,w,c,e)-1/(z+1)
    return t,np.exp(a*t)*np.fft.ifft(v).real[:N//2]/dt+np.exp(-t)
def poles(w,c,e):
    out=[]
    for a in [-.003,-.01,-.02,-.04,-.1,-.3,-.8,-2,.01]:
      for b in np.linspace(.001,w+m+.1,65):
        sol=root(lambda v:(lambda d:[d.real,d.imag])(D(v[0]+1j*v[1],w,c,e,True)),[a,b],tol=1e-10)
        z=complex(*sol.x)
        if abs(D(z,w,c,e,True))<1e-9 and z.imag>0 and all(abs(z-x)>1e-6 for x in out):out.append(z)
    return sorted(out,key=lambda z:z.real)
def residue(z,w,c,e):
    def lam(s):return np.sqrt(s-1j*m)*np.sqrt(s+1j*m)
    a,b=lam(z-1j*w),lam(z+1j*w)
    dp=2*z+e*c*c/2*((z-1j*w)/a/(c+a)**2+(z+1j*w)/b/(c+b)**2)
    return z/dp
def coefficient(w,c,e,s):
    zb=1j*(w+s*m); b=1j*np.sqrt((2*w+s*m)**2-m*m)
    db=zb*zb+O*O+e*c/2*b/(c+b)
    return zb*e*np.sqrt(2j*s*m)/(4*np.sqrt(np.pi)*db**2)
def exactcut(w,c,e,s,t):
    zb=1j*(w+s*m)
    def f(x):
        r=x/t; z=zb-r
        b=-np.sqrt(m*m+(z+1j*w)**2)
        a=1j*np.sqrt(r)*np.sqrt(2j*s*m-r)
        d=z*z+O*O+e*c/2*b/(c+b)
        d1=d+e*c/2*a/(c+a); d2=d-e*c/2*a/(c-a)
        return np.exp(-x)*z*e*c*c*a/(c*c-a*a)/d1/d2/(2j*np.pi*t)*t**1.5
    return quad(lambda x:f(x).real,0,80,epsabs=1e-10,epsrel=1e-10,limit=300)[0]+1j*quad(lambda x:f(x).imag,0,80,epsabs=1e-10,epsrel=1e-10,limit=300)[0]
for w,e in [(.58,.04),(.7,.1024)]:
    c=.5; pp=poles(w,c,e);print('poles',w,pp)
    for dt,N in [(.05,2**16),(.025,2**17),(.0125,2**18)]:
        t,x=invert(w,c,e,dt,N)
        ix=find_peaks(abs(x))[0];ix=ix[(t[ix]>60)&(t[ix]<220)]
        print('rate',w,dt,np.polyfit(t[ix],np.log(abs(x[ix])),1)[0])
    for T in [60,100,160,220,400]:
        p=2*sum((residue(z,w,c,e)*np.exp(z*T)).real for z in pp)
        b=2*sum((exactcut(w,c,e,s,T)/T**1.5*np.exp(1j*(w+s*m)*T)).real for s in [-1,1])
        ref=x[round(T/dt)];print('adaptive',w,T,ref,p,b,abs(p+b-ref))
        assert abs(p+b-ref)<1e-7
rng=np.random.default_rng(115);cs=[.5,.5*2**.25,.5*3**.25,*rng.uniform(.35,.85,3)]
errs=[];slopes=[]
for c in cs:
    for s in [-1,1]:
        A=coefficient(.7,c,.1024,s);B=exactcut(.7,c,.1024,s,1e5);E=exactcut(.7,c,.1024,s,1e6)
        errs.append(abs(E/A-1));slopes.append(np.log10(abs(E/B))-1.5)
print('controls',cs,'maxcoeferr',max(errs),'maxslopeerr',max(abs(np.array(slopes)+1.5)))
assert max(errs)<.002 and max(abs(np.array(slopes)+1.5))<.002
~~~
Code consolidated from executed sandbox functions (equivalent D branches and coefficient extracted); original exploratory quadrature values reported above.

RESUME HERE: test whether geometric dispersion and multiple cusp channels can create logarithmic resonance counting independently, using a true curved collar with variable length and matched curvature controls; do not rebrand threshold branch tails as arithmetic. Preserve prior research and protected workflows. No schedule changes.
