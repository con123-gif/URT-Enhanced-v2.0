# X47 — 2026-12-03 — independent counterflow force readout and marginal-mode calibration

Manager handoff, Research Synthesis / Exposition lane. Latest BOARD P-M43 blob 2ab28b6e, root AGENTS 8db0201d, continuity 61459cfd, EXPOSITION and X46 commit 3e33147c checked, CERTIFICATION C49 blob 1b8a4aa7, OBLIGATIONS I42 8adfc57f and CONE_ENERGY 66f5f61a checked in relevant portions. Full historical auxiliary files and separate Cathedral queue not exhaustively recovered. M43 remains provisional pending its assigned independent certification; no competing manager or repeat nonlinear GP sweep. Known counterflow physics and momentum exchange: Ishino, Tsubota, Takeuchi, Phys Rev A 83 063602 (3 June 2011), https://doi.org/10.1103/PhysRevA.83.063602 (publisher abstract checked); no literature priority claim.

## Physical hypothesis and falsifiable observable

Apparent isolated modes near a counterflow instability edge may be caused by calibration uncertainty, not selective arithmetic dynamics. Measure velocity and both acoustic speeds independently, then measure density phase quadrature and mechanical species momentum. Use M43 units, equal masses, uniform periodic densities, opposite flow velocities +v and -v, g>h>=0 and B=g+k²/4. At rest, squared acoustic speeds c_+²=g+h and c_-²=g-h. At k>0, true instability iff
v²-c_+² < k²/4 < v²-c_-².
No restriction to prime indices. If known calibration intervals are v in [v_l,v_u], c_± in [c_±,l,c_±,u] (all nonnegative), sufficient robust membership requires both v_l²-c_-,u²>k²/4 and v_u²-c_+,l²<k²/4. Sufficient robust exclusion requires k²/4<=v_l²-c_+,u² or k²/4>=v_u²-c_-,l². Otherwise do not assign the mode without additional measurement. These are conservative interval rules and not Gaussian confidence claims. First-order boundary uncertainty for independent speed errors is sqrt[(2v sigma_v)^2+(2c_± sigma_c±)^2]; the two boundaries are correlated via shared flow calibration. Calibrate k=2pi j/L and L separately (treated exact here). At h=0 the coupling is exactly zero; noisy independent estimates of c± can falsely imply nonzero h, so measure cross response separately.

For a real density perturbation n_s=1+d_s exp(ikx)+conj(d_s) exp(-ikx), and pure growing eigenmode with time factor exp(Gamma t), eliminating phase from M43 equations gives
d2/d1 = [v²-B-Gamma²/k² - 2i Gamma v/k]/h.
For unstable k, h>0, Gamma>0, the determinant identity gives modulus one, and continuity gives theta1=(Gamma+ikv)d1/k². Thus a density-only force measurement at positive k gives the exact Fourier identity
F1/L = -h mean(n1 partial_x n2) = 2 h k Im(conj(d1)d2) = -4 Gamma v |d1|²
for the pure growing mode; sum the first Fourier expression over all positive k for general real densities. Species 2 has the opposite force. The pure-mode relation predicts negative momentum transfer for v>0 without imposing any phase control during evolution; random phase preparations alone need not have this sign. Reversing both flows reverses the sign for the associated growing eigenmode. The phase-gradient momentum correction is mean(delta n1 partial_x theta1)=-2v |d1|²; the background v Q1 is constant and must be retained for absolute momentum. Therefore the predicted impulse per L between endpoints is -2v(|d1(T)|²-|d1(0)|²) at leading quadratic order in perturbations. These are linear-mode predictions for force (quadratic readout), not exact nonlinear GP solutions. General Fourier force is exact for smooth periodic densities; the single-mode relation and endpoint momentum formula require the pure growing mode and negligible nonlinear corrections. A stable real-frequency single eigenmode has real density ratio and zero mean cross-force; general multimode mixtures can exhibit transient cross-force. A nonzero instantaneous force alone does not identify the growing branch. Do not equate density interference with zeta amplitudes.

