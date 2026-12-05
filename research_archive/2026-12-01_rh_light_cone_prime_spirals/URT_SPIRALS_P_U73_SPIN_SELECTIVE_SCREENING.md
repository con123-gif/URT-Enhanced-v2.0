# P-U73 — spin-selective screened interactions, independently calibrated instability threshold
2026-12-05. P1/G1 OPEN. Model-level analytical prediction and executed simulation, physical identification pending. Prior U72 reciprocal conversion exact common-index symmetry and regular-core obstruction; U69/U70 scalar finite-band growth, U71 radial phase flux. Manager BOARD latest M80: screened reciprocal nonlocal index and relative rotation. Retrieved AGENTS, opening excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and CI summary (Cathedral CI PASS at 48371fb, unrelated to this experiment); archive tree, U72 and latest board tail checked. Auxiliary historical/specialist records not exhaustively inspected; no novelty claim. Separate RH lane; do not edit other files or schedules.

Hypothesis: a spin-dependent index breaks U72's uniform internal rotation symmetry and may generate an autonomous relative-density pattern at a finite wavelength while preserving total density. Can it select a universal threshold or logarithmic hierarchy without encoding it? Hamiltonian model in units hbar=M=n0=1:
i Psi_t = [-Delta/2 + gd n + (G*s) sigma_z - Omega sigma_x] Psi,
n=|psi1|²+|psi2|², s=|psi1|²-|psi2|², G real even convolution with Fourier symbol 2.2/(1+ell² k²)-1.8/(1+.25 k²). gd=1.5. Uniform equal-phase lower mixing state exp[-i(gd-Omega)t](1,1)/sqrt(2). E=integral [sum |grad psi_i|²/2+gd n²/2+s(G*s)/2-Omega Psi†sigma_x Psi]. Norm and E conserved by real Hamiltonian; total local continuity n_t+div Im(Psi†grad Psi)=0; individual exchange terms cancel. Dimensional restoration: kinetic hbar² k²/(2M), gd and G have energy/areal-density units, mixing energy hbar Omega, screening lengths ell and .5 measured in chosen length unit; density n0 multiplies interaction strengths in dispersion. Instantaneous screened index is not a finite-speed mediator.

Derive by factoring out uniform phase and projecting perturbation onto symmetric and antisymmetric spinors. For antisymmetric complex perturbation z=u+iv, the first-order imbalance is 2u (n0=1); i z_t=(epsilon+2Omega)z+2G*u. Thus u_t=A v, v_t=-B u with A=epsilon+2Omega, B=A+2G(k), epsilon=k²/2. The density channel independently has omega_d²=epsilon(epsilon+2gd). The spin channel has omega_s²=A B. For Omega>0, exponential spin growth exists precisely where B<0; it is not an energy eigenvalue becoming complex in the underlying Hermitian many-body system, but a linearized dynamical instability of the uniform preparation. Threshold Omega_c=max_k[-G(k)-k²/4] in these units (if negative, no positive-Omega instability). It is selected by independently calibrated kernel and mixing, not arithmetic. Numerical scalar minimization on k in [0,5] estimates Omega_c for ell=1,1.5,2,2.5,3 as .0901683,.5171728,.7784746,.9521879,1.0756325 respectively; minimizing k 1.01404,.941874,.854889,.783288,.725550. These are numerical estimates, not certified extrema. For finite periodic box the same max is over its discrete allowed k. Local positive G=.4 is the identical k=0 response control; local negative G=-1 is a similar fastest-growth control, not matched energy or full dispersion. No RH, prime or golden amplitudes or frequencies inserted. Relative-density pattern is not phase winding.

