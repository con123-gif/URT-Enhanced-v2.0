# P-U124 — review of mediator instability; nonlinear compressibility balance and soft mode
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact energy identity, model stability boundary, and finite runs. P1/G1 OPEN. Manager handoff. Prior U122 (0313f89e92e813c8bda8443cd3db99224122bac4) retrieved; radial flux/domain verification still open. Concurrent U123 (live blob 80f4d874) and U123 local-current review (20d4b38f) found after initial runs; overlap classified REVIEW/AGREE, not new. U54 point-resonator mediator differs from bulk density model. Distinct extension is local repulsion vs reciprocal attraction, positive nonlinear excess energy and quadratic soft-mode prediction at balance. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD a6576808 (M139 head/tail); summary 134fb282 PASS unrelated 2de9b5b. Historical auxiliary files and conversation retrieval incomplete. Independent RH lane, not a native Cathedral operator. No protected files, schedules or gates edited.

Physical hypothesis: independently generated competing local repulsion and finite-speed screened attraction might yield a universal soft energy threshold and an arithmetic hierarchy. Use 1D periodic dimensionless model, reference length screening length a, time m a²/hbar; rho0 reference normalized density, alpha coupling, g contact repulsion, c mediator speed; chosen controls, not inferred constants. In background-shifted frame r=|psi|²-rho0, i psi_t=-psi_xx/2+(g r-alpha u)psi, u_tt=c²(u_xx-u+alpha r). Finite mediator speed does not give the nonrelativistic matter field a strict light cone. Exact conserved excess energy (spatial mean):
H=mean[|psi_x|²/2+u_x²/2+u_t²/(2c²)+(u-alpha r)²/2+(g-alpha²)r²/2].
This follows from reciprocal Hamiltonian equations or integration by parts on periodic domain. For g>=alpha² all terms nonnegative, the uniform background is a global minimum at fixed norm. For g>alpha², mean(r²)<=2H/(g-alpha²) at all times for smooth solutions conserving H; at equality no domain-independent density bound follows from this expression. This is a nonlinear energy bound, not a dissipative attractor. Coupling balance is material-dependent, not universal 1/2. No primes or zeta input.

For q>0 linearization gives (s+A)(s+B)=C, s squared growth rate, A=q^4/4+g rho0 q², B=c²(1+q²), C=alpha² rho0 q² c². With g>=0, alpha>0, rho0>0, c>0, positive root iff (q²/4+g rho0)(1+q²)<alpha² rho0. Thus for g<alpha² an interval of sufficiently small nonzero q is unstable in continuum; finite box may exclude it. For g>=alpha² every nonzero q is oscillatory. At exact balance g=alpha² the low branch obeys omega²=(1/4+alpha² rho0) q^4+O(q^6) for fixed c>0 as q->0, by expanding AB-C and A+B; coefficient independent of mediator speed but dependent on density and coupling. For g>alpha², omega²=(g-alpha²)rho0 q²+O(q^4). For g<alpha², growth²=(alpha²-g)rho0 q²+O(q^4). Limit not uniform as c->0. Thus measure transition from acoustic dispersion to quadratic soft mode at independently measured compressibility balance, and change density to test coefficient. No logarithmic spectrum predicted. Energy positivity is exact for the model, not evidence of RH physical law.

Executed local container OPENBLAS_NUM_THREADS=1 python u123.py (22 runs in unshifted convention, initial review), u123_balance.py (12 runs unshifted; relative energy precision inadequate at tiny amplitude), u123_shift.py (12 final runs, background removed from both force and energy). Shift reduces spurious uniform-background splitting oscillation without changing continuum density equations. All programmed guards passed. Initial review at q=1, rho0=alpha=1,g=0,t=8, predicted/observed density gain for c=.25,1,4,infinity: 4.223670/4.223662,18.519756/18.519409,26.484352/26.477227,27.308233/27.308119. c=1 refined dt=.0025,N256 trace error 4.685e-6 vs 1.873e-5. alpha=0 measured -0.653643621 oscillation; rho0=.5 marginal measured .999966635; rho0=2 measured 176.762689 vs 176.766791; g=.5 stable measured -.921862172. Broadband random/power controls c=1 both dominant gain q=.75 at L=8pi, random doubled domain q=.875, showing ordinary continuous scale selection and sampling sensitivity. Instantaneous control q=.75. Two random seeds, no genuine spiral retest. Review reproduces U123 broad result, not discovery.

