# P-U70 — finite-band instability generates vortices, but onset follows conventional growth clock
2026-12-04. P1/G1 OPEN. Independent physical lane. Resume U69 7ded7d6daa460b9c827ce029e478f747e5b185b5; read root AGENTS, U69, directory and BOARD M77 tail. U62 broadband vortices and U64 persistence examined a different screened dynamical mediator; U69 competing static kernels selected finite wavelength but only early linear phase. Here track first topological defect onset beyond that phase with equal-growth-time controls. Auxiliary notes and full Cathedral state/log/CI not refreshed this run; historical novelty not asserted. No gate, workflow or schedule edits.

Hypothesis: spontaneous phase circulation from finite-band nonlocal index instability could show distinctive geometric organization. Native equation i psi_t=-Delta psi/2+(G*rho-Ghat(0))psi, rho=|psi|², as U69. Real even kernel makes H=integral [|grad psi|²/2+rho(G*rho)/2] and norm conserved. Static nonlocal approximation, not relativistic causal propagation. Gaussian Ghat=1.6 exp(-2k²)-1.2 exp(-k²/8), rational Ghat=1.6/(1+2k²)-1.2/(1+k²/8); repulsive local Ghat=.4. Same zero-k and second derivative for nonlocal kernels. All physical coefficients chosen, not fitted. U69 linear density growth rates lambda_max=.9149973733 and .5943822707, respectively. Derive conventional prediction for small broadband perturbation amplitude a: time to O(1) modulation ~ log(1/a)/lambda_max plus preparation- and nonlinear-dependent offset. This logarithm is a transient amplification clock, not a logarithmic spectrum or proper time. Halving a predicts delay ~log(2)/lambda_max=.7575 in Gaussian model if a fixed threshold approximation holds. Reflection reverses winding signs exactly because the real radial kernel and Laplacian commute with reflection. There is no explicit chirality bias. Local phase winding on a plaquette measured by wrapped link-phase sum / 2pi; neutrality on periodic grid is a geometry identity, not a dynamical discovery. No primes, golden angle or zeta inserted.

Executed NumPy split-step FFT in local container. Periodic L=32, density rms .006 and independent phase rms .003, support integer wavevectors <=15, phases drawn independently with conjugate symmetry. Same physical modes under refinement. Sample every .5 dimensionless time. First positive plaquette count is onset at this sampling resolution; counts positive and negative separately, equal in all accepted samples. Energy normalization max(.1,abs(H0)) per area, not perturbation energy. First attempts T=12 and T=10 at dt=.025 failed Gaussian energy threshold .002 (observed .005243750666657); reduced dt for all accepted runs, no relaxed acceptance. Extended rational comparison N=96 dt=.00625 T=16 also failed energy threshold for all three seeds (.0028665081,.0031779424,.0025445654); reran N=128 dt=.003125 T=14. Sixteen accepted trajectories; no claim of continuous-time exact core detection.

## Numerical receipts
Columns kernel,N,dt,seed,amp,mirror,onset,peak positive count,final positive count,min sampled rho,final band fraction,max high-k kinetic fraction,max normalized energy deviation.
~~~text
gauss 96 .0125 17 .006 F 7.5 71 71 1.6987087e-5 .30418677 .00166711 .001314784
gauss 96 .0125 23 .006 F 7.0 52 52 4.6892623e-6 .32379593 .00135573 .001022928
gauss 96 .0125 31 .006 F 7.5 59 59 1.8330151e-5 .32351261 .00135211 .001305384
rational 96 .0125 17 .006 F none 0 0 .18715468 .42418482 .00422519 .000144188
rational 96 .0125 23 .006 F none 0 0 .19794147 .39887956 .00841530 .000209013
rational 96 .0125 31 .006 F none 0 0 .17719740 .62115851 .00014182 .00000396333
repulsive 96 .0125 17 .006 F none 0 0 .97359982 .21578801 1.30434e-11 2.79989e-9
repulsive 96 .0125 23 .006 F none 0 0 .97799737 .22607856 1.37457e-11 2.94687e-9
repulsive 96 .0125 31 .006 F none 0 0 .97710519 .22194982 1.20759e-11 2.48775e-9
gauss 128 .0125 17 .006 F 7.5 72 72 5.85230e-7 .30392451 .00002146 .001314119
gauss 96 .00625 17 .006 F 7.5 71 71 1.59247e-5 .30408153 .00168044 .000328935
gauss 96 .0125 17 .003 F 8.0 58 58 3.60656e-6 .39494860 .00135913 .001004738
gauss 96 .0125 17 .006 T 7.5 71 71 1.69871e-5 .30418677 .00166711 .001314784
rational 128 .003125 17 .006 F 11.0 69 68 8.09809e-6 .24654777 .00708700 .000466150
rational 128 .003125 23 .006 F 11.0 54 54 7.84994e-6 .27144099 .00734801 .000471947
rational 128 .003125 31 .006 F 12.0 65 65 3.63562e-6 .25276354 .00714864 .000338591
~~~
Last three T=14, others T=10. Max norm drift 4.97379915e-13. Baseline temporal refinement changes no sampled counts and reduces normalized energy error by factor ~4; spatial refinement changes counts by at most one. Reflected run reproduces all sampled counts. The Gaussian produces 52–71 positive defects at t=10; rational produces none at that time but 54–68 at t=14, so equal wall-clock comparison misidentifies ordinary slower instability as special vortex selection. Scaled onset lambda_max*t: Gaussian 6.40–6.86, rational 6.54–7.13. Half amplitude shift .5 vs approximate predicted .76, compatible with coarse sampling and nonlinear threshold variation but not precise validation. A physical discriminator is changing initial perturbation amplitude and independently calibrating gain; plot first vortex-pair onset against log(1/a), with matched growth clocks across materials. Do not infer golden pitch from vortex counts. No phase-circulation persistence, logarithmic hierarchy or direct golden tunnel measurement. No lab evidence. Short runs, three seeds, mismatched control energies, rational extended control at different resolution/time, finite sample spacing, unresolved subgrid core dynamics; max energy error .13148% of reference energy, not of fluctuation energy. This is conventional symmetry breaking and a diagnostic correction, not a substantial fundamental discovery or decisive broad falsification. No notification.