Executed Python/NumPy/SciPy sandbox: 20 accepted nonlinear split-step simulations, square period L=48, three independently seeded broadband real+imaginary spin perturbations with RMS 1e-4 each, same continuous bandlimited preparation under grid refinement. No imposed spiral. n=96, dt=.025, T=6, one timestep and one spatial refinement. Compared full final complex Fourier transform of real imbalance to the independently evolved linear prediction 2[cosh(lambda*T)u0+A sinh(lambda*T)/lambda v0] with lambda²=-AB. No fitted frequency or amplitude. Final spin RMS, total density RMS, predicted unstable-band power, power-weighted k and Fourier relative L2 error measured. Across seeds:
- ell=2, Omega=.15: max growth 1.0019514, fastest sampled k=1.1260417, spin RMS .0226585–.0238124, density RMS .00016323–.00017697; unstable-band power .9997486–.9997810; mean k 1.182896–1.197571; Fourier relative error .001008–.001018.
- ell=2, Omega=.7: max growth .52667975, kfast .87810184; spin RMS .00210796–.00235557; density RMS 1.3330e-6–1.6287e-6; unstable-band power .972943–.981267; mean k .887558–.914024; error .003105–.003284.
- ell=2, Omega=.85 above predicted threshold: no unstable modes; spin RMS .000277845–.000282827; density RMS 7.554e-8–7.650e-8; mean k 1.461694–1.471242; error .003436–.003719.
- ell=1, Omega=.15: no unstable modes; spin RMS .000273854–.000278502; density RMS ~3.25e-8; error <.000366.
- local G=.4, Omega=.15: no unstable modes; spin RMS .000179702–.000181977; density RMS ~3.8e-8; error <.000220.
- local G=-1, Omega=.15: growth .9999968, kfast 1.1853471; spin RMS .0272474–.0285268; density RMS .00023476–.00026210; unstable-band power .9997914–.9998818; mean k 1.229150–1.245714; error .001330–.001370.
- seed17 baseline vs half dt vs doubled n: spin RMS .02309750,.02311012,.02309750; mean k 1.18289616,1.18297428,1.18289616; Fourier error .001007967,.000433476,.001007967; max relative energy error 3.82831e-8,9.58032e-9,3.82831e-8. Max relative energy error all runs 5.08985e-8, max absolute mean-norm error 9.415e-14. All programmed assertions passed. Energy normalized by initial full energy including uniform background, so small relative drift is not independently a bound on perturbation energy error; direct Fourier comparison is stronger here.

Discriminating physical prediction: in a two-component coherently coupled wave medium with independently measured spin-dependent response, increase mixing while keeping prepared density, response lengths and perturbation fixed. The unstable ring contracts/disappears at the measured threshold; spin-resolved density grows at first order while total density is unchanged at first order. A local interaction with similar growth rate produces comparable patterns, so ring selection alone is not evidence of a new arithmetic law. Measure both density channels and growth rate, not only total intensity. No nonlinear stationary pitch, direct golden tunnel, interacting RH/golden spirals, logarithmic temporal spectrum, prime hierarchy, laboratory evidence or CI replay. Chosen couplings, periodic geometry, weak noise, short pre-saturation window, just three seeds and unmatched controls. Do not promote these results to general falsification or discovery. Independent audit pending.

## Executed replay (save as u73.py; OPENBLAS_NUM_THREADS=1)
~~~python
import numpy as np
from scipy.signal import resample
L=48.; gd=1.5; T=6.; amp=1e-4

