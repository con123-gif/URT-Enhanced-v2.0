# P-Z103 — radiation energy/charge spectrum constrains, but does not select, gap locking

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conditional endpoint constraint and executed free-wave certificate; P1/G1 OPEN. Manager audit requested via this owned file. No notification milestone.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (opening relevant sections), ZERO_EXCLUSION 9dcabf1b, BOARD latest M105 handoff (independent protected degeneracy and continuum exchange), P-Z101 exact commit 15d544bb9a89b2dfeda700987d98bd0ea319c36e and P-Z102 exact commit 5dd5fecaa3701724f96db2477b28b1288f6da7e0 read. Latest unrelated Cathedral CI 47601002185 03:20:35Z PASS, all physical gates open. Full historical discussions and auxiliary specialist files not exhaustively retrieved. No previous files, schedules, workflows, gates or registry changed; separate lane per user directive.

## Exact prediction for a radiation trajectory, conditional on asymptotic dark remnant

Use P-Z101 identical nonlinear resonators, w<m, alpha>0, co-located reciprocal square contact, complex two-polarization Klein-Gordon rail with speed one and mass gap m. H and J are the conserved lab-frame energy and rotational charge of that Hamiltonian. P-Z102 gives a genuine bright sideband instability in a restricted soft-contact regime; it does not determine the nonlinear final state. Suppose a positive-charge dark orbit at Omega0>m loses charge into a free outgoing field and eventually leaves another dark rotating orbit at w<=Omega_f<Omega0, with no residual contact energy or other localized excitations. Exactly unperturbed dark data do not radiate; the budget below is for an idealized vanishing-seed perturbation limit. For finite perturbations use the measured initial H,J instead. No existence of such a trajectory or convergence is assumed or inferred.

For an identical pair with q1=-q2=A exp(i Omega t), A²=(Omega²-w²)/alpha, energy and charge are
J(Omega)=2 Omega(Omega²-w²)/alpha,
E(Omega)=(3 Omega^4-2w² Omega²-w^4)/(2alpha).
J'(Omega)>0 on [w,infinity); dE/dJ=Omega. Therefore radiation must carry Delta J=J(Omega0)-J(Omega_f)>0 and Delta E=E(Omega0)-E(Omega_f). The exact mean energy per net charge is
R(Omega_f)=(Omega0+Omega_f)[3(Omega0²+Omega_f²)-2w²]/[4(Omega0²+Omega0 Omega_f+Omega_f²-w²)].
Equivalently it is the average of Omega weighted by J'(Omega) over [Omega_f,Omega0]. It is strictly increasing in Omega_f and lies strictly between Omega_f and Omega0. This follows by differentiating the weighted average: R'=J'(Omega_f)(R-Omega_f)/(J(Omega0)-J(Omega_f))>0. Thus reaching the gap requires specifically R(m), not simply the continuum condition Delta E/Delta J>=m. In the small excess d=Omega0-m limit R(m)=m+d/2+O(d²) at fixed w<m by Taylor expansion of J'. A measured ratio higher than R(m) permits only an above-gap dark remnant; a lower ratio permits only a subgap dark remnant, provided it lies in the attainable interval (R(w),Omega0). Equalities at Omega_f=w correspond to zero-amplitude remnant, not a rotating state. A ratio >=Omega0 excludes any nonzero charge loss to a lower-frequency dark remnant with the stated initial budgets.

Free field Fourier decomposition: for u=sum/integral of a_+(k) exp(i omega_k t+ikx) + a_-(k) exp(-i omega_k t+ikx), omega_k=sqrt(m²+k²), Parseval yields E_rad=int omega_k²(|a_+|²+|a_-|²)dk, J_rad=int omega_k(|a_+|²-|a_-|²)dk with unitary convention. Cross terms cancel in both expressions. Consequently E_rad>=m |J_rad|, strict for nonzero finite-energy packets on the infinite rail (the k=0 set has measure zero). If all radiation is positive charge, R is precisely its charge-weighted angular frequency. Even with mixed polarization, a lower spectral bound omega_min yields E_rad>=omega_min |J_rad|. Units: H/J is angular frequency in the reference rate units of P-Z101; compare to independently measured continuum gap, not a dimensionless arithmetic constant.

