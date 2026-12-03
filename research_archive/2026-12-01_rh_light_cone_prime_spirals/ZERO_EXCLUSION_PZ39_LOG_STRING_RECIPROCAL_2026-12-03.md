# P-Z39 — 2026-12-03 — reciprocal graded strings: same log travel time and transmission power, different trapped energy

Manager audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model identities and local numerical certificate; P1/G1 OPEN. Follow P-Z38 f9853036417db8694fc0f3ea05ce715e56bbcd3b, not another fixed-order spring sweep. Read AGENTS, continuity, BOARD (M39), ZERO_EXCLUSION (Z1/Z2 and physical lane), P-Z38 note; searched board and scattering/log-time/cone/spiral files for scale-invariant strings, horn, Liouville and magnetic null, and prior wall reflectionless calculations. The latter already use Darboux waves; no novelty claim for supersymmetric partner scattering (Avinash Khare, https://arxiv.org/abs/math-ph/0409003 , abstract inspected). Distinct discriminator is physical reciprocal grading in a medium with independently specified logarithmic travel coordinate: exact equal broadband power and threshold but different stored-energy mode and phase, even with nonreflectionless disorder. Full historical transcripts and all auxiliary records not retrieved. Separate Cathedral queues/gates/workflows/CI untouched.

## Mechanical model and dimensions

Let r=R/R0>0, t=t_phys/t0, u=displacement/u0. A linear transverse string or equivalent calibrated elastic continuum has mass per physical length mu0*w(log r)/r, tension mu0*(R0/t0)^2*r*w(log r), and a restoring spring bed per physical length mu0*w(log r)*omega0^2/(r*t0^2). Maintaining nonuniform tension requires static longitudinal support; its transverse work is zero in the linear model, not an autonomous self-assembly mechanism. The local wave speed is R/t0 independently of w; travel time from R1 to R2 is t0*abs(log(R2/R1)). No primes, zeta, golden ratio, or fitted data. The grading is constitutively prescribed. Energy in units mu0*R0*u0^2/t0^2 is

E=1/2 int_0^infty [(w/r)(u_t^2+omega0^2 u^2)+r*w*u_r^2] dr.

In travel coordinate x=log r this becomes 1/2 int_R w*(u_t^2+u_x^2+omega0^2*u^2) dx. Newton equation u_tt=w^-1*(w*u_x)_x-omega0^2*u. Exact local energy balance e_t+j_x=0, j=-w*u_t*u_x; physical current scale E_unit/t0. For harmonic complex amplitude U with e^(-i omega t), time-averaged j=(omega/2)*Im(w*conj(U)*U_x). Set psi=sqrt(w)*u; the wave operator on ordinary L2 is H=-partial_x^2+omega0^2+(sqrt(w))''/sqrt(w). Its natural energy domain is inherited by the unitary map from L2(w dx). This is the physical travel coordinate, not a claim that logarithmic arithmetic T is time.

Choose any real bounded piecewise C1 W with W=-a at far left, +a at far right (a>0), and w_sign=exp(sign*2 int_0^x W(z) dz), sign +/-1. Reciprocal weights give the same speed, same log travel, opposite displacement envelope in far field. Hminus=omega0^2+A^*A, Hplus=omega0^2+AA^*, A=partial_x+W; potentials omega0^2+W^2 +/- W'. Both are positive, self-adjoint on the line, continuous spectrum begins at omega0^2+a^2, and squared-frequency positive relative-to-omega0 spectra are paired by A and A^*. Hminus has exactly one mode at omega0^2 with canonical shape g proportional to exp(-int W), equivalently spatially constant physical u; its energy is localized by integrable wminus. Hplus has no mode there because exp(+int W) is not square integrable. Other subthreshold modes can occur and are paired, not excluded. Constant displacement is physical because omega0>0 spring bed. Both energy conservation and half-threshold a=.5 (if chosen) therefore allow different stored-energy spectra. Varying a gives arbitrary exponent in physical r, even though log travel remains fixed: at right, traveling physical displacement magnitude scales r^(-sign*a). Thus logarithmic travel does not select one half. No inference from finite numerical asymptotics.

For k>0, omega=sqrt(omega0^2+a^2+k^2), canonical left-incident solutions have incoming e^(ikx), reflected R e^(-ikx), transmitted T e^(ikx). Applying A to minus solution and dividing by ik-a gives plus solution; exact relations Tplus/Tminus=(ik+a)/(ik-a) and Rplus=Rminus*(-ik-a)/(ik-a). Thus both power spectra are identical for all real k, not merely a central frequency. Their phases differ; derivative of arg(Tplus/Tminus) with respect to k is 2a/(a^2+k^2); relative transmission group delay (plus minus minus) in physical units is t0*2a*omega/[k*(a^2+k^2)]. This is a differential phase delay, not wavefront speed. The power equality is independent of W shape, not just a reflectionless special case. Current in canonical coordinates is omega/2 Im(conj(psi)*psi_x), so the power normalization is physical. Analogous to missing all-pass phase information in the arithmetic H lane, NOT a realization of xi or its poles. The distinguished mode is detected by a pulse: initial u=0, psi_t=F with unit L2 norm, real. Exactly |<g,F>|^2 fraction of initial energy remains in the distinguished bound oscillator forever in minus, with no counterpart at that frequency in plus. This is not a claim of zero trapping at other frequencies in plus. In both cases total energy conserved. Same input canonical energy requires physical velocity F/sqrt(w), independently measurable.

## Executed experiment

Local NumPy/SciPy; 72 scattering ODE solves at four k for nine paired cases; 36 independent finite mechanical spectra (two mesh resolutions, two signs, nine cases); 36 additional scattering solves for 18 tolerance comparisons. All assertions passed. Maximum complex transmission partner error 2.632e-10, complex reflection partner error 2.258e-10, flux error 4.660e-10. Maximum refinement amplitude difference 2.819e-10. a=.5,1,1.5, omega0=.7, L=12, normalized Gaussian velocity in canonical coordinate. W inside box is a*tanh(x)/tanh(L) plus a compact perturbation, constant +/-a outside (continuous at boundaries, derivative may jump). Native, rational power profile and seeded random compact Fourier perturbation controls. No fitted constants. Truncated Dirichlet finite box, not an infinite-volume proof; eigenvalues obtained independently from physical mass and tension, not by constructing Darboux partner matrices. For h=.02, table entries (a, profile, lowest minus squared frequency, lowest plus squared frequency, minus lowest-mode energy fraction, squared overlap with truncated constant-displacement shape):

.5 native .490007824516 .785342526643 .809251546 .999992267
.5 power .490005357315 .796708434352 .878706028 .999994707
.5 random .490007643671 .782638242426 .801440712 .999992445
1 native .490000000303 1.507160543589 .973914441 .999999999926
1 power .490000000187 1.550723590009 .987174366 .999999999954
1 random .490000000294 1.488329928177 .961529213 .999999999928
1.5 native .489999999999 2.490061964702 .995979152 ~1
1.5 power .490000000001 2.747175484928 .984424495 ~1
1.5 random .490000000000 2.445308374155 .984125480 ~1

At both meshes all minus eigenvalue offsets <8e-6; overlap >.99999; mode energy fraction difference vs truncated analytic g <.000113. Finite-box plus eigenvalues can fall below continuum edge (paired extra bound levels); no contrary claim. Coarse-to-fine lowest plus squared-frequency absolute differences <=.000391; no independent box-length refinement or rigorous discretization error bound. Pulse spectral energy partition computed, no time-domain trajectory or experimental data asserted.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(391203)
coeff=rng.uniform(-.18,.18,4)
L=12.; omega0=.7

def W(x,a,case):
    x=np.asarray(x); z=np.tanh(x); b=(1-(x/L)**2)**2; bp=-4*x/L**2*(1-(x/L)**2)
    if case=='native': f=0*x; fp=0*x
    elif case=='power': f=.7*x/(1+x*x)**2; fp=.7*(1-3*x*x)/(1+x*x)**3
    else:
        f=sum(c*np.cos((j+1)*x) for j,c in enumerate(coeff))*np.exp(-x*x/16)
        fp=sum(-c*(j+1)*np.sin((j+1)*x) for j,c in enumerate(coeff))*np.exp(-x*x/16)-x*f/8
    return a*z/np.tanh(L)+b*f,a*(1-z*z)/np.tanh(L)+bp*f+b*fp

def scatter(a,case,k,sign,tol=2e-10):
    def fun(x,y):
        w,d=W(x,a,case);return [y[1],(w*w+sign*d-a*a-k*k)*y[0]]
    sol=solve_ivp(fun,[L,-L],np.exp(1j*k*L)*np.array([1,1j*k]),rtol=tol,atol=tol/10,method='DOP853');assert sol.success
    u,v=sol.y[:,-1];A=(u+v/(1j*k))*np.exp(1j*k*L)/2;B=(u-v/(1j*k))*np.exp(-1j*k*L)/2
    return 1/A,B/A

def spec(a,case,sign,h):
    n=round(2*L/h);h=2*L/n;x=np.linspace(-L,L,2*n+1);w,_=W(x,a,case)
    f=sign*2*cumulative_trapezoid(w,x,initial=0);f-=f[n];f0=f[2:-2:2];fm=f[1:-2:2];fp=f[3::2]
    d=(np.exp(fm-f0)+np.exp(fp-f0))/h**2+omega0**2
    e=-np.exp(fp[:-1]-(f0[:-1]+f0[1:])/2)/h**2
    E,U=eigh_tridiagonal(d,e,select='i',select_range=(0,11));x=x[2:-2:2];pulse=np.exp(-x*x/2);pulse/=np.linalg.norm(pulse)
    proj=abs(U.T@pulse)**2;g=np.exp(f0/2);g/=np.linalg.norm(g)
    return E,proj,abs(U[:,0]@g)**2,abs(g@pulse)**2

errs=[];sp=[];ref=[]
for a in [.5,1.,1.5]:
 for case in ['native','power','random']:
    for k in [.15,.4,1.,2.5]:
        tm,rm=scatter(a,case,k,-1);tp,rp=scatter(a,case,k,1)
        et=abs(tp-tm*(1j*k+a)/(1j*k-a));er=abs(rp-rm*(-1j*k-a)/(1j*k-a));ef=max(abs(abs(t)**2+abs(r)**2-1) for t,r in [(tm,rm),(tp,rp)])
        errs.append([et,er,ef]);assert max(et,er,ef)<2e-7
    for h in [.04,.02]:
        em,pm,gm,bm=spec(a,case,-1,h);ep,pp,gp,bp=spec(a,case,1,h)
        assert abs(em[0]-omega0**2)<.0001 and ep[0]>omega0**2+.07 and gm>.9999 and abs(pm[0]-bm)<.001
        print('spec',a,case,h,em[0],ep[0],pm[0],gm,bm,flush=True)
        sp.append([a,case,h,em[0],ep[0],pm[0],gm,bm])
    for sign in [-1,1]:
        t,r=scatter(a,case,.4,sign);tf,rf=scatter(a,case,.4,sign,1e-12);ref.append(max(abs(t-tf),abs(r-rf)))
print('errors',len(errs),np.max(errs,axis=0),'refinement',len(ref),max(ref),'coeff',coeff)
~~~

## Physical discriminator and next step

Use paired graded elastic channels with independently calibrated local mass, static support, tension and foundation; measure pulse travel time between radii, incident/transmitted/reflected power, complex phase, and integrated kinetic+foundation energy in the distinguished low-frequency mode. Realize a shorter log interval and independently characterize end reflections or absorbing matched leads; L=12 spans an impractical radius ratio exp(24), so numerical near-line performance is not a laboratory feasibility claim. Dissipation, longitudinal coupling, nonlinearities, finite boundaries, and manufacturing dynamic range untested. Half exponent from a=.5 is material input, not selected by conservation. This is established partner-operator mathematics applied to a physical control, not a substantial new fundamental discovery. No independent prime spectrum or physical RH falsification. Do not notify user. Manager: retire log travel and broadband power equality as sufficient selectors; next examine independently dynamical grading only with a specified reciprocal structural Hamiltonian and measurable selection of a, avoiding P-Z37 uniform-strain and P-Z38 frozen-order duplication. No previous files or schedules changed.
