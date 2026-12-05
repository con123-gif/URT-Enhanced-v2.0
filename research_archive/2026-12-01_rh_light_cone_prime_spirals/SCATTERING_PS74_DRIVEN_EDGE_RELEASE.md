# PS74 — driven cusp edge release, universal ramp spectrum and action balance
2026-12-05. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact reduced envelope calculation and finite-chain identities; full wave slow-ramp convergence OPEN; P1/G1 OPEN. Manager audit requested. No routine notification.

Preflight: AGENTS blob a45bff80c17a9ffcfe344ffd61366806e726226d; BOARD M81 blob acc7b80d977c2112efd46e43a0869478be0d9b5e (handoff adiabatic wave action); PS73 full blob eadc4a5ba7e46985dfa7bcdb63862c5decae2e48, commit 0986c0f97e7c94b90cbef8fb362cd82a1691a9de; SCATTERING.md opening S1/S2; state/log/protocol and continuity excerpts and latest CI summary 4dda151 read. Prior PS73 static cusp threshold and Bessel memory, PS71 closed separatrix and PS72 radiating rotor were recovered from the prior records and current conversation. No prior driven cusp edge spectrum recovered; full historical transcript and all auxiliary ledgers not exhaustively searched. This is not a Cathedral native-operator computation; latest user separate-lane directive controls. No changes to shared board, old records, gates, schedules, registry or workflows.

## Physical model and exact balances
Use PS73 scalar cusp a=exp(-x), m=1/2, v=exp(-mx)u, q=v(0), Z>0; dimensionless time t=c t_phys/ell. Vary independently controlled spring w²(t)=m²+Zm+nu*t, nu>0, near edge t=0. Field v_tt=v_xx-m²v; boundary q_tt+(w²-Zm)q=Z v_x(0). Complex field is two independent real quadratures, not new matter. For decaying fields, energy E= [|q_t|²+(w²-Zm)|q|²+Z integral (|v_t|²+|v_x|²+m²|v|²)dx]/2 (equal to original positive energy after integration by parts); exact external work dE/dt=(nu/2)|q|². Conserved symplectic action J=-Im[conj(q)q_t+Z integral conj(v)v_t dx]; integration by parts cancels boundary current. For a positive-frequency normalized eigenmode E=omega J; negative-frequency quadrature contributes opposite J but positive E. This is prescribed external work, not autonomous cosmology.

## Slow-ramp envelope and analytic spectrum
Set v=exp(-imt)A. Then -2im A_t+A_tt=A_xx; boundary Z A_x=nu*t A-2im A_t+A_tt. Near edge choose length L0=(Z/(2m nu))^(1/3), time tau=2m L0²; X=x/L0, S=t/tau. Dropping terms relatively small on these scales yields i A_S=-A_XX, A_X(0,S)=S A(0,S). Bulk correction scales 1/(2m tau), boundary time-derivative coefficient 2m L0/(Z tau)=1/(Z L0). Both vanish as nu->0 with m,Z fixed. Dropping them is a controlled formal scaling, NOT a uniform convergence theorem including endpoints or entire spectrum. Physical frequency scale c/(ell tau).

In this reduced problem, take outgoing Fourier representation A=integral a(e) exp(i k(e) X-i e S) de, k=sqrt(e+i0), i.e. k=i sqrt(-e) for e<0. Multiplication by S becomes -i derivative in e (integration by parts); the boundary gives a'=-k a. Thus, up to a constant, a(e)=exp(-2 e^(3/2)/3) for e>=0; a(e)=exp(2i(-e)^(3/2)/3) for e<0. Interpret negative-frequency oscillatory integral with regulator. For S large negative its stationary phase is e=-S², spatial shape exp(-|S|X), amplitude proportional sqrt(|S|), consistent with incoming adiabatic bound state; no incoming propagating wave. Positive e terms carry outgoing Schr action flux proportional k|a|². Normalize: density P(e)=2 sqrt(e) exp(-4 e^(3/2)/3) for e>0 (integral 1 by y=e^(3/2)). Mean e=(3/4)^(2/3) Gamma(5/3)=0.7451998204015127. Prediction for mean emitted angular frequency excess: C0*(nu/Z)^(2/3)/(2m)^(1/3), C0 as above, with no fitted coefficient in this reduced model. Flux-weighted distribution, not the amplitude spectrum. A rigorous incoming/outgoing asymptotic completeness proof and convergence from the full wave equation remain open; the Fourier solution and its normalized positive-frequency flux shape are exact for the stated reduced ansatz.

