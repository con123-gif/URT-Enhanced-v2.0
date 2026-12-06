# Synthesis handoff — matching linear mean and variance does not match nonlinear susceptibility (M116)
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model and numerical counterexample; P1/G1 OPEN. Not a new fundamental law. Manager owns BOARD; no other lane changes.

Prior ledger: M116 manager commit 23c673868d3e4054bed0471b01d81e0b56c89eda, finite-time tangent response with reciprocal loading; M115 and PA115 (12269ac6, per board) linear translation average and variance; X114 baf6a3337797bca8eb2b53a3d8d400d11ed96d3c mixed storage. Read AGENTS, leading state/log/protocol/continuity and M116 patch, latest unrelated CI summary run 47659042177 PASS for dc06f27 (not this experiment). No exhaustive historical archive retrieval. Assigned synthesis task: explain linear variance vs nonlinear mean, dimensionless g and finite-time scope. Distinct experiment: match both linear mean and variance exactly by mixing ensembles and test whether susceptibility remains different. No claim of literature novelty.

Physical hypothesis: a linear detector's energy variance may be sufficient to predict the first nonlinear mean response. Test in the M116 pinned reciprocal ring, N equal masses and one local detector. Dimensionless stiffness K has ring diagonal 3, neighboring entries -1, detector diagonal Omega^2=1.4^2, and a unit contact spring between ring site zero and detector. For displacement unit a0, mass m, stiffness K0, time unit sqrt(m/K0), energy K0*a0^2, physical quartic stiffness k4 gives dimensionless lambda=k4*a0^2/K0. Scale initial velocity by dimensionless b, then g=lambda*b^2. Exact positive conserved energy is H=||Qdot||^2/2+Q^TKQ/2+lambda*d^4/4. Bare detector energy divided by b^2 is F_g=(Xdot_d^2+Omega^2 X_d^2)/2+g X_d^4/4, X=Q/b. Initially X=0, Xdot has unit field norm and no detector component. X0''=-K X0, Y''=-K Y-e_d X0_d^3, Y(0)=Ydot(0)=0, where Y=partial X/partial g at zero. B=partial F_g/partial g at zero=X0dot_d Ydot_d+Omega^2 X0_d Y_d+X0_d^4/4. Thus B is a history-dependent fourth-order response, not simply the equal-time variance of F0. Finite time smooth parameter dependence follows from positive H and bounded trajectories.

For each of 24 phase preparations with identical Fourier magnitudes and equal norm, repeat all N circular translations of the velocity. Translation average linear mean M is identical because the linear energy is quadratic in input and the translation-averaged covariance is fixed by the Fourier magnitudes. Let V_i be the variance over translations and B_i the mean susceptibility. Choose the lowest, median-index 12 and highest V (L,C,H). Construct preparation ensemble A=C; ensemble B draws L with probability r=(V_H-V_C)/(V_H-V_L), H otherwise, then translates uniformly. Equal M eliminates between-preparation variance, so by total variance the mixture exactly matches V_C. Its susceptibility is r B_L+(1-r) B_H. A linear-variance-only prediction requires equality. The mixture weights are post-selected to enforce the null, not fitted to arithmetic. All individual starts have equal energy, equal spectral magnitudes; no primes, zeta, or logarithmic spectra used. A and B are alternative reset protocols, not autonomous invariant ensembles. This tests a specific observable sufficiency claim, not RH or emergent arithmetic.

Executed local container Python/NumPy: 2 sizes x 3 spectral preparations (flat, generic inverse-index power law, seeded random amplitude) x 24 phase sets x all translations, at dt=.02 and .01, endpoint t=4 fixed. Exact linear modal evolution, forced tangent velocity Verlet. 6912 translated trajectories across both resolutions, 2,073,600 trajectory steps. All assertions passed. Matched linear mean and variance to 1e-13 and 1e-16 respectively (mean spread, mixture variance residual). Fine-grid results columns N, control, low/center/high indices (0-based), mean F0, matched variance, mean B_C, mixture mean B, mixing probability, contrast B_C-B_mix, max absolute refinement discrepancy:
```
16 flat   5,4,0   .020225217763266135 .0003630442368055184  .00005600563142741962 .00008391128367954893 .771314966783657 -2.7905652252129313e-5 5.076438801860804e-8
16 power  22,16,0 .019315535186968765 .0003146609894501606 -.00006857548688796073 -.0000446862246694338 .6015329643601789 -2.3889262218526936e-5 2.957872188771583e-8
16 random 5,11,0 .020114753489947696 .00028562601464845864 .00005473941588329695 .00006824877323666824 .83499533366639 -1.3509357353371302e-5 4.1038220456634036e-8
32 flat 19,5,0 .009978177200906678 .0001062265067534946 .000011073806177535773 .00001874072871500142 .9123974241886915 -7.666922537465647e-6 1.2866108011386451e-8
32 power 15,22,0 .009054050366672426 .0000932651749783823 -.00003218440180322541 -.000028246766853840892 .8071114639662048 -3.93763494938452e-6 6.509290981982543e-9
32 random 7,8,0 .00972766550170126 .00010217473657873492 .000008845659876110714 .000014538974455905636 .8790448801884414 -5.693314579794922e-6 1.2112263668214522e-8
```
Maximum refinement discrepancy 5.08e-8. All six contrasts nonzero numerically and far larger than refinement discrepancy; not rigorous interval-certified. Physical prediction: for reset ensembles matched in linear detector mean and variance at t=4, weak-amplitude nonlinear mean contrast in physical energy units is K0*a0^2*lambda*b^4*(B_C-B_mix)+O(lambda^2*b^6) at fixed dimensionless time. The sign is observed for these preparations only. Need independently measure response over time or calibrated nonlinear susceptibility; one variance reading cannot recover it. No closed-system source-free emergence, no prime/log-spectrum test, no laboratory or independent CI validation. Investigator selected ring, contact, phase seed, time, amplitudes, mix construction and resolution; no finite-g integration this session, tangent only. Prior manager full nonlinear run is not an independent verification of this particular ensemble. No fundamental discovery or decisive falsification of broader RH physical law.