Exact lower limit: let B=(m²-w²)²/(2alpha). Then F(Omega)=E(Omega)-m J(Omega)+B=(Omega-m)²[Omega²-w²+(Omega+m)²/2]/alpha. Necessarily F(Omega_f)<F(Omega0) for nonzero escaping radiation. On [w,m], F decreases strictly from B to zero since F'=(Omega-m)J'. If F(Omega0)<B, unique mirror frequency Omega_- in (w,m) has F(Omega_-)=F(Omega0), and every allowed remnant satisfies Omega_f>Omega_-. For small d, Omega_-=m-d+O(d²). Complete discharge is forbidden if F(Omega0)<=B, assuming nonzero finite-energy free radiation. If F(Omega0)>B, conservation alone does not prohibit full discharge. These are necessary endpoint conditions, not a nonlinear stability or scattering-completeness theorem.

Physical discriminator: calibrate w, alpha, gap and initial H,J, seed bright perturbation, measure outgoing polarization-resolved energy and rotational charge flux through both receivers until separated; compare their integrated ratio against R(m) and the measured remnant rotation. A frequency-only spectrum lacking polarization does not determine charge. If another localized mode survives or initial H,J are altered, use its measured budget rather than the simple secant formula. No predicted universal gap locking from conservation alone; a dynamical spectral selection mechanism would have to deliver the special ratio R(m). The numerical controls below prescribe free radiation spectra, not dynamically generated emission from the contact. No inference from these about spontaneous endpoint selection.

## Executed certificate

Local container NumPy/SciPy; exact Fourier propagation of free positive-charge waves on periodic rail length 1024, N=16384. Nine spectra (three fixed wave-number bands times flat, generic power-law and seeded random charge weights), three times 0,25,100 = 27 propagation snapshots. Real-space energy, charge and integrated signed current checked independently by FFT reconstruction; maximum absolute energy/charge discrepancy 1.3322676295501878e-15 for unit charge and max error in integrated current/E versus charge-weighted k/mean omega 6.661338147750939e-16. This is a periodic free-wave control, not an open-boundary nonlinear emission experiment, and no localized receiver flux time integral was measured. Periodic spectra approximate continuous packets only under a separate large-box argument not executed here. No arithmetic frequencies used.

At m=1, alpha=.3, Omega0=1.2, three identical-pair materials w=.6,.6*2^.25,.51 (last a selected non-special control, not a random material draw), 27 endpoint budget tests: 18 roots and 9 excluded high-band cases. All assertions passed. R(m) range 1.10650907..1.10702677. Low-band .25<=|k|<=.45 gives mean ratio 1.05920255..1.06244557 and allowed endpoint frequencies .87977926.. .89240702. Middle band .48<=|k|<=.63 gives ratio 1.14364787..1.14444696 and endpoint 1.08267830..1.08474586. High band .8<=|k|<=1 gives mean ratio 1.34388500..1.34529606, above Omega0, excludes all such lower-frequency dark endpoints. For w=.6 mirror lower bound .7026261343; w=.51 bound .7092878915; w=.7135242690 full loss not prohibited by continuum gap inequality. All roots matched both E and J ledger after scaling the unit-charge free spectrum to the required loss. Parameters, bands, and spectra were investigator-selected; no autonomous contact integration, no laboratory, independent CI, nonlinear asymptotic convergence, resolution or box-size refinement, or arithmetic spectrum. This is model-specific and not a new fundamental law or decisive broad falsification.