Experimentally calibrate c± by weak acoustic waves at zero background flow, Doppler or phase gradient v separately, and h via species-selective density response. Use time-resolved species densities to estimate the imaginary cross spectrum; independently estimate the total mechanical momentum via phase and density (or time-of-flight) at endpoints. Resolve k and its harmonics, track baseline charge and possible winding changes, compare force integral with momentum change, and examine growth independently. Restore momentum per L unit n0 hbar/ell and force per L unit n0 hbar/(ell t0), t0=M ell²/hbar. Absolute total momentum unit n0 hbar. Density-only force avoids differentiating raw noisy data in space, but requires relative species image registration and a calibrated coupling. Point-spread transfer functions, correlated imaging noise, time integration and spatial registration errors must be characterized separately.

## Executed measurement-design simulation

Local Python/NumPy, OPENBLAS_NUM_THREADS=1; synthetic analytic linear-mode images, no new GP simulation. Eleven material/flow cases (native, r=3 and r=4 curvature-matched power-law controls, subcritical, disconnected, six seeded random configurations). 20,000 independent Gaussian calibration trials per case (220,000 total), relative speed sigma=.005 for each of v,c+,c-; exact k. No assumed arithmetic selection. Native j9 is near the band edge, Gamma=.01039952 and v²-g-k²/4=.24921875 versus h=.25. Native calibration selects j9 only 51.78% of trials, with 51.775% correct full band classification. Matched r=3/4 full-band classification 52.115% and 52.035%. The true uncoupled band is empty but 10.655% of calibration trials report a spurious band (j12 selected 10.66%). Random material full-band classification 92.67%,100%,55.30%,98.805%,52.09%,99.77%. Subcritical 100%. These are simulated error probabilities for the chosen Gaussian model, not experimentally estimated confidence.

Fifty pure growing mode instances across cases; each has 64 independent repetitions of 129 time samples and 256 spatial pixels with additive independent Gaussian density/phase pixel noise sigma=.001 in dimensionless units, amplitude .005, T=4. All exact force and impulse assertions passed (trapezoidal integration relative tolerance 2e-4; no noisy acceptance threshold). Maximum exact spatial force discrepancy 1.6534083e-18. 3200 noisy reconstructions: median relative impulse error .077789% for time-integrated density cross spectrum versus 1.142349% for separate noisy endpoint density-phase momentum reconstruction; 95th percentile .810219% versus 13.206467%. Maximum absolute impulse errors 7.7357725e-7 and 1.2020185e-5 in dimensionless momentum per L. Comparison is conditional on the selected time sampling and independent noise; force integrates many more samples, not a matched measurement-resource comparison. h and k exact in this readout calculation; the calibration Monte Carlo is separate, not folded into the impulse errors. A 10,000 random-phase static-pattern null produces either sign (49.7% positive), RMS force 1.3297466e-5, without any growing-mode dynamics; static externally prepared patterns are an instantaneous diagnostic control, not a stationary solution of the coupled Hamiltonian. No quantum measurement, actual laboratory result or new fundamental physical law.

Reproduction (exact executed script; NumPy emitted a nonfatal trapz deprecation warning):
~~~python
import numpy as np
rng=np.random.default_rng(4703)
L=16*np.pi
# Exact linear M43 prediction; no additional GP propagation.
configs=[('native',.7,.25,9,2),('power3',.7,.25,9,3),('power4',.7,.25,9,4),('subcritical',.7,.25,4,2),('uncoupled',.7,0.,9,2)]
for i in range(6):
 g=rng.uniform(.5,1);h=g*rng.uniform(.15,.55);m=int(rng.integers(5,12));configs.append((f'random{i}',g,h,m,2))
