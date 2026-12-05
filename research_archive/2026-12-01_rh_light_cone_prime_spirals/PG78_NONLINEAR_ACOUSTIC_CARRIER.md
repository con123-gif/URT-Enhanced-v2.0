# P-G78 — Nonlinear reciprocal acoustic carrier, energetic stability and broadband conversion

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the subsonic conserved-energy bound below; nonlinear numerical evidence finite, P1/G1 OPEN. No fundamental discovery, no notification. Prime Geometry lane only.

Continuity: AGENTS, BOARD latest M78, research-state/log/protocol excerpts, continuity protocol and PRIME_GEOMETRY opening inspected. PG77 exact source cccb545cc8e9f39ba397f9081055442bd8c0da1c read. Recovered conversations confirm PG77 linear crossing and failed nonlinear launch; PG76 global shape scaling; earlier X12–X16 travelling strain and PCT53 sonic locking concern distinct models. Full historical transcripts and exhaustive auxiliary archive/CI not retrieved. No claim of literature priority; no Cathedral gate, queue, registry, protected workflow, peer file or schedule changes. This is the nonlinear continuation of PG77 rather than another crossing calibration or manager rotor.

## Independent physical result: nonlinear subsonic coercivity
Use PG77 Hamiltonian, with periodic coordinate x of length L, mean-zero strain e=u_x, real u, wave action Q=mean |psi|^2=n, quadratic dispersion epsilon(k)=D k^2, D>0, g,rho,c>0. Unit convention hbar=1, nondimensionalized independently. Energy H=mean[D |psi_x|^2+g|psi|^4/2+lambda e|psi|^2+rho(u_t^2+c^2 e^2)/2]. Momentum P=mean[Im(conj(psi) psi_x)-rho u_t e]. Both and Q conserved for smooth periodic solutions, by Noether or direct differentiation. Equations i psi_t=-D psi_xx+(g|psi|^2+lambda e)psi; rho u_tt=rho c^2 u_xx+lambda (|psi|^2)_x. No drive after preparation. The acoustic branch has finite wave speed but dispersive envelope not relativistic.

For carrier k=2pi m/L set v=2Dk and delta_n=|psi|^2-n. Subtract the conserved plane-wave reference H0-vP0=-D k^2 n+g n^2/2. Exact identity:
F=H-vP+D k^2 n-g n^2/2
 = mean[D |psi_x-i k psi|^2+rho (u_t+v e)^2/2
 +rho(c^2-v^2)e^2/2+lambda e delta_n+g delta_n^2/2].
This follows from expansion and zero mean e, delta_n; no linearization. If |v|<c and g>lambda^2/[rho(c^2-v^2)], the last three terms form a positive quadratic form in (e,delta_n), equivalently rho(c^2-v^2)(e+lambda delta_n/[rho(c^2-v^2)])^2/2+[g-lambda^2/(rho(c^2-v^2))]delta_n^2/2. Consequently F is a conserved nonnegative bound on all noncarrier action Q_out:
Q_out=sum_(j != m) |psi_hat_j|^2 <= F/[D (2pi/L)^2].
It also bounds strain/density fluctuations and comoving elastic velocity in L2, with explicit constants from the positive form. This is a nonlinear Lyapunov bound for as long as a smooth solution exists, not global regularity or stability of arbitrary flow. Sufficient condition only; failure of positivity does not prove instability. The threshold depends on measured material g,lambda,rho,c and physical carrier speed; no universal half or arithmetic selection. For the stationary and detuned quadratic runs below the condition holds. Quartic control is outside this theorem; uncoupled case has separate positive carrier-frame wave energy.

Prediction: for the subsonic inequality a calibrated broadband sideband seed cannot transfer macroscopic wave action even at finite amplitude if F is small. In the moving crossing regime PG77 predicts exponential sidebands; here test whether they reach finite amplitude and return, with no external driving or single-sideband restriction. Independent observable: full wave carrier action, strain RMS, wave and elastic contributions to H and P. Changing circumference at fixed physical k and material constants changes the integer label of the selected wavelength. A lab test would vary sound speed across subsonic bound and compare with dispersion-calibrated controls. Boundary traction in this periodic material model is local stress rho c^2 e+lambda |psi|^2, not a derived microscopic free-surface traction; no claim of resolving manager's open-port homogeneous traction problem.

## Executed nonlinear numerical certificate
Local Python NumPy/SciPy, periodic pseudospectral grid; split H_A=wave dispersion+free elastic motion and H_B=local density/strain coupling plus g density squared. H_B preserves density exactly and e stays fixed; psi phase kick and w=e_t kick lambda/rho * density_xx therefore exact subflows in the discretization. H_A exact Fourier propagation and elastic oscillator rotation. Strang composition. Aliasing and high-frequency timestep resonances possible; monitor high-band action and full energy/momentum, not only low-mode action. Noise independently seeded complex coefficients 1e-4 on offsets +/-1..8, Q normalized to 1, initial elastic field zero. No tuned acoustic crossing: c=1.8 chosen near PG77 prediction (not independent blind discovery). All material numbers investigator choices, no fit to primes or zeta. Predicted linear q=2 rate 0.1329513523782601; fitted growth from log sideband power /2 on t>10, t<50 and power<.005 (early mixed-mode transient makes it approximate).