Executed replay:
~~~python
import numpy as np
from scipy.optimize import brentq
m=1.;alpha=.3; O0=1.2; L=1024.;N=16384; dx=L/N
k=2*np.pi*np.fft.fftfreq(N,dx); omega=np.sqrt(m*m+k*k)
x=dx*np.arange(N); rng=np.random.default_rng(103)
J=lambda O,w:2*O*(O*O-w*w)/alpha
E=lambda O,w:(3*O**4-2*w*w*O*O-w**4)/(2*alpha)
R=lambda O,w: (O0+O)*(3*(O0*O0+O*O)-2*w*w)/(4*(O0*O0+O0*O+O*O-w*w))
rows=[];maxerr=0;maxvel=0
for lo,hi in [(.25,.45),(.48,.63),(.8,1.)]:
 ids=np.flatnonzero((k<=-lo)&(k>=-hi)); om=omega[ids]; z=-k[ids]
 weights={'flat':np.ones(len(ids)), 'power':z**(-.5), 'random':rng.uniform(.5,1.5,len(ids))}
 for name,W in weights.items():
  W=W/W.sum(); mean=W@om; vel=W@z/mean
  c=np.zeros(N,complex);c[ids]=np.sqrt(W/om/L)*np.exp(-1j*k[ids]*L/4)
  for t in [0.,25.,100.]:
   a=c*np.exp(1j*omega*t);u=N*np.fft.ifft(a);v=N*np.fft.ifft(1j*omega*a);ux=N*np.fft.ifft(1j*k*a)
   Jp=dx*np.imag(np.vdot(u,v));Ep=.5*dx*(np.vdot(v,v).real+np.vdot(ux,ux).real+m*m*np.vdot(u,u).real)
   flux=-dx*np.real(np.vdot(v,ux));maxerr=max(maxerr,abs(Jp-1),abs(Ep-mean));maxvel=max(maxvel,abs(flux/Ep-vel));assert abs(Jp-1)<1e-12 and abs(Ep-mean)<1e-12 and abs(flux/Ep-vel)<1e-12
  for w in [.6,.6*2**.25,.51]:
   rg=R(m,w);rmin=R(w,w);assert abs(R(O0,w)-O0)<1e-12
   if rmin<mean<O0:
    Of=brentq(lambda O:R(O,w)-mean,w,O0,xtol=1e-14);dJ=J(O0,w)-J(Of,w);dE=E(O0,w)-E(Of,w)
    assert dJ>0 and abs(dE-mean*dJ)<1e-11 and np.sign(Of-m)==np.sign(mean-rg)
    rows.append((lo,hi,name,w,mean,rg,Of,dJ/J(O0,w)))
   else:
    assert mean>O0 or mean<rmin;rows.append((lo,hi,name,w,mean,rg,None,None))
print('max packet energy/charge error',maxerr,'max integrated flux velocity error',maxvel)
for r in rows: print(r)
for w in [.6,.6*2**.25,.51]:
 F=lambda O: (O-m)**2*(O*O-w*w+(O+m)**2/2)/alpha
 assert abs(F(O0)-(E(O0,w)-m*J(O0,w)+(m*m-w*w)**2/(2*alpha)))<1e-12
 if F(O0)<F(w):
  low=brentq(lambda O:F(O)-F(O0),w,m);assert abs(R(low,w)-m)<1e-12
  print('mirror bound',w,low,'gap required radiation ratio',R(m,w))
 else: print('full loss kinematically possible or edge limit',w)
~~~

RESUME: P1/G1 OPEN. P-Z103 identifies the required outgoing charge-weighted spectral ratio for a gap endpoint, independently of the coupling strength, but does not derive the emitted spectrum. Next use P-Z102 physical growing root eigenvectors to compute the two outgoing sideband charge and energy currents, then compare their ratio to instantaneous dark orbit frequency and P-Z103 endpoint constraint. Need controlled wave-packet or memory-boundary dynamics before claiming autonomous frequency selection. Do not repeat prescribed-spectrum controls alone. Manager audit requested.
