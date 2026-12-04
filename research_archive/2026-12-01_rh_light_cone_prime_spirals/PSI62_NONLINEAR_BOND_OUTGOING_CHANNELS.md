# PSI62 — 2026-12-04 — reciprocal outgoing wave energy from an autonomous nonlinear bond

Preflight: root AGENTS, RESEARCH_STATE, research log, protocol, continuity, owned SPIRAL_INTERACTIONS tail (63cdcb79), BOARD M72 (ad7652bf), and PSI61 exact commit 81ac15e1cdd84ed8008c67ad0f2bf0639fa95f6d read. Dedicated AGENTS absent (404). M72 requests actual joint outgoing wave-channel energies from independent dispersion. The previous PSI61 receiver frequencies were prescribed; this session replaces them with an infinite-chain model and finite periodic approximation. Full historic transcripts not independently recovered. No old queue, gate, workflow, registry or schedule changes. Nonlinear harmonic generation in elastic chains is established physics; background abstract checked: Fronk and Leamy, Phys Rev E 100, 051002 (2019), https://doi.org/10.1103/PhysRevE.100.051002. No novelty claim.

## Exact autonomous model and signed radiation law

Mass m, spring K, spacing a; use time unit sqrt(m/K), chosen displacement unit, energy unit K times displacement unit squared. In those units H=1/2 sum_n[p_n²+(q_(n+1)-q_n)²]+alpha r_0³/3+beta r_0⁴/4, r_n=q_(n+1)-q_n, beta=alpha². A single nonlinear bond is at (0,1), all other bonds harmonic. V''=1+2alpha r+3alpha²r² >=2/3, so stable globally; H and total momentum conserved. No pump or damping after initialization. Material choice and packet preparation are illustrative, not inferred from arithmetic. Dispersion omega(k)=2|sin(k/2)|, physical cutoff 2 sqrt(K/m). Group speed is a sqrt(K/m) cos(k/2) for right-moving positive k.

Let q_free be solution with identical initial data but alpha=beta=0. d=q-q_free solves the linear chain with zero initial data and exact nonlinear dipole force F(t)[delta_(n0)-delta_(n1)], F=alpha r_0²+beta r_0³; F comes from full nonlinear solution, not prescribed. Reflection R:n->1-n commutes with harmonic operator and negates dipole. Uniqueness yields R d=-d and R d_dot=-d_dot identically, even at finite nonlinearity. Thus scattered-field energy is identical left and right for mirror-related apertures at all times, including band-resolved harmonic energies. This is not equality of total reflected/transmitted energy: transmitted incident field and scattered field have a cross term. A measurement of equal generated energies is not evidence for independent channel selection.

Finite N periodic ring, orthonormal spatial DFT, w_k=omega(k). Dipole transform D_k=(1-exp(-ik))/sqrt(N), |D_k|²=w_k²/N. Duhamel gives q_k^sc=D_k integral_0^t sin(w_k(t-u))/w_k F(u)du and p_k^sc=D_k integral cos(w_k(t-u)) F(u)du (zero mode not forced). Each complex Fourier component is D_k times a real scalar, so exact scattered harmonic energy E_sc(t)=1/(2N) sum_k w_k² |integral_0^t F(u) exp(i w_k u)du|². At fixed t with integrable F the infinite-chain Riemann limit is

    E_sc(t) = (1/(2 pi)) integral_0^2 [Omega²/sqrt(1-Omega²/4)] |Fhat_t(Omega)|² dOmega.

This is a positive radiative spectral measure from the independently generated lattice dispersion and signed force, not an inserted RH amplitude. The force Fourier transform is finite-time and nonlinear; the identity is not a claim that it is independent of geometry. For a prescribed force family F(t), the density grows like (2-Omega)^(-1/2) at the band edge if the force transform does not vanish there. No inference of a divergence of the conserved total energy: the singularity is integrable, and the actual force has reciprocal backreaction. The half exponent is an ordinary band-edge density of states combined with nonvanishing dipole factor; varying the stiffness or mass changes its frequency scale. A monopole would have a different low-frequency factor. No zeta zeros arise.