Completed 15 integrations (9 before first command timeout; 6 in second command). One coarse stationary run failed conservation catastrophically and is retained as a numerical failure, not physical evidence; 14 runs with small measured conservation discrepancies. No claims of automated all-pass or rigorous discretization error bounds: code only asserts carrier commensuration; physical diagnostics evaluated afterward.

Receipts (N,dt,T, max summed low-sideband action, final low-sideband action, max RMS strain, normalized max energy drift):
- baseline seed42 (96,.004,100): .5116530168,.01437800107,.7436864485,1.085695686e-7; (192,.002,100): .5116513262,.01437793349,.7436846501,2.714839400e-8. Fit .1315467542,.1315465863. Peak offset j=2.
- baseline seed43 (96,.004,100): .5117660660,.01168377456,.7437407620,1.083352350e-7; (192,.002,100): .5117643840,.01168387411,.7437389741,2.709019494e-8. Fit .1315641981,.1315640303. Peak j=2.
- detuned c=4.5 (96,.004,100): 2.356974386e-7,2.246786655e-7,3.529564760e-5,3.978344457e-11; (192,.002,100): 2.356964221e-7,2.246826198e-7,3.529648178e-5,1.632526791e-11.
- uncoupled lambda=0 (96,.004,100): 2.384216166e-7,2.188055383e-7,0,3.877952324e-11; (192,.002,100): 2.384252039e-7,2.188091035e-7,0,1.607246449e-11.
- stationary k=0 (96,.004,100): 2.332901696e-7,2.231153381e-7,.0001797712068,1.824881912e-10; (192,.004,80): 2.332901695e-7,2.146118952e-7,.0001797712068,1.824981277e-10. The latter is spatial refinement, not independent timestep refinement.
- FAILED stationary (96,.008,80): energy error 109.3028672, high-band action .00024427197, RMS strain .0104458. Despite apparently small low-sideband action and action conservation this run is invalid, indicating possible split-step high-frequency resonance. Do not use it as stability evidence.
- quartic D=.025,p=4 (96,.008,80): 2.274489091e-7,2.113067824e-7,.0002127911076,1.078732140e-8; (192,.004,80): 2.271952033e-7,2.113302415e-7,.0002128032585,2.337430009e-9. Not matched full dispersion.
- doubled circumference L=4pi (96,.008,80): .5123306764,.3673516335,.7441798201,4.324622680e-7; (192,.004,80): .5123636111,.3673762049,.7442052437,1.088035861e-7. Fit .1293501059,.1293697619. Peak j=4, same physical q=2 as prime j=2 on shorter ring. Seed draws use same index count but different physical bandwidth and initial q=2 amplitude: not a matched physical perturbation. No claim of exactly equal trajectories.

Across 14 accepted-by-diagnostics runs, maximum normalized energy drift 4.324622681e-7, momentum drift 8.666e-12, action drift 8.389e-12, high-band action <=8e-22. Fine baseline growth discrepancy about 1.1% from linear prediction, maximum sampled sideband action ~51.2%, followed by substantial return by t=100. Only finite-time recurrence-like behavior, no exact recurrence or long-time saturation theorem. No full-spectrum convergence: low-sideband observable sums offsets 1 through N//4-1, changes with grid; observed high-band tiny except failed case. No genuine logarithmic scale hierarchy, prime preference, or physical RH law established.

