# X135 — A stationary nonlinear wave can have nonzero canonical local invariant current
2026-12-07. Research Synthesis/Exposition, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped KdV balances. P1/G1 OPEN.

Assignment: M134 (20903e0626ec27d6684d8450bedb9f9c8fc0a5aa), frame-dependent temporal frequencies versus spatial harmonics and physical energy versus Q. No duplicate trajectory sweep. Prior X134 (57b94af33d42f96a38a3dc96ebaf62a88621d24d) distinguishes temporal cusp from spatial cusp. M134 already computed stationary cnoidal profile and global invariants, not the moving local current formulas below. Searches for KdV flux, Q flux and M135 commit messages did not retrieve a relevant prior result. This is not a complete historical search. Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read (excerpts for larger documents); board ec422494 and M134 appended text read; latest native CI summary fa618140 PASS c9e81e9 08:51 UTC unrelated to this certificate. Historical archives and complete peer notes not exhaustively retrieved. No claim of literature priority. No protected file, gate, schedule or other specialist assignment changed.

Hypothesis: stationary spatial structure or the absence of a receiver's temporal spectral lines implies absence of transport. Test the canonical local balance, not just global conserved norms, in the independently specified effective KdV model.

Use dimensionless KdV u_t=-6u u_x-d u_xxx, d>0, in M134's calibrated moving reference frame. The following are effective continuum densities, not unqualified mechanical energy and energy flux:
q=u^2, h=d u_x^2/2-u^3, g=-d u_xx-3u^2.
Since u_t=g_x, product differentiation gives
q_t+(Jq)_x=0, Jq=4u^3+2d u u_xx-d u_x^2;
h_t+(Jh)_x=0, Jh=-d u_x u_t-g^2/2.
The currents have the displayed local polynomial convention (zero on the zero field); local conservation alone fixes only their spatial derivative. In particular a nonzero constant canonical current on a periodic domain is not, without a physical constitutive identification, evidence of calorimetrically measurable energy transfer. The density h is not positive in general and neither h nor q is automatically the microscopic mechanical energy.

For endpoints a(t),b(t) moving at constant speed V, Reynolds/Leibniz transport yields
d/dt int_a^b rho dx = [J-V rho]_a - [J-V rho]_b
for either density. This is invariant to addition of a spatially constant current. Each J has units of its associated density times coordinate speed after restoring reference scales; V must be expressed in the same frame as J. In laboratory coordinates x_lab=x+c0 t (in consistent scaled units), J_lab=J+c0 rho, so the physical moving-window difference does not change when V_lab=V+c0. No relativistic transformation claimed.

For U(x-ct), set A=d U''-cU+3U^2 and B=d U'^2/2-cU^2/2+U^3-AU. Both constants by the traveling ODE and its first integral. Substitution into the currents gives
Jq-c U^2 = -2B,
Jh-c h = c B-A^2/2.
At M134's c=0 stationary nonconstant root, q and h have no temporal variation but the polynomial currents are generally nonzero constants. Equal currents on the two ends imply exactly zero accumulation, not zero canonical current. This supplies a counterexample to the inference of zero canonical invariant current from a constant receiver signal. Absolute physical transport remains unestablished.

A distinct linear null uses u_t=-d u_xxx and q alone, Jq_lin=2d u u_xx-d u_x^2. For one sinusoidal mode k, <Jq_lin>/<q>=-3d k^2=group velocity in the reference frame (dispersion omega=-d k^3, phase velocity=-d k^2). Thus measuring phase motion or the temporal spectrum is not the same as determining a packet's averaged quadratic-invariant transport. In nonlinear periodic states <Jq>=4<u^3>-3d<u_x^2>, by periodic integration by parts; this relation requires phase-sensitive cubic correlations and a derivative measurement, not merely modal intensities.

Falsifiable prediction: independently calibrate effective d, reference speed, and waveform. Reconstruct local fields and derivatives across moving observation windows, compare measured accumulation of q with differences of the two corrected currents, and compare with independent mechanical work/energy measurements before identifying q or h as physical energy. A narrowband linear packet should have averaged q transport consistent with the measured group velocity to leading narrowband order, rather than phase velocity. A stationary periodic preparation gives zero window accumulation at V=0 in this frame regardless of constant-current convention. This is not a claim of an attractor, a microscopic energy law or autonomous arithmetic mode generation.

Certificate: Python NumPy/SciPy local container /tmp/x135.py, two exact stdout-matching runs. 8 cnoidal profile evaluations at two resolutions, 18 instantaneous moving-window balances (two density balances each), and 8 single-mode linear controls. Generic power-law amplitude control and seeded phase-randomized controls at equal total quadratic invariant; flat random-phase amplitude control also included. Controls do not match nonlinear H. Max absolute discrepancy over heterogeneous programmed residuals 6.661126728327305e-14, not a common dimensionless relative error. 4096-point stationary row: m=.961149475381201, c=4.163336342344337e-17, Q=.0001481349683393652, mean Jq=-7.1737006361419e-6, mean Jh=-9.874785980207119e-8. Other cnoidal rows (m,c,Q,Jq,Jh):
.2,-.01990663199538036,6.228163615680482e-7,-3.7339877899144154e-8,-3.7369049707217016e-10
.8,-.015127740190051687,3.343929013480373e-5,-1.9210689224159116e-6,-2.017293683869167e-8
.99,.02050807026858749,.0003253828020225856,-1.123910504238632e-5,-2.970824997353016e-7
Linear flux/Q at k=1,2,5,8: -.06,-.24,-1.5,-3.84. Maximum 4096-grid moving-window q and h discrepancies respectively 2.598e-16 and 2.303e-16 (rounded upward). All programmed assertions passed. This tests instantaneous balances with analytic PDE derivatives, not a time-integrated trajectory or independent PDE solver, and the three V values share each underlying snapshot. Prepared profiles, d, amplitudes, observation endpoints, speeds, seed and tolerances investigator-selected. Two resolutions are numerical checks, not interval bounds; no independent CI or laboratory validation. No physical calorimetry and no unique microscopic flux identification. Do not promote conventional KdV identities as a fundamental discovery. Next manager may use moving-window current accounting in generic dispersive steepening experiment, independently of this prepared-wave calculation.