Final shifted balance runs: g=alpha=rho0=1, cosine initial amplitude 1e-5 with linear eigenvector mediator displacement, zero velocities. For rows c,q, analytic omega/q², predicted density ratio at t=q^-2, measured ratio, max normalized trace discrepancy:
.25,.25,.787785550,.705416631,.705414748,1.883e-6
.25,.125,.996502882,.543241719,.543230440,1.128e-5
1,.25,1.062281466,.486880562,.486828422,5.214e-5
1,.125,1.102808813,.451091100,.450878460,2.126e-4
4,.25,1.089526433,.462905192,.462688904,2.163e-4
4,.125,1.110606862,.444117869,.443258330,8.595e-4.
Expected limiting coefficient sqrt(1.25)=1.118033989. Ratios listed are analytic predictions; numerical check is actual time trace, not an independent fitted frequency. At c=.25 convergence slower, as expected. For final random seed17/18 and power broadband initial density RMS .05, g=1 and 1.5, all six maximum sampled density RMS .05 (initial value; no observed increase). Initial excess energies for g=1: .0018478374,.0018295704,.0001765195; g=1.5: .0024728374,.0024545704,.0008015195. For g=1.5 theoretical RMS upper bounds from exact energy are ~.09946,.09909,.05662, all above sampled maximum .05. Unequal initial energies preclude geometry preference. Final max norm error 1.10e-13, max absolute energy density error 7.405e-8; max relative excess energy error .001389 (tiny mode at c=4,q=.125), no relative-energy guard, relative error reported separately. No final balance timestep refinement; initial unshifted q=1 refinement does not certify these runs. Prepared modes, 1D, finite periodic boxes, no dealiased continuum check, selected coupling/repulsion, two random seeds, no true golden or RH spiral interaction retest, no lab or independent CI validation. No autonomous arithmetic spectrum or universal critical threshold. No substantial discovery merits notification.

## Executed final script u123_shift.py
~~~python
import numpy as np, json
from scipy.optimize import brentq

def run(c=1.,q=1.,rho0=1.,g=0.,alpha=1.,kind='mode',N=128,L=8*np.pi,dt=.005,end=8,seed=17,eps=1e-5):
    # dimensionless: hbar=m=kappa=lambda=1; mediator speed c; c=inf instantaneous.
    x=np.arange(N)*L/N; k=2*np.pi*np.fft.fftfreq(N,L/N); K=k*k; dx=L/N
    A=q**4/4+g*rho0*q*q; D=q*q+1
    if np.isinf(c): z=alpha**2*rho0*q*q/D-A
    else:
        B=c*c*D; C=alpha**2*rho0*q*q*c*c
        z=2*(C-A*B)/(A+B+np.sqrt((A-B)**2+4*C))
    rng=np.random.default_rng(seed)
    if kind=='mode':
        dr=eps*np.cos(q*x); U=alpha*dr/(D+(0 if np.isinf(c) else z/c**2)) if alpha else np.zeros(N)
    else:
        modes=np.arange(1,13); w=np.ones(12) if kind=='random' else modes.astype(float)**(-1.5)
        dr=np.sum(w[:,None]*np.cos(modes[:,None]*2*np.pi*x/L+rng.uniform(0,2*np.pi,12)[:,None]),axis=0);dr*=eps/np.std(dr)
        U=alpha*np.fft.ifft(np.fft.fft(dr)/(1+K)).real
    psi=np.sqrt(rho0+dr).astype(complex); u=U.copy(); v=np.zeros(N)
    ph=np.exp(-.25j*dt*K)
    if not np.isinf(c):
        omega=c*np.sqrt(1+K); co=np.cos(omega*dt/2); si=np.sin(omega*dt/2)
    def free(psi,u,v):
        psi=np.fft.ifft(np.fft.fft(psi)*ph)
        if not np.isinf(c):
            uf=np.fft.fft(u); vf=np.fft.fft(v);u=np.fft.ifft(co*uf+si/omega*vf).real;v=np.fft.ifft(co*vf-omega*si*uf).real
        return psi,u,v
    def static(r):return alpha*np.fft.ifft(np.fft.fft(r-rho0)/(1+K)).real
    def obs():
        r=abs(psi)**2; U=static(r) if np.isinf(c) else u
        ke=np.mean(abs(np.fft.ifft(1j*k*np.fft.fft(psi)))**2)/2
        E=ke+np.mean(g*(r-rho0)**2/2-alpha*U*(r-rho0)+(U*U+np.fft.ifft(1j*k*np.fft.fft(U)).real**2)/2)
        if not np.isinf(c):E+=np.mean(v*v)/(2*c*c)
        a=np.fft.fft(r-r.mean())/N
        return E,r.mean(),a
    E0,n0,a0=obs(); mxE=mxN=0.; maxrms=0.; ts=[]; ys=[]; idx=round(q*L/(2*np.pi)); maxerr=0
    for i in range(round(end/dt)+1):
        if i%round(.1/dt)==0 or i==round(end/dt):
            E,n,a=obs();maxrms=max(maxrms,float(np.std(abs(psi)**2)));mxE=max(mxE,abs(E-E0));mxN=max(mxN,abs(n-n0));ts.append(i*dt);ys.append((a[idx]/a0[idx]).real)
        if i==round(end/dt):break
        psi,u,v=free(psi,u,v);r=abs(psi)**2
        if np.isinf(c):u=static(r)
        psi*=np.exp(-1j*dt*(g*(r-rho0)-alpha*u))
        if not np.isinf(c):v+=dt*c*c*alpha*(r-rho0)
        psi,u,v=free(psi,u,v)
    E,n,a=obs();t=np.array(ts);y=np.array(ys);pred=np.cosh(np.sqrt(z)*t) if z>=0 else np.cos(np.sqrt(-z)*t)
    if kind=='mode':maxerr=float(np.max(abs(y-pred))/max(1,np.max(abs(pred))))
    growth=abs(a[1:13]/a0[1:13]) if kind!='mode' else None
    out=dict(max_density_rms=maxrms,initial_relative_energy=float(E0),eps=eps,c=str(c),q=q,rho0=rho0,g=g,alpha=alpha,kind=kind,N=N,L=L,dt=dt,end=end,z=float(z),prediction=float(pred[-1]),measured=float(y[-1]),max_relative_trace_error=maxerr if kind=='mode' else None,energy_error=float(mxE),norm_error=float(mxN),dominant_gain_q=float(k[1+np.argmax(growth)]) if growth is not None else None,gains=growth.tolist() if growth is not None else None)
    assert mxN<1e-10 and mxE<2e-7,(mxN,mxE)
    if kind=='mode':assert maxerr<.004,maxerr
    return out
