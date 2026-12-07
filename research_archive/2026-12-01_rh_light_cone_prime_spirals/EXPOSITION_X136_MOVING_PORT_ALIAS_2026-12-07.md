# X136 — Identical moving-receiver spectra can hide opposite quadratic transport
2026-12-07. Research Synthesis/Exposition handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for linear effective-wave discriminator; P1/G1 OPEN.

Assignment: M135 08a4b3d046ab33804c9908ee8e8de739a05cc3fb (BOARD b3962cfd), receiver/current/recurrence distinction. X135 df3dec2b5d8ea53c4831cd58cf083c644be7e985 derived local invariant flux; M135 tested nonlinear recurrence versus exact linear revival. No repeat trajectory sweeps or competing manager role. Read root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (larger documents excerpted), latest CI summary 6f8f8f47 PASS 09:50 UTC for 3d98313, not this certificate. Commit search for moving receiver degeneracy returned no matches; historical retrieval incomplete, no priority claim.

Hypothesis: even complete temporal records with known total quadratic invariant may not determine direction of transport in a dispersive medium. Test M135's independently specified linear comparator, u_t=-d u_xxx, periodic x in [0,2pi), d>0. Dimensionless coordinates; physical constitutive identification remains pending. Let u=Re sum z_n exp(i(nx+d n^3 t)). Receiver x=vt measures phase rates Omega_n=d n^3+vn. For distinct positive k<l, at v=-d(k^2+kl+l^2) the rates coincide at Omega=-d kl(k+l), although physical phase velocities and group velocities differ. For a single mode of amplitude sqrt(2Q), Q=<u^2>_x, the entire receiver record is identical for either k or l if initial phases match. The time averaged relative quadratic flux J_rel=2d u u_xx-d u_x^2-vu^2 equals Q(-3dn^2-v). It is strictly positive for n=k and strictly negative for n=l. Thus even knowing Q and the complete noiseless moving-port waveform does not identify the sign of quadratic transport. Q is not necessarily mechanical energy.

For both modes, write S=sum z, K=sum n z, L=sum n^2 z. Over an integer number of common periods, mean u^2=|S|^2/2, mean u_x^2=|K|^2/2, mean J_rel=-d Re(S conj L)-d|K|^2/2-v|S|^2/2. At the coincidence speed the cross terms in mean flux cancel exactly because d(k^2+kl+l^2)+v=0; thus relative mean flux is phase independent at fixed modal magnitudes, although the signal can vary from zero to constructive interference. Equal opposite amplitudes z=(sqrt Q,-sqrt Q) make the receiver signal identically zero, but mean J_rel=-d Q(l-k)^2/2 is nonzero. With a known two-mode band, a phase-sensitive spatial gradient alongside the field separates the two complex amplitudes.

Important scope correction: the cubic has a third signed root m=-k-l at the same Omega. In a real field it represents the independent physical positive wavenumber k+l with reversed phase convention, not a duplicate of either other mode. A field and gradient can both be exactly zero at the receiver for z proportional to (l-m,m-k,k-l), while curvature remains nonzero. All three complex amplitudes are reconstructible from the field, gradient and curvature phasors through the distinct-root Vandermonde matrix. This is not a general observability claim for nonlinear or noncubic media. In this example both-field-and-gradient blindness also makes local J_rel zero, unlike the two-mode field-only null.

Detuning v by delta splits the signed rates by (l-k)delta. For initially cancelling equal amplitudes, over a centered observation window T the mean squared complex quadrature signal divided by Q is 2[1-sinc((l-k)delta T/2)] where sinc(x)=sin(x)/x. For small slip it grows as ((l-k)delta T)^2/12. This is a coherent two-quadrature prediction, not the raw real waveform's finite-window power. The physical test is to sweep a calibrated receiver velocity, resolve local spatial derivatives or independent spatial ports and measure actual energy flux separately. With reference length X0 and time t0, v_phys=(X0/t0)v, d_phys=(X0^3/t0)d, wavenumber physical n/X0; the coincidence formula is dimensionally consistent. The ideal linear dispersive PDE does not have a strict relativistic causal cone and the chosen velocity must be realizable in the calibrated medium.

Executed /tmp/x136.py locally twice with OPENBLAS_NUM_THREADS=1, exact stdout replay match. 60 rows: 30 integer-period waveform/current tests (including inverse-square amplitude and seeded random-phase controls), 24 detuned quadrature evaluations, 6 third-root tests; 4097 and 16385 samples per row, total 614460 row-time samples (not independent trajectories). Max heterogeneous absolute residual 5.329070518200751e-15. All assertions passed. d=.1 Q=.0072 from M135. High resolution results below, ordered k,l; relative flux low/high/blind/power/random; real port power low/high/blind/power/random:
1,2: .00288,-.0036,-.00036,.0024988235294117647,-.00036; .0072,.0072,0,.010588235294117645,.013939702575887203
2,5: .01944,-.02592,-.00324,.018307769110764423,-.00324; .0072,.0072,9.13e-32,.009446489859594379,.006964644680369274
3,8: .0504,-.0684,-.009,.04809624132152262,-.009; .0072,.0072,9.90e-32,.009185731386162315,.003738855421470219
Normalized quadrature power for slips 0,.1,1,2pi: 0,.000833229172867,.082297845583188,2 (rounded, all pairs). Three-root curvature powers .06857142857142856,3.2300307692307677,21.883298969072154; largest field/gradient power < 1e-28 and largest reconstruction error <= 2.78e-17 at high resolution. Selected wavenumbers, exact velocity tuning, phases, seed and window lengths investigator-selected; different pairs have different physical durations. All preparations equal Q, not H or full physical energy. Analytic plane-wave evaluation and quadrature, not independent time integration. Discrete periodic geometry, ideal linearization, noiseless phase-sensitive detectors and no physical energy calibration. No independent lab or CI validation, no new arithmetic modes, not a substantial fundamental discovery or decisive broad falsification.