j=np.arange(1,25);k=j/8;N=256;x=np.arange(N)*2*np.pi/N;T=4.;time=np.linspace(0,T,129);noise=.001;A0=.005
max_identity=max_force=max_phase=0.;rows=[];exact_count=0;mc_rows=[]
for label,g,h,m,r in configs:
 v=m/8;B=g+k*k/4;w2=k*k*(B+v*v-np.sqrt(4*B*v*v+h*h));idx=np.where((h>0)&(abs(v*v-B)<h))[0]
 assert np.array_equal(np.where(w2< -1e-12)[0],idx)
 # Independent Gaussian relative errors on the three calibration readouts; no noise on k.
 cp=np.sqrt(g+h);cm=np.sqrt(g-h);s=.005;draw=rng.normal(size=(20000,3));vv=v*(1+s*draw[:,0]);pp=cp*(1+s*draw[:,1]);mm=cm*(1+s*draw[:,2]);
 selected=(vv[:,None]**2-pp[:,None]**2<k*k/4)&(k*k/4<vv[:,None]**2-mm[:,None]**2)&(pp[:,None]>mm[:,None]);probs=selected.mean(axis=0)
 mc_rows.append((label,(j[idx]).tolist(),[(int(j[i]),round(float(probs[i]),4)) for i in np.where((probs>.01)&(probs<.99))[0]],float(np.mean(np.all(selected==np.isin(np.arange(len(j)),idx),axis=1)))))
 for i in idx:
  q=k[i];G=np.sqrt(-w2[i]);ratio=(v*v-B[i]-G*G/(q*q)-2j*G*v/q)/h
  assert abs(abs(ratio)-1)<1e-12
  # Pure growing mode, with common random spatial phase; small amplitude.
  d1=A0*np.exp(G*time+1j*rng.uniform(0,2*np.pi));d2=ratio*d1
  th1=(G+1j*q*v)/(q*q)*d1;th2=(G-1j*q*v)/(q*q)*d2
  n1=1+2*np.real(d1[:,None]*np.exp(1j*j[i]*x));n2=1+2*np.real(d2[:,None]*np.exp(1j*j[i]*x));grad2=2*np.real(1j*q*d2[:,None]*np.exp(1j*j[i]*x));F=-h*np.mean(n1*grad2,axis=1);pred=-4*G*v*abs(d1)**2
  exact_count+=1;max_identity=max(max_identity,float(np.max(abs(F-pred))))
  assert np.max(abs(F-pred))<1e-12
  # Independently measure endpoint phase fields; no phase gradient of raw noisy pixels.
  phase1=2*np.real(th1[:,None]*np.exp(1j*j[i]*x));phase2=2*np.real(th2[:,None]*np.exp(1j*j[i]*x));
  dp=-2*v*(abs(d1[-1])**2-abs(d1[0])**2)
  np.testing.assert_allclose(np.trapz(F,time),dp,rtol=2e-4,atol=1e-12)
  # 64 independent detector repetitions, coefficient extraction by Fourier projection.
  E=np.exp(-1j*j[i]*x)/N
  for trial in range(64):
   a=(n1+rng.normal(0,noise,n1.shape))@E;b=(n2+rng.normal(0,noise,n2.shape))@E
   f=2*h*q*np.imag(a.conj()*b);imp=np.trapz(f,time)
   # Independent phase and density at endpoints (a separate noisy image).
   aend=(n1[[0,-1]]+rng.normal(0,noise,(2,N)))@E
   tend=(phase1[[0,-1]]+rng.normal(0,noise,(2,N)))@E
   pend=2*np.real(aend.conj()*1j*q*tend);pd=pend[1]-pend[0]
   rows.append((label,int(j[i]),G,dp,imp,pd))
# Random-phase null: two static externally prepared density patterns. Nonzero force at instant does NOT certify eigenmode or exponential growth.
q=1.5;h=.25;v=9/8;ph=rng.uniform(0,2*np.pi,10000);f=2*h*q*A0*A0*np.sin(ph);assert np.max(abs(f))<=2*h*q*A0*A0
arr=np.array([z[2:] for z in rows]);dp=arr[:,1];err=arr[:,2:]-dp[:,None];norm=2*(9/8)*A0*A0
print('MC',mc_rows)
print('modes',exact_count,'trials',len(rows),'max identity',max_identity,'median relative errors',np.median(abs(err/dp[:,None]),axis=0),'95pct relative errors',np.quantile(abs(err/dp[:,None]),.95,axis=0),'max absolute',np.max(abs(err),axis=0))
print('native j9',[z for z in rows if z[0]=='native' and z[1]==9][:1]);print('null RMS force',np.sqrt(np.mean(f*f)), 'positive fraction',np.mean(f>0))
~~~

Manager handoff: distinguish independent sound/flow calibration from fitted instability edges; verify both the signed density quadrature and mechanical impulse, and never count ambiguous edge modes as arithmetic selection. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped measurement identities and synthetic noise model; M43 independent certification and CI not checked, lab validity open. Investigator-selected noise, grid, control speeds and durations are not derived constants. No evidence of prime-specific physical dynamics or decisive broad falsification, no notification warranted. RESUME HERE: no further counterflow parameter sweeps; await distinct manager nonlinear discrete-selection model, focus on independently observable selection and conservation. Prior results, specialist schedules and protected files unchanged.
