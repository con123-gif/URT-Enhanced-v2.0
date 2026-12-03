# P-U37 — self-generated 2D vortex quadrupole recurrence (2026-12-03)

P1 OPEN. Manager handoff, continuation of P-U36 (62d64363f16cb953c94e0bd4a1e0f678b8991c6e). Read AGENTS, BOARD M40 tail (assigns optical rotation/radius), U36, first portions of state, research log and protocols. Latest separate Cathedral summary was PASS at bce727c (run 47079726700); no new CI claim. No protected files or gates edited. Not exhaustive prior-history audit. U33/U34 already cover rotating waves and cross-wave torque; here test recurrence of an internal quadrupole of a wound wave, not another torque sweep.

## Hypothesis and exact restricted prediction

Can angular winding and self-generated radial confinement enforce a material-independent phase recurrence? Use strong-nonlocal limiting Hamiltonian from U36 generalized to two transverse dimensions:
i u_s = -laplacian u + (D*|u|²)u, D(r)=sum_j w_j r^q_j, norm 1.
The real rotationally and translationally invariant convolution is reciprocal. E=int |grad u|² + (1/2) int rho (D*rho), J=int u*[-i(x d_y-y d_x)]u, norm conserved for sufficiently regular localized continuum solutions. Here s is scaled propagation length, not elapsed time. The limiting 2D scale for a unit-normalized response K=C/ell² exp[-(r/ell)^q] is a=(ell^(q+2)/(2gC))^(1/(q+2)), s=z/(2a²); C=q/[2pi Gamma(2/q)]. Same subtraction of uniform phase as U36, exact scaled finite-eps kernel (1-exp[-(eps r)^q])/eps^q; limit at fixed r. No convergence theorem for the evolving continuum state claimed.

For q=2, D*rho=|x|²-2x·<x>+<r²>. The prepared odd-parity class preserves zero centroid by inversion symmetry, so the dynamics are exactly linear harmonic evolution modulo a scalar phase. The Hamiltonian -laplacian+r² has eigenvalues 2(n_x+n_y+1). Odd parity implies n_x+n_y odd, hence frequencies 4k (integer k), and the normalized state recurs up to scalar phase at s=pi/2, regardless of winding and perturbation. Let Z=x+iy and P=p_x+i p_y, p=-i grad. Heisenberg equations Z'=2P, P'=-2Z imply Z(s)=Z(0)cos(2s)+P(0)sin(2s), and therefore Q(s)=<Z(s)^2>=A+B cos(4s)+C sin(4s) exactly. This is a material-specific smooth-kernel limit, not a logarithmic spectrum or universal phase spiral. In particular Q cannot have a nonzero asymptotic growth exponent. No restriction on initial shape apart from odd parity for recurrence, finite second moments for Q. Winding is prepared here, not generated. For q≠2 force is not linear in x; the harmonic recurrence is not mandated. Compare in optical experiment the complex density quadrupole (camera moments) and coherent field return (interferometric overlap) at independently calibrated propagation length z=pi a²; no zeta inputs. An exact harmonic recurrence is known oscillator physics, not a novel physical law.

## Executed computation

Local Python/SciPy, ten accepted trajectories; constrained imaginary-time preparation of winding ±1 with C4 rotation character, then autonomous real-time-in-s propagation with small seeded anisotropic perturbation or none. The imaginary-time step difference is not a stationary residual; q=1 reached the 1000 iteration cap at ~5.9e-8 update, so call it approximate preparation. Each trajectory spans s=4. Normalized least-squares residual R_Q=||Q-Qfit||/||Q-mean Q|| with Qfit spanning 1,cos4s,sin4s; denominator tiny for unperturbed radial control, so that residual is not meaningful there. Overlaps near pi/2 and pi sampled at nearest output time, not interpolated; high overlaps of a weakly perturbed nearly stationary state are not evidence of exact recurrence. No logarithmic phase slope fit performed. No prime, zeta, golden frequency or pitch encoded.