Two-tone small strain r_free(t) gives first-order force F_B=alpha r_free². For monochromatic phasors r_free=Re[R1 exp(-i w1 t)+R2 exp(-i w2 t)], the sum-frequency phasor of F_B is alpha R1 R2 (also difference alpha R2 conj(R1) for w2>w1); second harmonics alpha Rj²/2. This predicts sum/difference and harmonics, not logarithmic frequencies. At fixed finite t, smooth ODE dependence on initial amplitude A gives d=A² d2+O(A³), hence E_sc in a fixed spectral aperture scales as A^4 to leading order. Exact reflection holds without weak-coupling approximation. For frequency Omega>2 there is no traveling harmonic mode; monochromatic response is evanescent. Finite packets have spectral tails, so absence of a band outside the lattice spectrum is kinematic, not a measured zero of all radiation.

Physical discriminator: two independently prepared finite right-moving wave packets incident on a single nonlinear spring of a uniform elastic chain, measure outgoing left/right generated energy at sum frequency using matched spectral apertures. Independently calibrate linear dispersion and spring nonlinearity. Halve both displacements: generated sum energy should fall by about 16, both sides equal after baseline subtraction. Move sum above the calibrated band edge: no on-shell sum line, but difference/other scattering may remain. Change incidence frequency ratios without retuning spring. This distinguishes geometric density of states and ordinary phase mixing from an intrinsic arithmetic hierarchy. A next distinct test should use two separated nonlinear bonds with both self-consistent signed sources: their radiative cross terms can suppress one direction while enhancing the other, and genuinely measure joint directional conversion beyond the exact one-bond symmetry.

## Executed local certificate

NumPy velocity Verlet, N=2048 periodic sites, no boundary-return assertion beyond finite model (incident packets initially centered about -250 vg, final t=600, sound speed 1, boundary about 1024). Three rows advanced with identical integrator: full nonlinear, free baseline, Born correction driven only by free strain. Gaussian displacement width 55, initial right-moving velocity by Fourier multiplier -i sign(k) omega(k). No arithmetic in dynamics. Ratios phi, generic 2^.8, seeded uniform random in [1.45,1.95], and 2.3 above band. Two amplitudes .02 and .01 each; two dt=.03 refinements from .06; one phase change 1.3. Eleven runs, each integrating three fields. Symmetric smooth spatial aperture excludes near bond and boundary; frequency window +/- .085 around sum, FFT harmonic energy of scattered field after free subtraction. This is an aperture observable, not total outgoing flux integrated to infinite time. No lab, CI or independent audit.

All programmed assertions passed. Max relative H drift 1.60668657e-6, max momentum residual 2.96321369e-15, max relative odd-parity norm residual 7.79125850e-11. Maximum relative discrepancy from Born sum-band energy among nonempty bands <.00250. The below-band per-side sum energies (A=.02, A=.01):
- phi: 3.95030845538e-6, 2.47260934266e-7
- power: 5.88168533847e-6, 3.68254279327e-7
- random ratio 1.7791862932667142: 6.71626022602e-6, 4.20552919614e-7.
Ratios of these energies approximately 15.98,15.97,15.97. Above band sum 2.145; +/- .085 window is empty, while actual total per-side aperture scattered energy at A=.02 is 1.40014686e-6 and A=.01 is 8.76190905e-8. Do not interpret empty-window value as independent evidence of suppression. Refined phi at A=.01: 2.47459584853e-7 vs 2.47260934266e-7; refined above-band total 8.75204676496e-8. Phase-shift phi at A=.01: 2.47260935387e-7. Baseline sum-band leakage below band at most 3.51e-17. The largest raw sum energy belongs to random control here, but differing incoming energy, group velocity and input strain mean this is NOT a matched-energy golden ranking. The Born prediction explains each measured sum energy individually. The broad packets and fixed window may admit spectral overlaps in a different parameter sweep. Model has one local defect and a single acoustic branch; no universal or arithmetic conclusion from finite numerics.

