# PSI63 — 2026-12-04 — autonomous two-source directional frequency conversion

Preflight: root AGENTS, RESEARCH_STATE (91e1c96f), research log (4fccb595), protocol (ca67d897), continuity (61459cfd), owned SPIRAL_INTERACTIONS tail (63cdcb79), BOARD M72 (ad7652bf), and prior PSI62 exact commit fd6c3f9a8de498f47ea377107027eb890410158c fetched. Dedicated AGENTS absent. Previous PSI62 established single dipole reflection symmetry, not two-source directionality. Full historic transcripts not independently recovered. No old project gates, queues, workflows, registry, or schedules edited. Background: conventional sum-frequency generation and phase matching, e.g. https://pmc.ncbi.nlm.nih.gov/articles/PMC6982692/ ; no literature-novelty claim.

## Exact derivation
Same dimensionless elastic chain as PSI62, with two local nonlinear bonds at j and j+d. Units: mass m, spring K, length unit chosen independently, time sqrt(m/K). H=sum(p²+r²)/2+sum_l(alpha_l r_l³/3+alpha_l² r_l⁴/4). r_l=q_(l+1)-q_l. All local potentials strictly convex, since V''=1+2 alpha r+3 alpha²r²>=2/3. Total H and total momentum conserved. No drive after preparation. Both sources F_l=alpha_l r_l²+alpha_l² r_l³ evolve with the full reciprocal solution. Free baseline shares initial data; difference field has zero initial data and force sum of signed dipoles.

Orthonormal spatial DFT: D_l(k)=exp(-ik l)(1-exp(-ik))/sqrt(N); omega=2|sin(k/2)|. Exact outgoing positive-frequency component z_k=p_sc,k-i omega q_sc,k satisfies z_dot=-i omega z+sum D_l F_l. Thus z_k=e^(-i omega t) sum_l D_l integral_0^t exp(i omega u) F_l(u)du. Define directional spectral energy E_R/L=sum_{k positive/negative}|z_k|²/2, excluding k=0 and Nyquist (irrelevant to selected band). Summing both signs recovers harmonic scattered energy because q,p are real and cross terms cancel. On each sign the exact interference term is Re[D_1 I_1 conj(D_2 I_2)], in addition to the two individual half squared magnitudes. Directional difference therefore survives even though each dipole alone radiates equally to both signs. This is scattered energy, not total energy transfer; baseline cross terms at incident frequencies remain essential. Finite-time spectral direction is not identical to far-field flux through a finite aperture.

For monochromatic right-going incident phasors at w1,w2, first Born sum-frequency sources have F_2/F_1=(alpha_2/alpha_1) exp(i (k1+k2)d). With k3=2 asin((w1+w2)/2) when w1+w2<2, directional factors relative to one source are |1+(alpha_2/alpha_1)exp(i(Ksum +/- k3)d)|², plus for left, minus for right. If both amplitudes are equal, interference can extinguish one direction when the relevant phase is an odd multiple of pi while the other is not. For finite packets this is only a narrowband prediction; measured source spectra give exact finite-window prediction. Reversing incidence in the identical-bond mirror-symmetric geometry exchanges directions exactly even at finite amplitude (reflection reverses strain; to preserve cubic bond potential use signed reflection q_n -> -q_(2j+d+1-n), p similarly; it then preserves strains). With plain reflection used in the experiment the reversal equality is only approximate at leading Born order; see extra caveat below.

For velocity Verlet, define theta=2 asin(dt omega/2), wbar=omega sqrt(1-(dt omega/2)^2), wtilde=theta/dt. Its homogeneous update rotates p-i wbar q by exp(-i theta). The forcing kicks add (dt/2) sum D_l [exp(-i theta)F_l(n)+F_l(n+1)]. Iteration proves exact discrete analogue with trapezoidal sum at wtilde. We compare this exact identity directly against the independently propagated q,p, not an assumed incident force; use the modified directional quadratic energy in certificate. Physical H drift separately measured. No claim that modified energy is exactly physical energy at finite dt.

