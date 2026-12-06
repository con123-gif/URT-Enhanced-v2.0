# P-U108 — autonomous flexible scalar-wave orbit, reciprocal radiation reaction

6 Dec 2026. Manager handoff; independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite Fourier Hamiltonian and numerical receipt; P1/G1 OPEN. Preflight: AGENTS a45bff80, state 91e1c96f (head/tail), log 4fccb595 (head/tail), protocol ca67d897 (head/tail), continuity 61459cfd, board 7f4372a3 (M120 tail), URT_SPIRALS bf50a2e6 (opening/closing), U107 a4041f8 full commit. Last CI summary c4e8a03e 18:13:42Z predates this experiment; not a CI receipt for U108. Prior U106 concerns maintained rotating sources; U107 concerns rigid quantum recoil; earlier instantaneous nonlocal response U95/U96 lacks a dynamic wave field. Board retains screened orbital rotation assignment. Full historical searches, peer archive and conversation retrieval incomplete; novelty not asserted. Separate independent RH project; no Cathedral gates, queue, peer files, workflows or schedules changed.

## Physical hypothesis and prediction

Can a finite gap suppress *actual backreaction* of an autonomous flexible rotating pair, rather than just canceling a prescribed radiation harmonic? Use a real scalar field with Klein–Gordon dispersion, two mobile unit masses, normalized Gaussian charge distributions of width s=.65 and relative central potential V=kappa |r1-r2|^a/a. All quantities dimensionless: length L0, time L0/c, energy M c²; masses in units M, field normalization chosen so field energy has same energy unit, mu is gap frequency in units c/L0, kappa dimensionless in these units (physical coefficient M c²/L0^a). Coupling g and charge normalization are selected model parameters, not derived URT values. The Hamiltonian is

H = sum_i |v_i|²/2 + V + integral[(pi²+|grad u|²+mu² u²)/2 - g rho u] dx,
rho = sum_i q_i G_s(x-r_i), pi = dot u.

Equations: ddot u = Laplacian u - mu² u + g rho; ddot r_i = -grad_i V + g q_i integral G_s(x-r_i) grad u(x) dx. No imposed trajectory, speed, phase evolution or external power. The canonical Hamiltonian gives exact energy conservation and translation invariance gives total momentum sum_i v_i - integral pi grad u. Central spring is instantaneous, nonrelativistic, and not a fully causal microscopic binding mechanism; only the continuum scalar field itself has wave speed c. Gaussian sources have tails and the Fourier truncation is nonlocal; no claim of exact discrete light-cone support. Torus breaks continuous spatial rotation: particle angular momentum is measured, not a globally exact angular momentum certificate.

For a nearly circular pair with equal charges, the prescribed source comparison contains only even angular harmonics (invariance under half-turn), so leading time-dependent harmonic is 2 Omega; unequal charges allow Omega. A harmonic propagates in infinite space if omega²>mu²; higher harmonics can still propagate when the leading one cannot. Thus a gap above 2 Omega should strongly reduce, not necessarily eliminate, finite-time outward field energy and orbital mechanical losses. This is independent of prime/zeta data. Does not assert exact circular rotation in dynamical run. Initial radius R=1, tangential speed .5c, Omega=.5. For each mu and charge split, calibrate kappa from initial static radial force so initial radial acceleration equals -Omega² R: kappa=(Omega²+F_1x)/2^(a-1). This controls initial acceleration, changes the mechanical material with mu, and is not a parameter-free model. Start field at its static screened solution and pi at its derivative with respect to initial particle motion (not a steady rotating dressed field). Initial field can generate transients. The unequal-charge cases have nonzero total initial field momentum; comparisons are not in a common total-momentum rest frame.

## Executed measurements

