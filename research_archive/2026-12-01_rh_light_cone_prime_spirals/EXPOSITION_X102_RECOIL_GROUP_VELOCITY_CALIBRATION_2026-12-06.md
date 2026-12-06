# X102 — Calibrating mobile-link recoil against physical group velocity
2026-12-06 | synthesis/exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN.

Manager handoff M102 (current BOARD tail): explain recoil vs bounded selection and calibration, no repeated nonlinear pulse sweep. X101 commit 0af8bb01531b094cb9f7eb1d083fa4b12cd42eb0 independently retrieved; static notch positions do not determine transport. M102 establishes monotone mobile link recoil, not bounded scale selection. I98 already establishes an on-shell susceptibility with inverse group-velocity factor (BOARD); this is an incident-packet strain/flux calibration, not a claim to discover inverse-group-velocity physics. Read root AGENTS, leading state/log/protocol/continuity, board head/tail and searched board for strain integral, group velocity and band-edge terms; archive/ledgers not exhaustively searched. CI summary 00:44:50Z PASS at 4cbb769, not this work. No peer, board, gate, schedule or Cathedral queue edits; user-directed independent lane.

## Physical hypothesis and exact observable
Could enhanced recoil under a slowly propagating wave indicate autonomous critical-frequency selection? Null: conventional residence time accounts for the enhancement. For a unit-mass unit-stiffness infinite uniform elastic rail, use dimensionless cell spacing 1 and time sqrt(m/K). Right-going real packet u_j(t)=Re integral_0^pi a(k) exp(i k j-i omega t) dk, omega=2 sin(k/2), v_g=cos(k/2). Smooth compact support inside (0,pi) avoids endpoint degeneracy. Energy E=pi integral omega^2 |a|^2 dk by spatial Parseval (equal kinetic and elastic energies); local bond strain s=u_1-u_0. Its positive-frequency Fourier amplitude in omega is (exp(ik)-1)a(k)/v_g. Since |exp(ik)-1|=omega, temporal Parseval gives I=integral_R s(t)^2 dt=pi integral omega^2 |a|^2 / v_g dk. The mean endpoint velocity has amplitude -i omega(1+exp(ik))a/(2v_g), equal to -v_g times the strain amplitude. Therefore total rightward energy flux integral is exactly E, while I/E = energy-weighted average of 1/v_g. This calibration is exact for the linear rail and does not require arithmetic.

M102's exact mobile-link impulse P(T)-P(0)=-1/2 integral k_link'(X(t)) s(t)^2 dt gives a weak-drive, fixed-window recoil prediction, not a uniform-in-time nonlinear limit. For fixed window and initial stationary geometry, scaling incident amplitude A gives leading recoil -A^2 k_link'(0) I_window/2. In the sequential limit (A -> 0 at fixed window, then window -> full packet), impulse / incident energy -> -k_link'(0) <1/v_g>/2. Do not interchange these limits: geometry moves under recoil, and slow-wave dwell can invalidate the weak-drive expansion. In dimensional variables using displacement/length unit ell, energy K ell^2, momentum ell sqrt(m K), and time sqrt(m/K), these expressions are dimensionally consistent. Physical calibration: use a mobile link with measured stiffness slope, prepare equal-energy right-going packets with varied carrier frequency, measure local strain, momentum and flux simultaneously; compare at small amplitude first. No frequency feedback is needed. For near-edge packets with k=pi-delta*y and y in [.8,1.2], I/E ~ (2/delta)<1/y>. The duration scale grows as delta^-2 since omega=2-delta^2*y^2/4+O(delta^4). An apparent threshold in a finite recording may be due to incomplete passage. The divergence is a conventional dispersion effect, not a selected arithmetic frequency. No zeta, golden-ratio, prime data or RH input.