For finite-range potential perturbation V(x) of transformed bulk, choose zero-wavenumber critical solution f with tail 1 and f(0)=C; vary spring from independently calibrated critical value. Wronskian at threshold, holding initial value f(0) fixed, gives derivative of far slope = C²/Z per unit w². Therefore predicted low-frequency effective Robin ramp is nu_eff=C² nu/Z, and mean coefficient relative to original scale C0*C^(4/3). This is low-energy matching, not a proof of uniform dynamical reduction; same finite-difference Wronskian follows by summation by parts. A flat Klein-Gordon string with exactly the same boundary and bulk operator is an exact nonhyperbolic surrogate (PS65-66 degeneracy extended to the driven system); no curvature or arithmetic identified by this release law.

## Executed full-wave experiment
Finite mass-normalized chain, trapezoid entrance mass M=1+Zh/2, interior masses Zh, outer Dirichlet. Exact semi-discrete E,J and work equations; complex velocity-Verlet. Prepare lowest normalized positive-frequency eigenmode at spring detuning -0.12, sweep linearly to +0.12; rate choices 0.001,0.00025,0.0000625. Controls: cusp, truncated positive inverse-square potential, seeded random finite-range potential in the transformed wave equation; these are investigator-selected material controls, not emergent geometry. Critical spring calculated by bounded threshold transfer, not fitted to spectral outcomes. No prime/zeta inputs. The flat KG surrogate is exact operator identity, not separate numerical execution. Final exact finite-chain eigenmode projections separate positive and negative frequencies; above-edge lowest final eigenvalue checked. The finite-box spectral distribution estimates outgoing spectrum; not a direct infinite-port flux measurement, and late reflected waves cannot be completely excluded. Tail localization diagnostic at endpoint only.

Local execution using NumPy/SciPy/Numba. Initial compilation failed because builtin abs(array) unsupported by Numba; replaced with np.abs(array), no model change. Eleven completed calculations: nine base settings, two refined cusp settings. All assertions in completed cases passed. Twelfth, larger-box slow cusp, timed out (not verified). Max absolute energy/work residual 1.13034e-6; max action residual 2.18e-14; projection sum rules each <1e-8. Refined cusp max negative action 4.90e-7, slow 1.94e-9. Base grid h=.25 dt=.025; L=300 for first two rates, 600 slow. Refined h=.125 dt=.0125; same lengths. Largest endpoint outer-20%-region phase-space fraction 2.92e-5. This is not a rigorous reflection bound.

Results (mean excess frequency, then ratio to original predicted scale):
cusp: .0135395065225, .735037500496; .00542847785397, .742605324588; .00216058650791, .744774803753.
power: .0149574731443, .812016572053; .00617745106995, .845063419310; .00250203901380, .862476743543.
random: .0145985273959, .792529998797; .00594231334537, .812897031056; .00237981345904, .820344427513.
Log-rate slopes: cusp .65927776,.66456236; power .63789144,.65195370; random .64836313,.66008809. Refined cusp ratios .735004222731 and .744776361546. Slow refined cusp relative error against analytic C0 = -0.0568249%; slow base -0.0570339%. Discrete critical spring .45, .430841874923, .443627783862 respectively. Independent threshold-transfer calculation after runs gave C=1,1.12941226630452,1.07877521944597 and predicted coefficients .745199820401513,.876481475801219,.824481073357917. Slow control relative discrepancies -1.60% and -0.50%, respectively. Not a fit. Further slower runs and larger box checks required. These numerical results support an ordinary driven edge-release universality class, not a fundamental arithmetic law. A broad RH-as-physics hypothesis is neither established nor excluded. No claim of literature novelty; preliminary public search did not establish priority.

Physical measurement: calibrate taper, entrance mass, coupling and spring, prepare bound-mode quadratures, ramp through release and measure outgoing energy spectrum divided by angular frequency, alongside spring work and integrated action. Compare independently measured threshold contact amplitude for a local defect. Predict 2/3 frequency-width scaling and the above flux density in the slow limit. Finite length, loss, ramp endpoints and carrier nonadiabaticity are nuisance parameters; full spectral shape (beyond mean), laboratory verification and independent replay outstanding.