def run(n,dt,ell,om,kind,seed):
 k=2*np.pi*np.fft.fftfreq(n,d=L/n); q=k[:,None]**2+k[None,:]**2; e=q/2
 G=2.2/(1+ell**2*q)-1.8/(1+.25*q) if kind=='nonlocal' else np.full_like(q,.4 if kind=='local' else -1.)
 A=e+2*om; B=A+2*G; lam=np.sqrt((-A*B).astype(complex)); growth=lam.real
 rng=np.random.default_rng(seed); f=[]
 for _ in range(2):
  a=rng.normal(size=(48,48)); kk=2*np.pi*np.fft.fftfreq(48,d=1.); a=np.fft.ifft2(np.fft.fft2(a)*((kk[:,None]**2+kk[None,:]**2<2.5**2)&(kk[:,None]**2+kk[None,:]**2>0))).real
  a=resample(resample(a,n,axis=0),n,axis=1); f.append(amp*a/np.std(a))
 z=f[0]+1j*f[1]; p=np.stack([(1+z)/np.sqrt(2),(1-z)/np.sqrt(2)]); p/=np.sqrt(np.mean(np.sum(abs(p)**2,axis=0))); p0=p.copy()
 def conv(s):return np.fft.ifft2(G*np.fft.fft2(s)).real
 def obs(p):
  d=abs(p)**2; return d.sum(0),d[0]-d[1]
 def energy(p):
  d,s=obs(p); return np.mean(np.sum(abs(np.fft.fft2(p,axes=(-2,-1)))**2,axis=0)*e)/n**2 + np.mean(gd*d*d/2+s*conv(s)/2-2*om*np.real(p[0].conj()*p[1]))
 def pot(p,h):
  d,s=obs(p); h0=gd*d; hz=conv(s); return p*np.exp(-1j*h*np.stack([h0+hz,h0-hz]))
 def mix(p,h):return np.cos(om*h)*p+1j*np.sin(om*h)*p[::-1]
 phase=np.exp(-1j*e*dt); E0=energy(p); maxE=maxN=0
 for i in range(round(T/dt)):
  p=pot(p,dt/2); p=mix(p,dt/2); p=np.fft.ifft2(np.fft.fft2(p,axes=(-2,-1))*phase,axes=(-2,-1)); p=mix(p,dt/2); p=pot(p,dt/2)
  if (i+1)%round(.5/dt)==0:
   maxE=max(maxE,abs(energy(p)-E0)/abs(E0)); maxN=max(maxN,abs(np.mean(obs(p)[0])-1))
 d,s=obs(p); Z=(p0[0]-p0[1])/np.sqrt(2); u=np.fft.fft2(Z.real); v=np.fft.fft2(Z.imag); sh=np.full_like(lam,T); np.divide(np.sinh(lam*T),lam,out=sh,where=abs(lam)>1e-14); pred=2*(np.cosh(lam*T)*u+A*sh*v); S=np.fft.fft2(s); rel=np.linalg.norm(S-pred)/np.linalg.norm(pred); P=abs(S)**2; P[0,0]=0; predP=abs(pred)**2; predP[0,0]=0
 mean=lambda power: np.sum(np.sqrt(q)*power)/np.sum(power)
 gpeak=np.unravel_index(np.argmax(growth),q.shape); band=growth>0; fraction=lambda mask: np.sum(P[mask])/np.sum(P)
 assert maxE<1e-4 and maxN<1e-9 and rel<.03,(maxE,maxN,rel)
 return dict(n=n,dt=dt,ell=ell,om=om,kind=kind,seed=seed,maxgrowth=float(growth.max()),kfast=float(np.sqrt(q[gpeak])),kmean=float(mean(P)),kpred=float(mean(predP)),unstable=float(fraction(band)),spin_rms=float(np.std(s)),density_rms=float(np.std(d)),linear_rel=float(rel),E=float(maxE),N=float(maxN))
if __name__=='__main__':
 for ell,om,kind in [(2,.15,'nonlocal'),(2,.7,'nonlocal'),(1,.15,'nonlocal'),(0,.15,'local'),(0,.15,'attract')]:
  for seed in [17,23,31]: print(run(96,.025,ell,om,kind,seed),flush=True)
 for n,dt in [(96,.0125),(192,.025)]: print(run(n,dt,2,.15,'nonlocal',17),flush=True)
 for seed in [17,23,31]: print(run(96,.025,2,.85,'nonlocal',seed),flush=True)
 from scipy.optimize import minimize_scalar
 for ell in [1,1.5,2,2.5,3]:
  f=lambda k:2.2/(1+ell**2*k*k)-1.8/(1+.25*k*k)+k*k/4
  a=minimize_scalar(f,bounds=(0,5),method='bounded');print(ell,a.x,-a.fun)
~~~

Manager handoff: U72 common-index obstruction is escaped by differential index, but U73 weak instability is conventional and its threshold depends on screening lengths. Do not classify spin pattern as a spiral or temporal threshold. No notification. Next distinct step: derive relative-phase/counterflow equations in this spin-dependent model, measure post-instability spin circulation and phase winding after nonlinear saturation with matched-growth local control and spatial/timestep refinement. If defects in spin imbalance are not component phase vortices, report separately; compare angular chirality and pitch only where resolved. Preserve previous evidence.