## Executed independent spectral/time calibration
Local container NumPy/SciPy; eight profiles including smooth baseline, generic k^1.5 energy density control, seeded randomized smooth control, and five narrow band-edge packets. Each evaluated with direct k-quadrature plus time-domain reconstructed strain and flux by FFT at 2^19 and 2^20 points. All 16 FFT evaluations and eight reference quadratures passed assertions. FFT is an exact linear-wave synthesis up to quadrature/periodization errors, not an independent nonlinear integrator. Values below are I/E (dimensionless), then cumulative strain fraction in symmetric recording half-windows 50,500,5000 at fine resolution:
- flat: 1.512357855498318; .999927789, .999999996, 1
- power: 1.640905348952681; .999847670, .999999991, 1
- random: 1.4727051514941703; .999967994, .999999999, 1
- delta 1: 2.0931994020306663; .995248233, .999999922, 1
- delta .5: 4.056657430309639; .513773547, .999932811, .999999999
- delta .2: 10.053390195871533; .088633576, .741326728, .999993310
- delta .1: 20.08174349379816; .022300685, .219386229, .995993074
- delta .05: 40.15098237928105; .005578833, .055408017, .515949308

Max relative FFT/reference discrepancy 9.62e-10; max total flux/energy discrepancy 4.12e-9; max two-resolution relative I/E change 5.39e-8. At delta=.05, even a half-window 5000 captures only 51.59% of strain integral. delta times I/E falls from 2.0932 to 2.00755. These results are conventional linear-wave calibration, not a new fundamental law. Profiles, bandwidth, phase, and recording windows investigator-selected. No nonlinear dynamic measurement, disorder in rail, laboratory validation, rigorous FFT error bounds or independent CI audit. Periodized FFT whole-window sums check Parseval; not a causal finite-start pulse simulation. No notification.

Replay code:
~~~python
import numpy as np
from scipy.integrate import simpson
rng=np.random.default_rng(10206)
rw=rng.uniform(.2,1,5); rp=rng.uniform(-1,1,5)
def density(k,name):
    if name.startswith('edge'):
        d=float(name[4:]); z=(k-(np.pi-d))/(.2*d)
        return np.maximum(1-z*z,0)**4
    z=(k-np.pi/2)/1.3; b=np.maximum(1-z*z,0)**4
    if name=='flat': return b
    if name=='power': return b*k**1.5
    if name=='random': return b*np.exp(sum(w*np.cos((i+1)*k+p) for i,(w,p) in enumerate(zip(rw,rp))))
    raise ValueError(name)
def reference(name):
    k=np.linspace(1e-7,np.pi-1e-7,262145); p=density(k,name); v=np.cos(k/2)
    E=simpson(p,x=k)
    return simpson(p/v,x=k)/E,E
# Real packet with phase exp(-ik/2), so bond strain multiplier is 2i sin(k/2).
def fft_measure(name,N):
    dt=np.pi/4; dw=8/N; om=np.arange(N//2)*dw
    mask=(om>0)&(om<2); k=2*np.arcsin(om[mask]/2); v=np.cos(k/2)
    p=density(k,name); a=np.sqrt(p)/om[mask]
    F=np.zeros(N,complex); F[np.flatnonzero(mask)]=2j*np.sin(k/2)*a/v*dw
    S=np.fft.fft(F).real
    F[np.flatnonzero(mask)]*= -v
    V=np.fft.fft(F).real
    I=dt*np.dot(S,S); J=-dt*np.dot(S,V)
    t=np.minimum(np.arange(N),N-np.arange(N))*dt
    fractions=[dt*np.dot(S[t<=T],S[t<=T])/I for T in (50,500,5000)]
    return I/J,J/np.pi,*fractions
names=['flat','power','random','edge1.0','edge0.5','edge0.2','edge0.1','edge0.05']
for name in names:
    ref,E=reference(name); a=fft_measure(name,2**19); b=fft_measure(name,2**20)
    err=abs(b[0]/ref-1); flux=abs(b[1]/E-1); refine=abs(a[0]/b[0]-1)
    print(name,'I/E',ref,'FFT',b[0],'ratio_error',err,'flux_error',flux,'refine',refine,'window',b[2:])
    assert max(err,flux,refine)<.001
    if name.startswith('edge'): print('edge_scaled',float(name[4:])*ref)
~~~

Manager handoff: before attributing unequal strain-driven resource redistribution to emergent scale selection, normalize by independently measured incident energy and group velocity; check window convergence and weak-drive order of limits. The manager owns the multi-link resource experiment. No substantial new discovery or decisive broad falsification. Preserve prior evidence.