|case (N,L,dt)|Q initial abs|max abs Q|R_Q|overlap near pi/2|overlap near pi|relative E drift|absolute J drift|
|---|---:|---:|---:|---:|---:|---:|---:|
|q2 (129,32,.02)|.1226524|.1226524|.000295651|.999998575|.999995685|6.6621e-8|5.03e-14|
|q1 (129,32,.02)|.2749454|.2782900|.96740035|.999161861|.998928867|6.0658e-8|1.317e-7|
|q1.5 (129,32,.02)|.1875297|.1875297|.99520612|.999048920|.998825695|7.0859e-8|7.82e-11|
|q2 refinement (161,32,.01)|.1226524|.1226524|.000073999|.999998938|.999999970|1.649e-9|1.54e-13|
|q1 dt check, coarser grid (97,32,.01)|.2749392|.2782844|.96751379|.999158743|.998929916|1.4932e-8|1.319e-7|
|mixture w=.6633224253 (65,24,.02)|.1850620|.1850620|.98299126|.990624719|.990919583|6.351e-7|2.12e-10|
|mixture w=.6293349766 (65,24,.02)|.1800055|.1800055|.96715620|.998829439|.998804656|8.763e-8|2.45e-10|
|mixture w=.1551945890 (65,24,.02)|.1323358|.1323358|.29917246|.999847456|.999625611|3.866e-8|1.60e-9|
|q1 reversed winding (65,24,.02)|.2749590|.2749590|.97827382|.995755058|.995565078|1.525e-7|1.8702e-5|
|q1 unperturbed (65,24,.02)|1.0e-16|1.15e-14|undefined physically|.999999809|.999999778|1.387e-8|1.32e-13|

Mix = w r+(1-w)r², seeded w and different seeded perturbations, not a controlled fixed-preparation material sweep. Reversed winding also uses a different seed, not an exact chirality-paired comparison. Max accepted norm drift 1.54e-13; edge mass 3.33e-5 (reversed case). The two largest-box q1 runs edge mass ~1.2e-6. q2 harmonic residual drops ~4x on combined space/time refinement, consistent with second-order splitting. q1 residual remains ~.967 on timestep check, but this is not independent spatial convergence. Width squared q2 baseline 2.001095..2.001762, q1 5.408148..5.422488, q1.5 2.996528..2.998128. No evidence of universal material-independent harmonic recurrence; no empirical evidence or general exclusion of logarithmic/arithmetic spectra. The nonzero quadrupole is seeded. No claim of long-term vortex stability.

Failed attempts preserved: initial C4 projection used wrong sign, annihilated input, fixed before data collection. L=16 and L=24 q1 baseline exceeded original edge threshold 1e-5 (1.05e-4 and 1.85e-5 respectively); rejected those batches. Increased baseline L to 32. Final accepted threshold 1e-4 deliberately allows coarse controls, not a convergence certificate. Large batch timed out after q2 refined case; reran remaining cases using cached convolution and smaller grids as printed. No full high-resolution q1 refinement, no continuum certification, no causal material propagation. Choices of kernel powers, C4, winding, perturbations, domain and integration parameters investigator-selected.

## Reproduction

The following equivalent Python uses cached linear convolution for all cases (first four accepted outputs originally used scipy.signal.fftconvolve, mathematically same operation). Reproduce in batches if timeout. For the originally executed first four use cached=False. No CI execution claimed.