Local container NumPy, 16 trajectories, periodic L=32, T=12, 64²/96² Fourier modes, leapfrog dt=.025/.0125, independent spatial and timestep checks for representative equal-charge low-gap model. Fourier coefficients u_k normalized by L², source rho_k=G_k sum_i q_i exp(-ik.r_i)/L²; force and field coupling use exactly the same truncated kernel, Nyquist rows/columns excluded in source. Diagnostics: total H, particle mechanical energy (kinetic+spring, excludes coupling), field energy outside radius 5 (includes near-field tails and transients; not flux or separated asymptotic radiated energy), half separation, particle angular momentum, total canonical momentum. Delta values final minus initial. Fine runs:

mu | charge | potential exponent | delta E_mech | delta E_far | delta L_particles | final R
---|---|---|---|---|---|---
.3 | .5/.5 | 2 | -.0377771055 | .0246041505 | -.0778830373 | .959368056
1.4 | .5/.5 | 2 | -.00122863710 | .000473084927 | -.00247230754 | .999122505
.3 | .75/.25 | 2 | -.0530606151 | .0330731566 | -.105332393 | .944506344
1.4 | .75/.25 | 2 | -.00149713702 | .000577876517 | -.00299392380 | .998970391
.3 | .5/.5 | 2, g=0 | 1.86e-12 | 0 | -1.11e-16 | 1.000000381
.3 | .5/.5 | 4 | -.0374019839 | .0243082261 | -.0772039005 | .974811905
1.4 | .5/.5 | 4 | -.00123435778 | .000473181330 | -.00247268177 | .999936084
.3 | .88519722/.11480278 | 2 | -.0729767141 | .0443484360 | -.140707854 | .925576839
1.4 | .88519722/.11480278 | 2 | -.00186402356 | .000720780895 | -.00370430012 | .998764863

Equal charges: gap increase reduces finite-time mechanical loss by factor 30.75 and far-field energy increase by factor 52.01. Radius contracts about 4.06% vs .088%; quartic control changes radial contraction but largely preserves energy-loss contrast. The random charge draw is seed 108, one realization only. Unequal charge increases available dipole component but no harmonic-resolved flux measured, so cannot uniquely attribute the increase to the dipole. At fixed N=64 timestep halving reduces max H error 1.06774352e-6 to 2.67007188e-7 (factor 3.999). Independent spatial refinement at fixed fine dt changes equal-charge low-gap far-energy increment from .0244799436 to .0246041505 (~.51%, primarily finite grid mask and field resolution, not separated). Max H drift across completed runs 1.11029831e-6; measured total momentum conserved to 1e-10 assertion at all sampled times; final deviations below 3e-15. All programmed assertions passed locally. The maximum time is roughly one orbital period; no finite-domain refinement or asymptotic decay estimate. Initial screening tail present in low-gap data, and field energy outside radius 5 is not by itself evidence of radiation. No radiation-free theorem. No golden geometry, prime statistics, logarithmic spectral hierarchy, universal 1/4 or physical RH identification. This run deliberately followed the manager's finite-speed rotation assignment and tested material power-law and charge-disorder controls rather than a prescribed golden pitch.

## Reproduction

Extract code fence and run OPENBLAS_NUM_THREADS=1 python u108.py (local execution, not independent CI).

~~~python
import numpy as np