## Replay
~~~python
import numpy as np, json

def run(N,dt,kind,seed,amp=.006,T=10,mirror=False):
    L=32.; q=2*np.pi*np.fft.fftfreq(N,d=L/N); k2=q[:,None]**2+q[None,:]**2
    G={'gauss':1.6*np.exp(-2*k2)-1.2*np.exp(-k2/8),'rational':1.6/(1+2*k2)-1.2/(1+k2/8),'repulsive':np.full_like(k2,.4)}[kind]
    rng=np.random.default_rng(seed); a=np.zeros((N,N),complex); b=a.copy()
    for i in range(-15,16):
        for j in range(-15,16):
            if 0<i*i+j*j<=225 and (i>0 or (i==0 and j>0)):
                for v in (a,b):
                    z=np.exp(2j*np.pi*rng.random()); v[i%N,j%N]=z; v[-i%N,-j%N]=z.conjugate()
    a=np.fft.ifft2(a).real; b=np.fft.ifft2(b).real
    psi=np.sqrt(1+amp*a/a.std())*np.exp(1j*.5*amp*b/b.std())
    if mirror: psi=psi[(-np.arange(N))%N,:]
    def V(r): return np.fft.ifft2(G*np.fft.fft2(r)).real
    def obs(p):
        r=abs(p)**2; F=np.fft.fft2(p)/N**2
        E=(k2*abs(F)**2).sum()/2+np.mean(r*V(r))/2
        x=np.angle(np.roll(p,-1,axis=0)*p.conj()); y=np.angle(np.roll(p,-1,axis=1)*p.conj())
        w=np.rint((x+np.roll(y,-1,axis=0)-np.roll(x,-1,axis=1)-y)/(2*np.pi)).astype(int)
        dp=np.fft.fft2(r-r.mean())/N**2; pw=abs(dp)**2
        return [float(E),float(r.mean()),int((w>0).sum()),int((w<0).sum()),float(r.min()),float(r.max()),float(pw[(k2**.5>=.9)&(k2**.5<=1.7)].sum()/max(pw.sum(),1e-30)),float((k2*abs(F)**2)[k2**.5>np.pi*N/L*.75].sum()/max((k2*abs(F)**2).sum(),1e-30))]
    o=obs(psi); E0,M0=o[:2]; rows=[[0,*o]]; maxE=maxM=0.; phase=np.exp(-1j*dt*k2/2)
    for i in range(1,round(T/dt)+1):
        psi*=np.exp(-.5j*dt*(V(abs(psi)**2)-G[0,0])); psi=np.fft.ifft2(phase*np.fft.fft2(psi)); psi*=np.exp(-.5j*dt*(V(abs(psi)**2)-G[0,0]))
        if i%round(.5/dt)==0:
            o=obs(psi); maxE=max(maxE,abs(o[0]-E0)/max(.1,abs(E0))); maxM=max(maxM,abs(o[1]-M0)); rows.append([i*dt,*o]); assert o[2]==o[3]
    assert maxE<.002 and maxM<1e-10,(kind,N,dt,maxE,maxM)
    return dict(N=N,dt=dt,kind=kind,seed=seed,amp=amp,mirror=mirror,maxE=maxE,maxM=maxM,rows=rows)
if __name__=='__main__':
    cases=[(96,.0125,k,s) for k in ['gauss','rational','repulsive'] for s in [17,23,31]]+[(128,.0125,'gauss',17),(96,.00625,'gauss',17),(96,.0125,'gauss',17,.003),(96,.0125,'gauss',17,.006,10,True)]
    r=[run(*c) for c in cases]
    r.extend(run(128,.003125,'rational',s,T=14) for s in [17,23,31])
    print(json.dumps(r))
~~~

Manager handoff: independently audit scaled onset comparison; reject apparent Gaussian-specific topological effect based solely on same time horizon. No arithmetic emergence. RESUME HERE: move from scalar vortex counts to directly discriminating spiral winding using calibrated angular/radial phase correlations of reciprocal nonlocal kernels and matched-growth controls. Do not assign a pitch or prime mode to initial dynamics. Check latest board and auxiliary records before selecting next experiment.