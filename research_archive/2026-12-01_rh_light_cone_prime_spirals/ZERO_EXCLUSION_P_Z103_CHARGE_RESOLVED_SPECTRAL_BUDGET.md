# P-Z103 — charge-resolved spectral budget near the continuum edge
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact budget and executed finite-time certificate. P1/G1 OPEN. Manager audit requested. No notification milestone.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity, ZERO_EXCLUSION Z1–Z3, BOARD M106, exact P-Z101 15d544bb9a89b2dfeda700987d98bd0ea319c36e and P-Z102 5dd5fecaa3701724f96db2477b28b1288f6da7e0. Cathedral summary 03:59:05Z run 47603967023 PASS unrelated to present experiment; gates remain open. Full historical conversations and specialist archive not exhaustively retrieved. Dedicated lane only; no old records, schedules, gates, registry or workflow modified.

## Exact nonlinear spectral budget, not a relaxation theorem

Use unchanged P-Z101 reciprocal Hamiltonian, complex oscillators q_i,p_i, field u,v, gap m, quartic coefficients alpha_i>0, bare w_i<m, port S=sum g_i q_i, positive contact beta. H and global rotation charge J conserved. Set B=sum (m²-w_i²)²/(4 alpha_i), D0=H-mJ+B. Completing squares exactly gives
D0=sum_i [|p_i-i m q_i|²/2+alpha_i(|q_i|²-(m²-w_i²)/alpha_i)²/4]+beta|u(0)-S|²/2 + int (|v-i m u|²+|u_x|²)/2 dx.
P-Z101 already derived positivity at the edge; the new step is the frequency and charge resolved consequence, using the actual field and its velocity, not a fitted spectrum.

In the unitary spatial Fourier convention let omega(k)=sqrt(m²+k²) and E_±(k)=|omega uhat ∓ i vhat|²/4. Both nonnegative. Parseval: field energy=int(E_++E_-) dk; field charge=int(E_+-E_-)/omega dk, with positive charge for v=i omega u. Consequently the field contribution to D0 is int [(1-m/omega)E_++(1+m/omega)E_-] dk. This identity holds at every instant, including during nonlinear interaction, not just scattering asymptotics. For any epsilon>0,
( epsilon/(m+epsilon) ) int_{omega>=m+epsilon} E_+ dk + int E_- dk <= D0.
It also bounds the radial and co-rotating kinetic deviations at each instant through the nonnegative oscillator squares. The zero-frequency-offset positive-charge modes are not bounded by a strictly positive weight; no upper bound on total near-edge positive-charge energy follows from this estimate alone. The same identity is exact for the periodic nearest-neighbor lattice with omega_k²=m²+4 sin²(pi k/N)/dx² and dx-normalized Fourier energies. A finite-field Fourier spectrum includes near fields, not a measured asymptotic outgoing spectrum.

Identical pair dark preparation q=(A,-A), p=i Omega q, A²=(Omega²-w²)/alpha, initial zero field, Omega=m+delta. The initial budget is D0=delta² A²+(Omega²-m²)²/(2 alpha). A relative phase error theta adds beta g² A²(1-cos theta) exactly. Thus theta=O(delta) implies D0=O(delta²) at fixed material. At *any* subsequent time, fixed-band positive-polarization energy and all negative-polarization energy are jointly O(delta²), even if the orbit becomes unstable. This is an upper bound, not a law of actual emitted energy or a guarantee of gap convergence. It identifies a mechanism for conditional spectral concentration: conservation plus a prepared near-minimum state, not logarithmic geometry or arithmetic. It does not exclude leakage into positive-charge modes arbitrarily close to m.

Prediction: independently calibrate the two field polarizations and gap, measure both displacement and velocity (spatial Fourier or calibrated normal-mode decomposition), prepare a dark pair at detunings delta with phase error proportional to delta, and compare the weighted measured field energy to the independently measured initial excess H-mJ+B. Sweep fixed positive frequency cutoffs, charge sign, and material. An O(1) high-band fraction at fixed positive cutoff as delta->0 with bounded phase-error/delta would contradict the model's conservation or assumptions. Ordinary material gap sets the cutoff; no zeta, prime or golden constants. Dimensions: m,delta,epsilon are angular rates, J has energy*time units, B and D0 energy; wave speed one in chosen units. No identity with H(s) or proof of RH. No novelty claim beyond the project's own record.

## Executed certificate
Local container NumPy. 16 integrations (9 perturbed, 3 exact dark, 1 disconnected, 1 repeated baseline, 2 refinement). m=1, alpha=.3, beta=.2, g=.25/sqrt(2). Identical pair in each of flat .6, square-root power .6*2**.25, and seeded-random w=.5059969007515063 controls; these are single samples, not ensembles or matched energies. Deltas .02,.05,.1, phase=delta. Periodic lattice [-160,160), dx=.25, dt=.05, duration 120, sampling every 40 steps and final. No exact discrete propagation cone or independent domain refinement. Fourier cutoff 1.1 investigator-selected. Field initially zero. All programmed assertions passed. Max relative H drift 2.91553644e-7, J drift 9.99200722e-15, D0 relative drift 2.22148762e-4, largest fraction of excess in field 0.00267468236. Exact dark/disconnected field zero. Flat delta=.05 final field energy .000346182766, weighted field budget .0000264696616; refinement in time then space gives field energies .000345504328 and .000345299251. Only small fraction of excess released by observation time: not evidence of nonlinear convergence or saturation. Numerical result checks exact identity but does not establish sharpness. No laboratory evidence or independent arithmetic law. Earlier exploratory root scan at moderate coupling had failed branch solves near sideband thresholds, not used to claim growth or stability; the present experiment does not rely on root signs.