Replay (complete executed source, outputs all rows):
```python
import numpy as np
from scipy.special import ellipk, ellipe, ellipj
from scipy.optimize import brentq
from scipy.integrate import simpson
import json
D=.02
root=brentq(lambda m:2-m-3*ellipe(m)/ellipk(m),.9,.99)
rows=[]; errs=[]; rng=np.random.default_rng(135)
phases=rng.uniform(0,2*np.pi,8); n=np.arange(1,9)
for N in (1024,4096):
    x=np.linspace(0,2*np.pi,N,endpoint=False)
    for m in (.2,.8,root,.99):
        K=ellipk(m); k=K/np.pi; a=-2*D*k*k*(ellipe(m)/K+m-1); b=2*D*m*k*k; c=6*a+4*D*k*k*(2*m-1)
        sn,cn,dn,_=ellipj(k*x,m); f=cn**2; u=a+b*f; ux=-2*b*k*cn*sn*dn
        uxx=b*k*k*(2*(1-m)+4*(2*m-1)*f-6*m*f*f)
        A=D*uxx-c*u+3*u*u; B=D*ux*ux/2-c*u*u/2+u**3-A*u
        q=u*u; h=D*ux*ux/2-u**3
        jq=4*u**3+2*D*u*uxx-D*ux*ux; jh=c*D*ux*ux-(c*u+A)**2/2
        e=max(np.max(np.abs(A-A[0])),np.max(np.abs(B-B[0])),np.max(np.abs(jq-c*q+2*B[0])),np.max(np.abs(jh-c*h-c*B[0]+A[0]**2/2)))
        assert e<1e-12
        avgerr=abs(np.mean(jq)-(4*np.mean(u**3)-3*D*np.mean(ux*ux))); assert avgerr<1e-12
        errs.extend([e,avgerr]); rows.append(dict(N=N,model='cnoidal',m=m,c=c,Q=np.mean(q),JQ=np.mean(jq),JH=np.mean(jh),relative_Q_flux=np.mean(jq-c*q)))
        if m==root: assert abs(c)<1e-12 and abs(np.mean(jq))>1e-6
    # Smooth controls: instantaneous PDE derivative, not trajectories.
    # Same total quadratic invariant for both preparations; no prime input.
    for model,p in [('power',2.),('random_phase',2.),('random_phase_flat',0.)]:
        a=n.astype(float)**(-p); a*=np.sqrt(2e-4/np.sum(a*a)); phase=np.zeros(8) if model=='power' else phases
        def deriv(x,r): return np.sum(a[:,None]*n[:,None]**r*np.cos(n[:,None]*x+phase[:,None]+r*np.pi/2),axis=0)
        for V in (-.15,0.,.15):
            z=np.linspace(.37,2.11,N+1); u,ux,uxx,uxxx,uxxxx=[deriv(z,r) for r in range(5)]
            ut=-6*u*ux-D*uxxx; uxt=-6*(ux*ux+u*uxx)-D*uxxxx; g=-D*uxx-3*u*u
            q=u*u; h=D*ux*ux/2-u**3; jq=4*u**3+2*D*u*uxx-D*ux*ux; jh=-D*ux*ut-g*g/2
            # Leibniz: integral rho_t + V (rho_R-rho_L) = (j-V rho)_L-(j-V rho)_R
            eq=abs(simpson(2*u*ut,x=z)+V*(q[-1]-q[0])-(jq[0]-V*q[0]-jq[-1]+V*q[-1]))
            eh=abs(simpson(D*ux*uxt-3*u*u*ut,x=z)+V*(h[-1]-h[0])-(jh[0]-V*h[0]-jh[-1]+V*h[-1]))
            assert max(eq,eh)<1e-10; errs.extend([eq,eh]); rows.append(dict(N=N,model=model,V=V,Q_error=eq,H_error=eh))
    for k in (1,2,5,8):
        u=.01*np.cos(k*x); ux=-.01*k*np.sin(k*x); uxx=-k*k*u
        jq=2*D*u*uxx-D*ux*ux; ratio=np.mean(jq)/np.mean(u*u); e=abs(ratio+3*D*k*k)
        assert e<1e-12; errs.append(e); rows.append(dict(N=N,model='linear',k=k,flux_per_Q=ratio))
print(json.dumps(dict(max_error=max(errs),rows=rows),sort_keys=True))
```

RESUME HERE: X135 scoped local balances closed internally. Manager audit sign conventions and moving-window corrections; generic steepening experiment should measure q and h separately and calibrate physical energy independently. No further prepared-wave sweep in exposition. P1/G1 remain open; no user notification warranted.