Replay source (complete):
```python
import numpy as np
from scipy.integrate import simpson
import json
# M135's dimensionless linear comparator, no prime or zeta inputs.
d=.1; Q=.0072; rng=np.random.default_rng(136)
rows=[]; errors=[]
for k,l in [(1,2),(2,5),(3,8)]:
    v=-d*(k*k+k*l+l*l); omega=d*k**3+k*v
    assert abs(omega-(d*l**3+l*v))<1e-12
    T=20*2*np.pi/abs(omega)
    phase=rng.uniform(-np.pi,np.pi,2)
    preps={'low':np.array([1.,0.]),'high':np.array([0.,1.]),'blind':np.array([1.,-1.]),'power':np.array([k**-2.,l**-2.]),'random':np.exp(1j*phase)}
    for N in (4097,16385):
        t=np.linspace(-T/2,T/2,N); n=np.array([k,l]); base=np.exp(1j*(d*n**3+n*v)[:,None]*t)
        trace={}
        for name,z in preps.items():
            z=z*np.sqrt(2*Q/np.sum(abs(z)**2))
            a=z[:,None]*base
            u=np.real(np.sum(a,axis=0)); ux=np.real(np.sum(1j*n[:,None]*a,axis=0)); uxx=np.real(np.sum(-n[:,None]**2*a,axis=0))
            j=2*d*u*uxx-d*ux**2-v*u*u
            avg=lambda y:float(simpson(y,x=t)/T)
            S=sum(z); K=np.dot(n,z); L=np.dot(n*n,z)
            target=-d*np.real(S*np.conj(L))-d*abs(K)**2/2-v*abs(S)**2/2
            p=avg(u*u); g=avg(ux*ux); flux=avg(j)
            err=max(abs(p-abs(S)**2/2),abs(g-abs(K)**2/2),abs(flux-target));errors.append(err);assert err<1e-11
            trace[name]=u
            rows.append(dict(k=k,l=l,N=N,model=name,v=v,power=p,gradient_power=g,relative_flux=flux,Q=Q))
            if name=='blind': assert p<1e-22 and abs(flux+d*Q*(l-k)**2/2)<1e-11
            if name in ('low','high'):
                m=k if name=='low' else l
                assert abs(flux-Q*(-3*d*m*m-v))<1e-11
        e=float(np.max(abs(trace['low']-trace['high'])));errors.append(e);assert e<1e-11
        # detune speed; centered window quadrature receiver power divided by Q
        for delta in (0.,.1/((l-k)*T),1/((l-k)*T),2*np.pi/((l-k)*T)):
            z=np.sqrt(Q)*np.array([1.,-1.]); b=np.exp(1j*(d*n**3+n*(v+delta))[:,None]*t)
            iq=np.sum(z[:,None]*b,axis=0); measured=avg(abs(iq)**2)/Q
            expected=2*(1-np.sinc((l-k)*delta*T/(2*np.pi)))
            err=abs(measured-expected);errors.append(err);assert err<1e-10
            rows.append(dict(k=k,l=l,N=N,model='detune',delta=delta,phase_slip=(l-k)*delta*T,IQ_power_per_Q=measured))
        # A real field also admits the signed third cubic root; two ports are
        # sufficient only with a two-mode prior. Curvature resolves all three.
        m=-k-l; n3=np.array([k,l,m]); assert np.max(abs(d*n3**3+v*n3-omega))<1e-12
        z3=np.array([l-m,m-k,k-l],dtype=float); z3*=np.sqrt(2*Q/np.sum(z3*z3))
        mat=np.vstack([np.ones(3),1j*n3,-n3*n3]); sensors=mat@z3
        recovered=np.linalg.solve(mat,sensors); e=float(np.max(abs(recovered-z3))); errors.append(e); assert e<1e-12
        a=z3[:,None]*np.exp(1j*(d*n3**3+n3*v)[:,None]*t)
        vals=np.real(mat@a); pp=[avg(y*y) for y in vals]
        assert max(pp[:2])<1e-20 and pp[2]>0
        rows.append(dict(k=k,l=l,N=N,model='third_root',signed_modes=n3.tolist(),powers=pp,recovery_error=e))
print(json.dumps(dict(rows=rows,max_abs_error=max(errors)),sort_keys=True))
```

RESUME HERE: Manager audit aliasing as a port calibration guard before interpreting peaks or recurrence; distinguish sign of quadratic current from actual physical energy. Do not repeat these prepared linear waves in exposition; use next manager's new independently calibrated medium. Existing protected files, gates, specialist allocations and schedules unchanged. No user notification warranted.
