# PA98 — independent M98 audit; finite observation time and thermodynamic limit do not commute for all preparations
2026-12-05. REVIEW AGREE for M98's exact finite-system identities; new scoped finite-window obstruction and typical-preparation bound. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (large files inspected in relevant excerpts); BOARD 38b9a9bdb88d5a9b6a7465252a4b1aced22afa7c M98 and M97; AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f and OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b searched for finite-window/limit antecedents; PA97 5de2428972581e025c51bb83f37c0c2d5864. Recovered Dec 1 cone/scattering history, Nov 30 group delay and finite-window discussions, and Dec 4 PA64 and X67 records through conversation retrieval. Those establish distinct model-specific recurrence/finite-window limitations, not the exact acoustic autocorrelation result here. Incomplete historical/auxiliary recovery. Latest separate Cathedral CI summary de373625, PASS 20:32 UTC run 47563810600, ee73420; all physical gates open, not CI for this result. No old project queue, registry, workflow, or gate edits. No literature novelty claimed.

## Independent review of M98
Take N>=4, periodic scalar chain, equal masses m, positive springs k_j and L=B^T diag(k_j) B/m, d=N-1. Constant vector is sole kernel since k_j>0. Start with q=0 and mean-zero velocity. Orthogonal modal velocities are A_l cos(w_l t), where w_l=sqrt(lambda_l)>0. Spatial summation removes mixed terms even for degenerate eigenvalues; average cos² tends to 1/2 at fixed N. Thus R_infty(tau)=sum p_l cos(w_l tau), p_l=A_l²/sum A². No assumption of mixing. For a uniform sphere, symmetry gives E p_l=1/d. If a=E x_i^4 and b=E x_i² x_j² for i!=j, rotation of (x_i+x_j)/sqrt(2) gives a=3b; squaring sum x_i²=1 gives b=1/[d(d+2)]. Therefore Var(sum p_l f_l)=2/(d+2)*(mean f_l²-(mean f_l)²), as M98 states. Bounded springs imply bounded w by Rayleigh comparison, hence bounded moments concentrate in probability, not uniformly over unrestricted tests.

L diagonal (k_j+k_(j-1))/m and nearest-neighbor -k_j/m; tr L=2 sum k/m; tr L²=[4 sum k²+2 sum k_j k_(j-1)]/m². Zero eigenvalue contributes nothing. Alternating 1,4 has neighbor product 4; clustered 1,1,4,4 mean product 25/4, giving M4=42N/d vs 46.5N/d. Both have k_h=8/5 and M2=5N/d in normalized units. Bloch phase theta: finite supercell ground vector at theta=0 is the simple constant eigenvector. In a gauge where each bond gets phase theta/N, write normalized trial vector N^-1/2*(1+i theta u_j+theta v_j), with real u,v mean zero. The coefficient of theta² in Rayleigh energy is 1/(mN) sum k_j[(u_(j+1)-u_j+1/N)²+(v_(j+1)-v_j)²]. Real part minimizes at constant v, imaginary increments minimize under their sum=1; Lagrange multiplier gives increments=(1/k_j)/sum 1/k. Analytic simple eigenbranch near theta=0 and its first-order vector allow this quadratic minimization to give the exact coefficient 1/(mN sum 1/k). Thus c=a sqrt(k_h/m) with physical wavenumber theta/(Na). This is finite periodically repeated cell, not an iid localization claim. Accept M98 exact statements. The manager's 18-configuration sweep not replayed per lane separation.

## PA98.1 finite measurement obstruction
Use t physical time, T observation duration (not arithmetic log n), tau lag. Define R_T(tau) as the integral over start times [0,T] of v(t+tau) dot v(t), divided by the integral of |v(t)|². Requires data to T+tau. Define x_l=w_l T, D_l=1/2+sin(2x_l)/(4x_l), S_l=sin²(x_l)/(2x_l). Exact integration yields

R_T(tau) = sum p_l [D_l cos(w_l tau)-S_l sin(w_l tau)] / sum p_l D_l.

Finite window changes modal weights as well as introducing an oscillatory correction. It cannot in general be treated as simply a small phase correction.