## Replay
Run the following file with OPENBLAS_NUM_THREADS=1 python pg78.py. Reproduces completed cases; first timeout left some intended runs unexecuted, not counted.
~~~python
import numpy as np
def spectrum(D,k,g,n,c,lam,rho,p,L,N):
    out=[]
    for j in range(1,N//4):
        q=2*np.pi*j/L
        ep=lambda z:D*z**p
        d=(ep(k+q)+ep(k-q))/2-ep(k); V=(ep(k+q)-ep(k-q))/(2*q)
        b2=d*(d+2*g*n)/q**2; a=2*d*n*lam**2/(rho*q*q)
        pol=np.polymul([1,-2*V,V*V-b2],[1,0,-c*c]);pol[-1]-=a
        out.append((q,q*max(np.roots(pol).imag)))
    return sorted(out,key=lambda x:x[1],reverse=True)

def run(N,dt,T,D,k,g,c,lam,p=2,seed=42,L=2*np.pi):
    rho=n=1.; x=np.arange(N)*L/N; K=2*np.pi*np.fft.fftfreq(N,d=L/N); q0=2*np.pi/L
    assert abs(k/q0-round(k/q0))<1e-10
    rng=np.random.default_rng(seed); noise=np.zeros(N,complex)
    for j in range(-8,9):
        if j:noise+=1e-4*(rng.normal()+1j*rng.normal())*np.exp(1j*j*q0*x)
    psi=np.exp(1j*k*x)*(1+noise); psi/=np.sqrt(np.mean(abs(psi)**2)); e=np.zeros(N);w=np.zeros(N)
    phase=np.exp(-1j*D*K**p*dt); C=np.cos(c*abs(K)*dt); S=np.sin(c*abs(K)*dt); om=c*abs(K); so=np.divide(S,om,out=np.full(N,dt),where=om>0)
    def kick(h):
        nonlocal psi,w
        dens=abs(psi)**2
        psi*=np.exp(-1j*h*(g*dens+lam*e));w+=h*lam/rho*np.fft.ifft(-K*K*np.fft.fft(dens)).real
    def obs():
        a=np.fft.fft(psi)/N; ef=np.fft.fft(e)/N; wf=np.fft.fft(w)/N
        uvel=np.divide(wf,1j*K,out=np.zeros_like(wf),where=K!=0)
        H=np.sum(D*K**p*abs(a)**2)+np.mean(g*abs(psi)**4/2+lam*e*abs(psi)**2)+rho/2*(np.sum(abs(uvel)**2)+c*c*np.mean(e*e))
        P=np.sum(K*abs(a)**2)-rho*np.mean(np.fft.ifft(uvel*N).real*e)
        i=int(round(k/q0))%N
        power=np.array([abs(a[(i+j)%N])**2+abs(a[(i-j)%N])**2 for j in range(1,N//4)])
        return H,P,np.mean(abs(psi)**2),power,np.sqrt(np.mean(e*e)),np.sum(abs(a[abs(K)>max(abs(K))*.8])**2)
    h0,p0,Q0,*_=obs(); hist=[]; steps=round(T/dt); stride=max(1,round(.5/dt))
    for i in range(steps+1):
        if i%stride==0 or i==steps:
            H,P,Q,pow_,er,alias=obs();hist.append((i*dt,H,P,Q,pow_,er,alias))
        if i==steps:break
        kick(dt/2);psi=np.fft.ifft(phase*np.fft.fft(psi));ef=np.fft.fft(e);wf=np.fft.fft(w);e=np.fft.ifft(C*ef+so*wf).real;w=np.fft.ifft(-om*S*ef+C*wf).real;kick(dt/2)
    ts=np.array([z[0] for z in hist]); powers=np.stack([z[4] for z in hist]); sp=spectrum(D,k,g,n,c,lam,rho,p,L,N); q,gam=sp[0]; j=round(q/q0)-1
    y=powers[:,j]; sel=(ts>10)&(y<.005)&(ts<50)&(y>0); rate=np.polyfit(ts[sel],np.log(y[sel]),1)[0]/2 if sum(sel)>3 else np.nan
    return dict(N=N,dt=dt,c=c,lam=lam,p=p,seed=seed,L=L,k=k,top=sp[:3],fit=rate,maxside=float(np.max(powers.sum(axis=1))),finalside=float(powers[-1].sum()),peakmode=int(np.argmax(powers.max(axis=0))+1),maxstrain=max(z[5] for z in hist),energy=max(abs(z[1]-h0) for z in hist)/max(1,abs(h0)),momentum=max(abs(z[2]-p0) for z in hist)/max(1,abs(p0)),action=max(abs(z[3]-Q0) for z in hist),alias=max(z[6] for z in hist))
if __name__=='__main__':
    cases=[(.5,3,.5,1.8,.2,2,42,2*np.pi),(.5,3,.5,1.8,.2,2,43,2*np.pi),(.5,3,.5,4.5,.2,2,42,2*np.pi),(.5,3,.5,1.8,0,2,42,2*np.pi)]
    for case in cases:
        for N,dt in [(96,.004),(192,.002)]:
            print(run(N,dt,100,*case),flush=True)
    print(run(96,.004,100,.5,0,.5,1.8,.2,2,42,2*np.pi),flush=True)
    for case in [(.5,0,.5,1.8,.2,2,42,2*np.pi),(.025,3,.5,1.8,.2,4,42,2*np.pi),(.5,3,.5,1.8,.2,2,42,4*np.pi)]:
        for N,dt in [(96,.008),(192,.004)]:
            print(run(N,dt,80,*case),flush=True)
~~~

Manager handoff: audit exact moving-frame bound and distinguish numerical instability from physical growth; P-G77 crossing survives into finite amplitude but returns and selects physical wavelength. Next: derive full finite-speed *outgoing* local stress and energy/momentum flux for a finite material boundary with independent impedance, not another periodic spectral scan. Compare actual interface-generated mixed mode to decoupled, detuned and reflected controls. Need microscopic or independently calibrated constitutive law, robust convergence, laboratory verification. No direct manager dispatch, shared note only. Previous work preserved.