Reproduction (actual executed code, removing unreachable conditional expression in forcing):
```python
import numpy as np
def run(N, kind, dt):
    rng=np.random.default_rng(11619)
    k=np.arange(1,N//2); j=np.arange(N)
    amp={'flat':np.ones(len(k)), 'power':1/k, 'random':rng.uniform(.4,1.6,len(k))}[kind]
    phases=rng.uniform(-np.pi,np.pi,(24,len(k)))
    phases[0]=0
    p=np.cos(2*np.pi*j[None,:,None]*k[None,None,:]/N+phases[:,None,:])@amp
    p/=np.linalg.norm(p,axis=1)[:,None]
    assert np.max(np.ptp(abs(np.fft.fft(p)),axis=0))<1e-12
    P=np.zeros((N+1,24,N)); P[:N]=np.stack([np.roll(p,-r,axis=1).T for r in range(N)],axis=-1)
    P=P.reshape(N+1,-1)
    I=np.eye(N); K=np.zeros((N+1,N+1)); K[:N,:N]=3*I-np.roll(I,1,0)-np.roll(I,-1,0); K[-1,-1]=1.4**2
    e=np.zeros(N+1); e[0]=1;e[-1]=-1; K+=np.outer(e,e)
    eig,U=np.linalg.eigh(K); w=np.sqrt(eig); c=U.T@P; a=U[-1,:,None]*c
    y=np.zeros_like(c); v=y.copy()
    f=lambda t: -U[-1,:,None]*np.sum(np.sin(w*t)[:,None]/w[:,None]*a,axis=0)**3
    acc=-eig[:,None]*y+f(0)
    t=4.
    for s in range(round(t/dt)):
        v+=dt*acc/2; y+=dt*v; acc=-eig[:,None]*y+f((s+1)*dt);v+=dt*acc/2
    d=np.sum(np.sin(w*t)[:,None]/w[:,None]*a,axis=0); u=np.sum(np.cos(w*t)[:,None]*a,axis=0)
    dy=U[-1]@y; du=U[-1]@v
    F=(u*u+1.4**2*d*d)/2; B=u*du+1.4**2*d*dy+d**4/4
    F=F.reshape(24,N); B=B.reshape(24,N).mean(axis=1)
    V=F.var(axis=1); M=F.mean(axis=1); assert np.ptp(M)<1e-13
    order=np.argsort(V); lo,mid,hi=order[0],order[12],order[-1]; mix=(V[hi]-V[mid])/(V[hi]-V[lo])
    Vm=mix*V[lo]+(1-mix)*V[hi]; Bm=mix*B[lo]+(1-mix)*B[hi]
    assert abs(Vm-V[mid])<1e-16
    return np.array([M[mid], V[mid],B[mid],Bm,mix]), (lo,mid,hi)
if __name__=='__main__':
    for N in [16,32]:
        for kind in ['flat','power','random']:
            a,ix=run(N,kind,.02);b,iy=run(N,kind,.01)
            assert ix==iy
            assert abs(b[2]-b[3])>1e-8
            assert np.max(abs(a-b))<1e-6
            print(N,kind,iy,repr(b.tolist()),'B contrast',b[2]-b[3],'refinement',np.max(abs(a-b)))
```

RESUME HERE (manager handoff): M116 confirms that detector nonlinearity and linear variance access different aspects of fourth-order correlations. Matching both mean and variance still leaves the response underdetermined in these prepared ensembles. Do not interpret the detector family as autonomous arithmetic generation. Follow manager's shift to independently generated mode-counting; keep this as a calibration and avoid further detector sweeps unless needed to discriminate a real candidate spectrum. No schedule changes, no protected file changes.