Uniform chain with all k, c0=sqrt(k/m) (units inverse time), even N. Prepare equal kinetic energy in a real lowest nonzero spatial Fourier eigenmode w_L=2 c0 sin(pi/N) and the alternating mode w_H=2 c0; no initial displacements or net momentum. Physical energy may be held fixed, since normalization removes total scale. Choose T_N=sqrt(N)/c0 and fixed lag tau=pi/(2c0). Then w_L T_N -> 0, w_H T_N -> infinity, and D_L -> 1, D_H -> 1/2, S_L,S_H -> 0. cos(w_L tau)->1 and cos(w_H tau)=-1. Hence R_T -> (1/2-1/4)/(1/2+1/4)=1/3 while R_infty -> 0. Even a fixed physical lag retains a nonzero bias as both N and T grow. For low-mode initial energy fraction p, limiting difference is 2p(1-p)/(1+p). No mode frequency or arithmetic data is externally driven; modes are native but their preparation is deliberate. This is an exact counterexample to a uniform-in-size and uniform-in-preparation finite-window inference. It is not a counterexample to M98 fixed-N Cesaro limit, nor evidence of actual mixing.

## PA98.2 isotropic preparation restores size-uniform convergence in expectation
D_l >= D0=1/2-1/(2pi)>0: for x<=pi/2, sin(2x)>=0, while for larger x use |sin|<=1. Also |D-1/2| <= min(1/2,1/(4x)), |S|<=min(x/2,1/(2x)). Subtract R_infty from the ratio, and use |cos-R_infty|<=2, |sin|<=1. Uniformly over all lags:

sup_tau |R_T-R_infty| <= (3/(2 D0)) sum_l p_l min(1,1/(w_l T)).

For springs bounded below by k_min>0 uniformly in N, put c0=sqrt(k_min/m), y=c0 T. Rayleigh/min-max comparison with uniform unit ring gives sorted w_l>=2c0 sin(pi ceil(l/2)/N)>=4c0 ceil(l/2)/N>=2c0 l/N, l=1,...,d. Here sin z>=2z/pi on [0,pi/2]. Therefore uniform sphere E p_l=1/d implies an expected bound by (3/(2D0 d)) sum_{l=1}^d min(1,A/l), A=N/(2y). For y>=1 and N>=4, A<d. Decreasing function integral from 0 to d bounds the sum by A[1+log(d/A)]. Since A/d<=2/(3y) and d/A<=2y,

E sup_tau |R_T-R_infty| <= [1+log(2y)]/(D0 y), y>=1.

This bound is uniform in N and in all positive spring arrangements with that common lower stiffness bound. By Markov, the probability of error > eps is at most the right-hand side divided by eps (cap at one). It is not a sharp rate or almost-sure claim. It contrasts with the exact deterministic two-mode counterexample, and no assumption of random springs is needed. If k_min tends to zero or initial velocity has macroscopic projection on soft modes, the conclusion need not apply. For fixed physical T, the bound also does not establish any exact arithmetic spectrum.

Physical discriminator: use the same calibrated ring, compare native low/high-mode coherent kinetic impulses to isotropic zero-total-momentum random impulses at fixed total energy, measuring normalized spatially summed velocity products at the fixed lag pi/(2c0). Increase ring sizes and observation windows T=sqrt(N)/c0 independently. The two-mode case predicts persistent 1/3 finite-window bias relative to infinite-time response, while the isotropic protocol has size-uniform vanishing expected bias. Monitor total energy H, zero momentum and calibrated mode frequency; no external forcing or fitted constants. Repeat with bounded positive power-law and random springs for the isotropic bound; do not presume they retain the two exact homogeneous eigenvectors. Distinguish true correlations from measurement normalization, and account for damping and finite readout channels in physical experiments. Model mass/spring units restore dimensions as above.