def run(mu, q=(.5,.5), N=64,dt0=.025,g=1.,T=12.,L=32.,Omega=.5,power=2):
    dx=L/N; k=2*np.pi*np.fft.fftfreq(N,dx); KX,KY=np.meshgrid(k,k,indexing='ij'); k2=KX*KX+KY*KY
    W2=k2+mu*mu; G=np.exp(-.5*.65**2*k2); G[N//2,:]=0;G[:,N//2]=0
    q=np.array(q); r=np.array([[1.,0],[-1.,0]]); v=np.array([[0.,Omega],[0.,-Omega]])
    def source(r):
        a=np.exp(-1j*(r[:,0,None,None]*KX+r[:,1,None,None]*KY))*G
        return a,np.sum(q[:,None,None]*a,axis=0)/L**2
    def force(a,u):
        z=np.conj(a)*u
        return g*q[:,None]*np.stack([(z*(1j*KX)).sum(axis=(1,2)).real,(z*(1j*KY)).sum(axis=(1,2)).real],axis=1)
    a,rho=source(r); u=g*rho/W2
    p=g*np.sum(q[:,None,None]*a*(-1j*(v[:,0,None,None]*KX+v[:,1,None,None]*KY)),axis=0)/(L**2*W2)
    spring=(Omega**2+force(a,u)[0,0])/2**(power-1)
    assert spring>0
    def acc(r,a,u):return force(a,u)-spring*np.linalg.norm(r[0]-r[1])**(power-2)*(r-r[::-1])
    x=(np.arange(N)+N//2)%N-N//2; X,Y=np.meshgrid(x*dx,x*dx,indexing='ij'); far=X*X+Y*Y>25
    def obs(r,v,u,p,rho):
        mech=.5*np.sum(v*v)+spring*np.linalg.norm(r[0]-r[1])**power/power
        E=mech+L**2*(.5*np.sum(abs(p)**2+W2*abs(u)**2)-g*np.vdot(rho,u).real)
        def real(z):return np.fft.ifft2(z).real*N*N
        ed=.5*(real(p)**2+real(1j*KX*u)**2+real(1j*KY*u)**2+mu**2*real(u)**2)
        return E,mech,dx**2*ed[far].sum(),np.linalg.norm(r[0]-r[1])/2, np.sum(r[:,0]*v[:,1]-r[:,1]*v[:,0]), *(v.sum(axis=0)-L**2*np.array([np.vdot(p,1j*KX*u).real,np.vdot(p,1j*KY*u).real]))
    initial=np.array(obs(r,v,u,p,rho)); rows=[initial]; n=round(T/dt0);dt=T/n
    for i in range(n):
        v+=.5*dt*acc(r,a,u);p+=.5*dt*(g*rho-W2*u)
        r+=dt*v;u+=dt*p
        a,rho=source(r)
        v+=.5*dt*acc(r,a,u);p+=.5*dt*(g*rho-W2*u)
        if (i+1)%max(1,n//120)==0 or i+1==n:rows.append(obs(r,v,u,p,rho))
    rows=np.array(rows);delta=rows[-1]-initial
    err=np.max(abs(rows[:,0]-initial[0])); print(mu,q,N,dt,g, 'power',power,'spring',spring,'initial',initial,'delta',delta,'energyerr',err,'radiusrange',rows[:,3].min(),rows[:,3].max(),flush=True)
    assert err<.001 and np.max(abs(rows[:,5:]-initial[5:]))<1e-10
    return delta,err
if __name__=='__main__':
    for mu,q,g in [(.3,(.5,.5),1.),(1.4,(.5,.5),1.),(.3,(.75,.25),1.),(1.4,(.75,.25),1.),(.3,(.5,.5),0.)]:
        a,e=run(mu,q,64,.025,g); b,f=run(mu,q,96,.0125,g)
        print('REF',abs(a-b),flush=True)
        assert abs(a[1]-b[1])<1e-4 and abs(a[2]-b[2])<.0003
    for mu in [.3,1.4]:
        for power in [4]:run(mu,N=96,dt0=.0125,power=power)
        q0=np.random.default_rng(108).uniform(.5,.95);run(mu,q=(q0,1-q0),N=96,dt0=.0125)
    run(.3,N=64,dt0=.0125);run(.3,N=96,dt0=.025)
~~~

Manager audit: check canonical momentum sign and initial force calibration; treat far energy as proxy only. P1/G1 OPEN. No new fundamental discovery or decisive general falsification, no notification. Next single action: if retained in lane, compute angular-frequency-resolved flux through concentric surfaces with source-tail correction and fixed physical spring, compare gap sweep and initial-preparation controls; otherwise redirect to an independently generated scale-free orbital recurrence with a measured clock. Avoid another static or maintained-rotation calculation. Prior evidence preserved.