```python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.signal import fftconvolve
from scipy.fft import fft2,ifft2,fftfreq,rfft2,irfft2,next_fast_len

def run(parts,N=129,L=32,dt=.02,T=4,seed=0,sign=1,pert=.05,cached=True):
    h=L/N; x=(np.arange(N)-N//2)*h; X,Y=np.meshgrid(x,x); R=np.hypot(X,Y); Z=X+1j*Y; theta=np.angle(Z)
    rr=h*np.arange(-N+1,N); D=np.hypot(rr[:,None],rr[None,:]); K=sum(w*D**q for w,q in parts)
    k=2*np.pi*fftfreq(N,h); kx,ky=np.meshgrid(k,k); k2=kx*kx+ky*ky
    def integ(a):return h*h*np.sum(a)
    def norm(u):return u/np.sqrt(integ(abs(u)**2))
    P=next_fast_len(3*N-2); Kf=rfft2(K,s=(P,P))
    def V(u):
        if not cached:return fftconvolve(abs(u)**2,K,mode='same')*h*h
        return irfft2(rfft2(abs(u)**2,s=(P,P))*Kf,s=(P,P))[N-1:2*N-1,N-1:2*N-1]*h*h
    def step(u,t):
        a=np.exp(-t*V(u)/2)*u; a=ifft2(np.exp(-t*k2)*fft2(a)); return np.exp(-t*V(a if t.real==0 else norm(a))/2)*a
    u=norm((Z if sign==1 else Z.conj())*np.exp(-R*R/2)); it=.01
    for i in range(1000):
        a=step(u,it); a=sum((-1j*sign)**j*np.rot90(a,j) for j in range(4))/4
        assert integ(abs(a)**2)>=1e-12
        a=norm(a); err=np.sqrt(integ(abs(a-u)**2));u=a
        if err<2e-9:break
    rng=np.random.default_rng(seed); ang=rng.uniform(0,2*np.pi); mix=rng.uniform(-1,1)
    u=norm(u*(1+pert*(np.cos(2*theta+ang)+1j*mix*np.sin(2*theta+ang))*R**2*np.exp(-R**2/4)))
    u0=u.copy()
    def obs(a):
        den=abs(a)**2; f=fft2(a); px=ifft2(kx*f);py=ifft2(ky*f)
        E=integ(abs(px)**2+abs(py)**2)+.5*integ(den*V(a)); J=integ(np.real(np.conj(a)*(X*py-Y*px)))
        Q=integ(den*Z**2); width=integ(den*R**2); edge=integ(den*(R>L*.42))
        return np.array([E,J,width,Q.real,Q.imag,abs(integ(np.conj(u0)*a))**2,edge,integ(den)])
    a0=obs(u); rows=[a0]; ns=round(T/dt); times=[0.]
    for j in range(ns):
        u=step(u,1j*dt)
        if (j+1)%2==0:rows.append(obs(u));times.append((j+1)*dt)
    arr=np.array(rows); times=np.array(times); Q=arr[:,3]+1j*arr[:,4]
    rec=[arr[np.argmin(abs(times-t)),5] for t in [np.pi/2,np.pi] if t<=T]
    mat=np.column_stack([np.ones(len(times)),np.cos(4*times),np.sin(4*times)])
    fit=mat@np.linalg.lstsq(mat,Q,rcond=None)[0]; fiterr=np.linalg.norm(Q-fit)/max(np.linalg.norm(Q-Q.mean()),1e-15)
    print(parts,N,L,dt,seed,sign,pert,'it',i,err,'J0',a0[1],'Q0',abs(Q[0]),'Qmax',max(abs(Q)),'fiterr',fiterr,'rec',rec,'Eerr',max(abs(arr[:,0]/a0[0]-1)),'Jerr',max(abs(arr[:,1]-a0[1])),'normerr',max(abs(arr[:,7]-1)),'edge',max(arr[:,6]),'widthrange',min(arr[:,2]),max(arr[:,2]),flush=True)
    assert max(abs(arr[:,7]-1))<1e-10 and max(arr[:,6])<1e-4 and abs(a0[1]-sign)<.1
    return arr

if __name__=='__main__':
    for p in [[(1,2)],[(1,1)],[(1,1.5)]]:run(p,cached=False)
    run([(1,2)],N=161,dt=.01,cached=False)
    run([(1,1)],N=97,dt=.01)
    for s,w in enumerate(np.random.default_rng(37).uniform(.1,.9,3)):run([(float(w),1),(1-float(w),2)],seed=s+1,N=65,L=24)
    run([(1,1)],seed=2,sign=-1,N=65,L=24)
    run([(1,1)],pert=0,N=65,L=24)
```

## Manager handoff / resume

Exact smooth limiting recurrence and Q identity CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, numerical nonquadratic contrast provisional. No substantial new fundamental discovery; no broad falsification; no RH solved. No direct RH/golden spiral interaction (not independently generated). Avoid more optical kernel sweeps: next distinct test is whether a self-consistent scale-free radial wave system generates **multiplicative radial nodes** independent of outer and inner scales, with regularity, flux and bounded energy as physical checks. Compare ordinary confinement and scale-anomalous inverse-square interactions; do not encode desired spectrum, and check specialist overlap before selecting. If using inverse-square model distinguish geometric bound-state spectrum from logarithmic mode frequencies and known discrete scale invariance; any cutoff-dependent result is not universal. No notification warranted. Independent audit pending, schedules unchanged.