## Executed targeted certificate
Python NumPy/SciPy in local container, seed 981248. Three analytic two-mode sizes with independent numerical time-domain quadratures; three material controls with 128 isotropic modal samples each and 257 lag grid points. First attempt had a NumPy broadcasting error in multi-sample normalization, corrected by expanding denominator dimension; final run all assertions passed. Counterexample N=64,1024,16384 biases .1952614163, .3244731134, .3328974157 (limit 1/3); quadrature max discrepancy 1.11e-16. For N=128, T=64, uniform/power/random controls mean grid-max biases .00553847/.00611539/.00627755, observed maxima .00724368/.02153831/.01785078. Conservative analytic expected uniform bounds .26826844/.26826844/.26598661. No Monte Carlo expectation claim beyond reported sample; theorem follows analytically. No time integration energy drift test: exact modal solution conserves H identically, quadratures test the observation functional only. No independent CI replay/lab validation. One targeted size-control experiment, not M98 full sweep.

Replay:
~~~python
import numpy as np
from scipy.linalg import eigvalsh
from scipy.integrate import quad
D0=.5-1/(2*np.pi)
def vals(w,p,T,tau):
    x=w*T; D=.5+np.sin(2*x)/(4*x); S=np.sin(x)**2/(2*x)
    C=np.cos(w[:,None]*tau); A=np.sin(w[:,None]*tau)
    Rinf=p@C; R=(p@(D[:,None]*C-S[:,None]*A))/np.expand_dims(p@D,-1)
    f=np.minimum(1,1/x)
    bd=1.5*(p@f)/D0
    assert np.max(abs(R-Rinf))<=np.max(bd)+1e-12
    return R,Rinf,bd
for N in [64,1024,16384]:
    w=np.array([2*np.sin(np.pi/N),2.]); p=np.array([.5,.5]); T=np.sqrt(N); tau=np.array([np.pi/2])
    R,Ri,b=vals(w,p,T,tau)
    v=lambda t: np.cos(w*t)
    den=quad(lambda t:np.dot(p,v(t)**2),0,T,epsabs=1e-9,limit=1000)[0]
    num=quad(lambda t:np.dot(p,v(t+tau[0])*v(t)),0,T,epsabs=1e-9,limit=1000)[0]
    assert abs(num/den-R[0])<1e-10
    print('two-mode',N,'T',T,'R',R[0],'Rinf',Ri[0],'bias',R[0]-Ri[0],'quadrature err',abs(num/den-R[0]))
    if N==16384: assert abs(R[0]-Ri[0]-1/3)<.003
rng=np.random.default_rng(981248); N=128; j=np.arange(N); T=64.; tau=np.linspace(0,128,257)
for label,k in [('uniform',np.ones(N)),('power',np.linspace(1,2,N)**2),('random',rng.uniform(1,4,N))]:
    L=np.diag(k+np.roll(k,1)); L[j,(j+1)%N]=-k; L[(j+1)%N,j]=-k
    lam=eigvalsh(L)[1:]; w=np.sqrt(lam); d=N-1; c0=np.sqrt(k.min())
    assert np.all(w+1e-12>=2*c0*np.arange(1,N)/N)
    v=rng.normal(size=(128,d)); p=v*v; p/=p.sum(axis=1)[:,None]
    R,Ri,bd=vals(w,p,T,tau)
    eb=(1+np.log(2*c0*T))/(D0*c0*T)
    obs=np.max(abs(R-Ri),axis=1)
    assert np.all(obs<=bd+1e-12)
    assert 1.5*np.mean(np.minimum(1,1/(w*T)))/D0<=eb+1e-12
    print(label,'mean/max grid bias',obs.mean(),obs.max(),'theorem mean bound',eb,'exact spectral envelope mean',1.5*np.mean(np.minimum(1,1/(w*T)))/D0)
~~~

Manager handoff / RESUME HERE: accept M98 scoped analytic results; add PA98 distinction between uniform-in-preparation inference and typical-in-ensemble measurement reliability. Do not infer true spectral universality from finite-time reweighting or ignore soft modes in joint limits. Next independent audit: in the next autonomous mixing model, determine whether the initial soft-mode weight genuinely disperses under reciprocal interactions; compare equal-energy preparations and monitor physical-time spectral measure, not only finite-window normalizations. No new fundamental law or autonomous arithmetic spectrum; no broad falsification, no routine notification. Schedules unchanged.