## Executed experiment
Local NumPy, OPENBLAS_NUM_THREADS=1. 21 runs, each with autonomous full dynamics, free field and independent Born field. N=2048, T=640, dt=.08 except one .04, input energy normalized to A², ratios phi, 2^.8, seeded random 1.6918658148802133, d=1,2,3,7,11. Controls: sign reversal of one bond, single bond, reversed incidence, half amplitude, refinement, phase shift. Sum band width +/- .055, excludes zero/Nyquist. Source Fourier projection based on numerical dispersion. Actual end forces small (<5.12e-11 in chosen units), but finite ring and finite time limit interpretation. No inserted prime frequencies or zeta amplitudes. No exact thermodynamic extrapolation.

All scripted assertions passed: max relative physical H drift 1.5060391431731546e-6; total momentum residual 5.183062366884844e-16; exact discrete complex-amplitude ledger residual 1.899223964704845e-12; max free sum-band energy 4.779515876586289e-33. Full-versus-Born relative two-direction energy difference <=2.84e-5. The normalized asymmetry (R-L)/(R+L) for d=1,2,3,7,11:
- phi: +.80503769,+.20013727,+.09543581,-.19306926,-.88471476.
- generic: +.66187584,+.41918878,-.11011455,+.77823152,-.85535082.
- random: +.72284489,+.31891621,-.04378790,+.44921739,-.97604304.
The random control at d=11 gave left 1.77125567e-9, right 2.14741755e-11, about 82.5:1, stronger directionality than golden in this sweep. Not an optimized comparison or universal bound. At golden d=3 left/right 1.21742318e-9 / 1.47431101e-9; negative second coupling -.33146764 asymmetry, single bond 3.2e-13, reversed preparation -.09543581, half amplitude +.09543581 and about 16-fold lower energies, dt=.04 +.09332332, phase shift +.09543581. The reverse preparation in code uses plain reflection, not signed reflection: near-exact energy swap observed numerically in this weak regime, but exact nonlinear symmetry requires signed reflection (no exact identity claimed for the actual control). Refinement changes small asymmetry by .00211 absolute, so do not claim high-precision continuum directionality. Matched input energy is not matched strain spectrum; Born predicts each independently. The sample is weak amplitude, not a demonstration of strong nonlinear frequency locking.

Physical discriminator: calibrate uniform lattice dispersion and two identical nonlinear springs; inject matched-energy dual tones; vary integer spacing, measure generated left/right sum-band energy, reverse incidence with correct displacement sign, and compare the independently measured local force spectra to the exact cross term. A continuously movable interference notch, with nongolden controls reproducing it, is evidence for ordinary phase matching rather than arithmetic selection. No decisive general falsification of RH-as-physics, no prime spectrum and no notification.