Reproduction (executed final script):
~~~python
import numpy as np
N=2048; x=np.arange(N)-N//2; j=N//2; k=2*np.pi*np.fft.fftfreq(N); w=2*abs(np.sin(k/2))
def run(w1,w2,A,dt=.06,T=600,alpha=1.,phase=0.):
    q0=np.zeros(N);p0=q0.copy()
    for z,ph in [(w1,0),(w2,phase)]:
        kk=2*np.arcsin(z/2);vg=np.cos(kk/2);xc=-250*vg+.5
        q=A*np.exp(-((x-xc)/55)**2/2)*np.cos(kk*(x-xc)+ph)
        q0+=q;p0+=np.fft.ifft(-1j*np.sign(k)*w*np.fft.fft(q)).real
    q=np.stack([q0,q0,np.zeros(N)]);p=np.stack([p0,p0,np.zeros(N)])
    beta=alpha**2
    def acc(q):
        r=np.roll(q,-1,axis=1)-q;f=np.roll(q,1,axis=1)+np.roll(q,-1,axis=1)-2*q
        F=alpha*r[0,j]**2+beta*r[0,j]**3; B=alpha*r[1,j]**2
        f[0,j]+=F;f[0,j+1]-=F;f[2,j]+=B;f[2,j+1]-=B
        return f
    def energy(q,p):
        r=np.roll(q[0],-1)-q[0];return (p[0]@p[0]+r@r)/2+alpha*r[j]**3/3+beta*r[j]**4/4
    E=energy(q,p);P=p[0].sum();err=0;perr=0;n=round(T/dt);dt=T/n;f=acc(q)
    for i in range(n):
        p+=dt/2*f;q+=dt*p;f=acc(q);p+=dt/2*f
        if i%100==0 or i==n-1:
            err=max(err,abs(energy(q,p)/E-1));perr=max(perr,abs(p[0].sum()-P))
    d=q[0]-q[1];v=p[0]-p[1];mirror=(2*j+1-np.arange(N))%N
    parity=max(np.linalg.norm(d+d[mirror])/max(np.linalg.norm(d),1e-30),np.linalg.norm(v+v[mirror])/max(np.linalg.norm(v),1e-30))
    ap=np.clip((abs(x-.5)-25)/35,0,1);ap=ap**2*(3-2*ap);ap*=np.clip((1000-abs(x-.5))/100,0,1)
    def spec(d,v,side):
        mask=ap*((x<.5) if side==-1 else (x>.5));return (abs(np.fft.fft(v*mask))**2+w*w*abs(np.fft.fft(d*mask))**2)/(2*N)
    W=w1+w2;win=abs(w-W)<.085
    def bands(d,v):return np.array([spec(d,v,side)[win].sum() for side in [-1,1]])
    S=bands(d,v);B=bands(q[2],p[2]);base=bands(q[1],p[1]);total=np.array([spec(d,v,s).sum() for s in [-1,1]])
    assert err<.004 and perr<1e-9 and parity<1e-7
    assert abs(S[0]-S[1])<1e-8*max(S.sum(),1e-20)+1e-22
    return dict(pair=(w1,w2),A=A,dt=dt,alpha=alpha,phase=phase,E=E,err=err,perr=perr,parity=parity,S=S.tolist(),B=B.tolist(),base=base.tolist(),total=total.tolist(),ratio=S.sum()/B.sum() if B.sum()>0 else None)
if __name__=='__main__':
    phi=(1+np.sqrt(5))/2;rng=np.random.default_rng(621204);ratios=[phi,2**.8,rng.uniform(1.45,1.95),2.3];rows=[]
    for r in ratios:
        for A in [.02,.01]:
            z=run(.65,.65*r,A);rows.append(z);print(z,flush=True)
    for r in [phi,2.3]:
        z=run(.65,.65*r,.01,dt=.03);rows.append(z);print('refine',z,flush=True)
    z=run(.65,.65*phi,.01,phase=1.3);rows.append(z);print('phase',z,flush=True)
    for z in rows:
        if sum(z['B'])>1e-13:assert abs(z['ratio']-1)<.12
    print('ratios',ratios,'runs',len(rows),'max',max(z['err'] for z in rows),max(z['perr'] for z in rows),max(z['parity'] for z in rows))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact single-bond identities and finite numerical certificate. P1/G1 OPEN. No independently generated prime spectrum or RH-specific law; no decisive falsification of the general physical hypothesis. No notification. Manager handoff: distinguish actual generated directional energy from incident/scattered cross term; band-edge half power arises generically from dispersion, not arithmetic. RESUME HERE: two self-consistent spatially separated nonlinear dipole sources, with directed spectral cross terms and matched input energy; independently measure left/right output rather than only total conversion. Preserve prior evidence.