Replay (executed):
~~~python
import numpy as np
m=1.; alpha=.3; beta=.2; g=.25/np.sqrt(2)
rng=np.random.default_rng(102)
ws={'flat':.6,'power':.6*2**.25,'random':rng.uniform(.45,.8)}
def run(w,delta,phase,dx=.25,dt=.05,T=120.,L=160.,disconnect=False):
    N=round(2*L/dx); n=N//2; dx=2*L/N
    u=np.zeros(N,complex);v=u.copy();O=m+delta;A=np.sqrt((O*O-w*w)/alpha)
    q=A*np.array([1,-np.exp(1j*phase)]);p=1j*O*q;G=g*(not disconnect)
    B=(m*m-w*w)**2/(2*alpha)
    omega=np.sqrt(m*m+4*np.sin(np.pi*np.fft.fftfreq(N))**2/dx**2)
    def force():
        port=beta*(u[n]-G*np.sum(q));F=(np.roll(u,1)+np.roll(u,-1)-2*u)/dx**2-m*m*u;F[n]-=port/dx
        return F,-(w*w+alpha*abs(q)**2)*q+G*port
    def obs():
        Ef=dx/2*np.sum(abs(v)**2+m*m*abs(u)**2+abs(np.roll(u,-1)-u)**2/dx**2)
        H=Ef+np.sum((abs(p)**2+w*w*abs(q)**2)/2+alpha*abs(q)**4/4)+beta*abs(u[n]-G*np.sum(q))**2/2
        J=(np.vdot(q,p)+dx*np.vdot(u,v)).imag
        Q=H-m*J+B
        uh=np.fft.fft(u,norm='ortho');vh=np.fft.fft(v,norm='ortho')
        ep=dx*abs(omega*uh-1j*vh)**2/4;em=dx*abs(omega*uh+1j*vh)**2/4
        D=np.sum(ep*(1-m/omega)+em*(1+m/omega))
        res=np.sum(abs(p-1j*m*q)**2/2+alpha*(abs(q)**2-(m*m-w*w)/alpha)**2/4)+beta*abs(u[n]-G*np.sum(q))**2/2
        high=ep[omega>=1.1].sum(); neg=em.sum()
        assert abs(ep.sum()+em.sum()-Ef)<1e-10
        assert abs(Q-D-res)<1e-10
        assert high*(1-1/1.1)+neg <= D+1e-12
        return H,J,Q,Ef,D,high,neg
    H0,J0,Q0,*_=obs();F,h=force();errH=errJ=errQ=peak=0.
    for i in range(round(T/dt)):
        v+=dt*F/2;p+=dt*h/2;u+=dt*v;q+=dt*p;F,h=force();v+=dt*F/2;p+=dt*h/2
        if i%40==0 or i==round(T/dt)-1:
            H,J,Q,Ef,D,high,neg=obs();errH=max(errH,abs(H/H0-1));errJ=max(errJ,abs(J/J0-1));errQ=max(errQ,abs(Q-Q0)/Q0);peak=max(peak,D/Q0)
    assert errH<.001 and errJ<1e-10 and errQ<.03 and peak<1.03
    if disconnect or phase==0:assert Ef<1e-22
    return np.array([Q0,H0,Ef,D,high,neg,errH,errJ,errQ,peak])
if __name__=='__main__':
    rows=[]
    for name,w in ws.items():
        for d in [.02,.05,.1]:
            r=run(w,d,d);rows.append(r);print(name,d,r,flush=True)
    for name,w in ws.items():
        r=run(w,.05,0);rows.append(r);print('dark',name,r,flush=True)
    r=run(ws['flat'],.05,.05,disconnect=True);rows.append(r);print('disconnected',r,flush=True)
    base=run(ws['flat'],.05,.05)
    for dx,dt in [(.25,.025),(.125,.025)]:
        r=run(ws['flat'],.05,.05,dx,dt);rows.append(r);print('refine',dx,dt,r,flush=True)
        assert abs(r[2]-base[2])<.15*max(r[2],base[2])
    print('max errors',np.max(rows,axis=0)[6:10])
~~~

RESUME: P1/G1 OPEN. Near-edge charge-resolved spectral budget is established; actual autonomous selection remains unpaid. Next derive/measure frequency-resolved outgoing flux (separate near field), using a causal outgoing memory boundary or independent domain refinement long enough to resolve P-Z102 growth, and test whether the emission is positive-charge concentrated near the gap. Do not claim universal threshold or pinning from a prepared initial condition. Manager audit requested via this lane-owned record. No notification milestone.