## Executed reproduction
~~~python
import numpy as np
N=2048; x=np.arange(N)-N//2; j=N//2; k=2*np.pi*np.fft.fftfreq(N); w=2*abs(np.sin(k/2))
def run(r,d,A=.02,dt=.08,sign=1,reverse=False,one=False,phase=0):
    w1=.65; w2=w1*r; W=w1+w2; T=640; n=round(T/dt);dt=T/n
    sites=np.array([j,j+d]); mirror=2*j+d+1
    q0=np.zeros(N);p0=q0.copy()
    for z,ph in [(w1,0),(w2,phase)]:
        kk=2*np.arcsin(z/2); vg=np.cos(kk/2); xc=-270*vg+.5+d/2
        q=np.exp(-((x-xc)/90)**2/2)*np.cos(kk*(x-xc)+ph)
        q0+=q;p0+=np.fft.ifft(-1j*np.sign(k)*w*np.fft.fft(q)).real
    if reverse: q0=q0[(mirror-np.arange(N))%N];p0=p0[(mirror-np.arange(N))%N]
    E0=(p0@p0+np.sum((np.roll(q0,-1)-q0)**2))/2
    q0*=A/np.sqrt(E0);p0*=A/np.sqrt(E0)
    q=np.stack([q0,q0,np.zeros(N)]);p=np.stack([p0,p0,np.zeros(N)])
    a=np.array([1.,0 if one else sign]); b=a*a
    def acc(q):
        rr=np.roll(q,-1,axis=1)-q; f=rr-np.roll(rr,1,axis=1)
        r=rr[0,sites]; F=a*r*r+b*r**3;B=a*rr[1,sites]**2
        f[0,sites]+=F;f[0,sites+1]-=F;f[2,sites]+=B;f[2,sites+1]-=B
        # sites and sites+1 may overlap, separate additions are correct
        return f,np.stack([F,B])
    def energy():
        rr=np.roll(q[0],-1)-q[0];r=rr[sites];return (p[0]@p[0]+rr@rr)/2+np.sum(a*r**3/3+b*r**4/4)
    E=energy();P=p[0].sum();err=0.;perr=0.;f,F=acc(q); history=np.empty((n+1,2,2));history[0]=F
    for i in range(n):
        p+=dt/2*f;q+=dt*p;f,F=acc(q);p+=dt/2*f;history[i+1]=F
        if i%100==0 or i==n-1:err=max(err,abs(energy()/E-1));perr=max(perr,abs(p[0].sum()-P))
    ob=w*np.sqrt(1-(dt*w/2)**2); wt=2*np.arcsin(dt*w/2)/dt
    win=(abs(w-W)<.055)&(abs(k)>0);ix=np.where(win)[0];kk=k[ix];oo=ob[ix];ww=wt[ix]
    D=np.exp(-1j*kk[:,None]*sites)*(1-np.exp(-1j*kk[:,None]))/np.sqrt(N)
    h=history.copy();h[[0,-1]]*=.5
    integ=dt*np.einsum('ti,tba->iba',np.exp(1j*np.arange(n+1)[:,None]*dt*ww),h,optimize=True)
    terms=D[:,None,:]*integ; pred=np.sum(terms,axis=2)*np.exp(-1j*T*ww[:,None]);
    dq=np.stack([q[0]-q[1],q[2]]);dp=np.stack([p[0]-p[1],p[2]])
    z=(np.fft.fft(dp,axis=1)[:,ix]-1j*oo*np.fft.fft(dq,axis=1)[:,ix]).T/np.sqrt(N)
    residual=np.linalg.norm(z-pred)/np.linalg.norm(z)
    def dirs(v):return np.stack([v[kk<0].sum(axis=0),v[kk>0].sum(axis=0)])
    S=dirs(abs(z)**2/2); diag=dirs(np.sum(abs(terms)**2,axis=2)/2);cross=dirs(np.real(terms[:,:,0]*np.conj(terms[:,:,1])))
    base=(np.fft.fft(p[1])[ix]-1j*oo*np.fft.fft(q[1])[ix])/np.sqrt(N)
    kk0=2*np.arcsin(W/2);K=2*np.arcsin(w1/2)+2*np.arcsin(w2/2); factors=[abs(1+a[1]*np.exp(1j*(K+kk0)*d))**2,abs(1+a[1]*np.exp(1j*(K-kk0)*d))**2]
    assert err<.001 and perr<1e-9 and residual<1e-6
    assert np.max(abs(S-diag-cross))<1e-6*max(S.max(),1e-30)
    return dict(r=r,d=d,A=A,dt=dt,sign=sign,reverse=reverse,one=one,phase=phase,E=E,err=err,perr=perr,residual=residual,S=S.tolist(),diag=diag.tolist(),cross=cross.tolist(),factors=factors,base=float(np.sum(abs(base)**2)/2),endforce=float(np.max(abs(history[-1]))))
if __name__=='__main__':
    import json
    rng=np.random.default_rng(631204); ratios=[(1+np.sqrt(5))/2,2**.8,rng.uniform(1.45,1.95)];rows=[]
    for r in ratios:
        for d in [1,2,3,7,11]:rows.append(run(r,d))
    for kw in [dict(sign=-1),dict(one=True),dict(reverse=True),dict(A=.01),dict(dt=.04),dict(phase=1.3)]:rows.append(run(ratios[0],3,**kw))
    for z in rows:print(json.dumps(z))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact directional ledger and finite certificate. P1/G1 OPEN. Independent audit/lab/CI outstanding. Manager handoff: directional signed cancellation is real but ordinary dispersion predicts it without arithmetic; random frequency ratio even outperformed golden here, no claim of optimized ranking. RESUME HERE: move beyond engineered spacings to dynamically generated source positions (e.g. finite mobile defects or a reciprocal slow mechanical coordinate), independently measure their steady or transient separation and whether interference minima act as stable equilibria rather than imposed notches. Avoid assuming attraction from cancellation alone. Preserve previous evidence.