## Executed reproduction
Save as ps74.py; OPENBLAS_NUM_THREADS=1 python ps74.py. The final large-box call is included as an explicitly unfinished check; can comment it out to reproduce the eleven completed cases. No CI claim.

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from numba import njit
m=.5; Z=.4; det=.12
@njit
def integrate(d,o,y,p,steps,dt,shift):
    n=len(y); E0=.5*(np.vdot(p,p).real+np.sum(d*np.abs(y)**2)+2*np.sum(o*(y[:-1].conj()*y[1:]).real))
    J0=-np.vdot(y,p).imag
    work=0.; d0=d[0]; a=np.empty(n,np.complex128)
    for i in range(n):
        a[i]=-d[i]*y[i]
        if i>0:a[i]-=o[i-1]*y[i-1]
        if i<n-1:a[i]-=o[i]*y[i+1]
    for j in range(steps):
        old=abs(y[0])**2
        p+=.5*dt*a
        y+=dt*p
        d[0]=d0+shift*(j+1)/steps
        for i in range(n):
            a[i]=-d[i]*y[i]
            if i>0:a[i]-=o[i-1]*y[i-1]
            if i<n-1:a[i]-=o[i]*y[i+1]
        p+=.5*dt*a
        work+=.25*shift/steps*(old+abs(y[0])**2)
    E=.5*(np.vdot(p,p).real+np.sum(d*np.abs(y)**2)+2*np.sum(o*(y[:-1].conj()*y[1:]).real))
    J=-np.vdot(y,p).imag
    return E0,J0,E,J,work,y,p

def run(kind,rate,h=.25,dtmax=.025,L=300.):
    n=round(L/h); x=np.arange(n)*h; M=1+Z*h/2
    d=np.full(n,m*m+2/h**2); o=np.full(n-1,-1/h**2); o[0]=-Z/h/np.sqrt(M*Z*h)
    if kind=='power':d[1:]+=(.06/(1+x[1:])**2)*(x[1:]<20)
    if kind=='random':
        rng=np.random.default_rng(20261205); a=rng.permutation(np.array([-.012,-.008,-.004,0.,.004,.008,.012,.016]))
        d[1:]+=np.where(x[1:]<8,a[np.minimum(x[1:].astype(int),7)],0.)
    u=np.ones(n)
    for i in range(n-2,0,-1):u[i-1]=-((d[i]-m*m)*u[i]+o[i]*u[i+1])/o[i-1]
    crit=m*m-o[0]*u[1]/u[0]
    d[0]=crit-det/M
    vals,vs=eigh_tridiagonal(d,o,select='i',select_range=(0,1)); assert 0<vals[0]<m*m<vals[1],vals
    omega=np.sqrt(vals[0]); y=vs[:,0].astype(complex)/np.sqrt(omega); p=-1j*omega*y
    steps=int(np.ceil(2*det/rate/dtmax)); dt=2*det/rate/steps
    E0,J0,E,J,W,y,p=integrate(d,o,y,p,steps,dt,2*det/M)
    assert eigh_tridiagonal(d,o,select='i',select_range=(0,0),eigvals_only=True)[0]>m*m
    vals,vs=eigh_tridiagonal(d,o); w=np.sqrt(vals); Y=vs.T@y; P=vs.T@p
    plus=.25*w*abs(Y+1j*P/w)**2; minus=.25*w*abs(Y-1j*P/w)**2
    assert abs(np.sum(plus-minus)-J)<1e-8 and abs(np.sum(w*(plus+minus))-E)<1e-8
    mean=np.sum((w-m)*plus)/np.sum(plus); neg=np.sum(minus)
    tail=np.sum(abs(y[int(.8*n):])**2+abs(p[int(.8*n):])**2)/np.sum(np.abs(y)**2+abs(p)**2)
    scale=(rate/Z)**(2/3)/(2*m)**(1/3)
    wb=(crit*M+Zm(h)-Z/h)
    print(kind,rate,h,dt,L,'wcrit',wb,'initial',omega,'mean',mean,'ratio',mean/scale,'neg',neg,'work',W,'balance',E-E0-W,'Jerr',J-J0,'tail',tail,flush=True)
    assert abs(J-J0)<1e-9
    assert abs(E-E0-W)<1e-4
    return mean,neg,tail, E-E0-W

def Zm(h):return Z*m-Z*m*m*h/2
if __name__=='__main__':
    rates=[.001,.00025,.0000625]
    for kind in ['cusp','power','random']:
        vals=[run(kind,r,L=300 if r>=.00025 else 600) for r in rates]
        print('slopes',kind,np.diff(np.log([a[0] for a in vals]))/np.diff(np.log(rates)),flush=True)
    for r in [.001,.0000625]:
        a=run('cusp',r,h=.125,dtmax=.0125,L=300 if r>=.00025 else 600)
    run('cusp',.0000625,L=900)
~~~

Independent static threshold contact coefficient check (executed separately; same d,o,u construction): C=u[0]*sqrt(Z*h/M); coefficient=(3/4)**(2/3)*scipy.special.gamma(5/3)*C**(4/3).

RESUME HERE: audit signs and normalization of Fourier release law; complete box check using efficient tridiagonal spectral moment evaluation or time-windowed open-port integration, then test full shape and reverse capture/hysteresis rather than repeat threshold fitting. Manager audit requested via this note; no direct dispatch or independent audit receipt. No substantial arithmetic-specific fundamental discovery or decisive broad falsification.