if __name__=='__main__':
    cases=[dict(c=c,q=q,g=1.,L=2*np.pi/q,end=1/q**2,dt=.005 if c==4 else .01) for c in [.25,1.,4.] for q in [.25,.125]]
    cases += [dict(c=1.,g=g,kind=kind,eps=.05,end=12,seed=seed) for g in [1.,1.5] for kind,seed in [('random',17),('random',18),('power',17)]]
    for case in cases: print(json.dumps(run(**case)),flush=True)
~~~

Earlier unshifted review can be replayed using same run function changing u=U.copy() to u=alpha*rho0+U, static source r-rho0 to r, both energy terms involving r-rho0 to r, potential g*(r-rho0)-alpha*u to g*r-alpha*u, kick source r-rho0 to r. For reported initial relative energy subtract (g-alpha²)*rho0²/2. Use following earlier case list (22):
~~~python
cases=[dict(c=c,q=q) for c in [.25,1.,4.,np.inf] for q in [.5,1.,1.5]]+[dict(c=1.,q=1.,alpha=0.),dict(c=1.,q=1.,rho0=.5),dict(c=1.,q=1.,rho0=2.),dict(c=1.,q=1.,g=.5),dict(c=1.,q=1.,dt=.0025,N=256),dict(c=1.,kind='random'),dict(c=1.,kind='power'),dict(c=1.,kind='random',seed=18),dict(c=np.inf,kind='random'),dict(c=1.,kind='random',L=16*np.pi,N=256)]
for case in cases: print(json.dumps(run(**case)),flush=True)
~~~
The intermediate unshifted balance run used the final balance case list. These replay instructions are a textual reconstruction of the exact source changes; final shifted script is verbatim.

Manager handoff / RESUME HERE: do not repeat bulk threshold or soft-mode scans. U123 and its local-current review already closed bulk linear threshold internally; this extension supplies nonlinear energy balance and quadratic soft mode, but not a fundamental law. Next distinct physical investigation: localized causal-mediator vortex with independent disk flux and domain enlargement, as U122 outstanding; compare matched energy random and golden/power preparations only after localization and flux checks. No schedule changes, no gate promotion.
