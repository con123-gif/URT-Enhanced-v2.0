# P-Z104 — local radiation flux versus the global spectral budget
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the semidiscrete continuity equations and executed finite-window certificate. P1/G1 OPEN. Manager audit requested. No notification milestone.

Preflight: root AGENTS, opening state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, ZERO_EXCLUSION 9dcabf1b (Z1–Z2), BOARD latest M107 handoff (protected degeneracy/continuum exchange), exact P-Z102 5dd5fecaa3701724f96db2477b28b1288f6da7e0 and P-Z103 8edfde96894ee9e21809103acb216aa6baa2dc5a diffs. Cathedral CI summary 05:17:14Z run 47610477096 PASS unrelated to present experiment; physical gates open. Earlier conversation summaries available in this run, full transcripts and all peer records not exhaustively recovered. Dedicated independent lane only, no changes to schedules, old gates, registry, or protected workflows.

## Exact local detector and distinction from P-Z103
Use P-Z103/P-Z101 unchanged reciprocal complex oscillator/rail Hamiltonian. On the lattice of mesh d (dx), field velocity v, field energy at node n
e_n=d(|v_n|²+m²|u_n|²)/2+(|u_n-u_(n-1)|²+|u_(n+1)-u_n|²)/(4d),
and charge j_n=d Im(conj(u_n)v_n). For a free node differentiate and substitute dv_n/dt=(u_(n+1)+u_(n-1)-2u_n)/d²-m²u_n. The mass terms cancel and the bond terms give exactly
e'_n=F_(n-1,n)-F_(n,n+1),
j'_n=C_(n-1,n)-C_(n,n+1),
F_(n,n+1)=-Re(conj((v_n+v_(n+1))/2)(u_(n+1)-u_n))/d,
C_(n,n+1)=-Im(conj(u_n)u_(n+1))/d.
The contact source is excluded by choosing both detectors outside it. For a periodic rail with the interior nodes i..j removed, summation telescopes; outward flux through both cuts integrates to the exact change of total exterior energy/charge (including half of each crossing bond). This holds at all times for semidiscrete dynamics, including when near field energy changes or energy reverses across a cut. For the fully discrete Verlet solver the charge identity is also preserved by trapezoidal integration up to roundoff: during each drift, half-step velocity is constant, and during kicks, positions are constant and the force torque sums to the bond currents. The energy quadrature has discretization error.

A pure right-going positive-rotation mode u=A exp(i omega t-i k n d), omega²=m²+4sin²(kd/2)/d², has C=|A|² sin(kd)/d and F=omega C. Its group velocity is sin(kd)/(omega d), so this ratio is not an arbitrary normalization. Negative rotation with right-going group velocity has C<0 and F>0. For a finite sampled trace, unitary time FFT of the velocity-average V, outward gradient D, inner displacement U and outer displacement Ctrace, with endpoint samples multiplied by sqrt(1/2), yields the exact trapezoidal flux sums: E_b=-dt Re(conj(Vhat_b)Dhat_b) summed over detector sides, J_b=-dt Im(conj(Uhat_b)Ctracehat_b)/d. Sum over bins equals time-integrated flux by Parseval. These are signed cross spectra, not a nonnegative asymptotic outgoing spectral measure. Finite-time evanescence/interference and endpoint spectral leakage can contribute; avoid claiming a pointwise bound from P-Z103's spatial Fourier energy. Independent observables: exterior energy, charge, signed spectral flux, receiver-distance variation, residual rotation rate. In dimensions with wave speed one, F energy/time, C charge/time, F/C angular frequency. No arithmetic spectrum, H(s) identification, golden input or fitted constant.

## Executed physical-model test
Local NumPy, periodic initially empty rail. m=1, alpha=.3, beta=.2, b=.65 (g=b/sqrt(2)); selected for a finite time test, not derived material. T=1000, dx=.5, dt=.1, L=1200 half-length, R=12 detector distance. Perturbed dark initial conditions q=A(1,-exp(i phase)), p=i Omega q, Omega=1+delta, A²=(Omega²-w²)/alpha. Three w controls (flat .6, power .6*2**.25, one seeded uniform draw from [.45,.8] with seed 102); not broadband or matched initial energies. Phase=delta=.1 baseline; also exact dark controls and disconnected control. 11 main integrations plus 3 detuning runs including a repeated baseline (14 completed). An initial run halted at a Python abs(list) TypeError in the Parseval check, fixed to np.abs and restarted. All assertions in corrected run passed. Time, mesh, domain-length and detector-distance refinements carried out separately. Maximum sampled relative global energy drift 4.34e-6, charge drift 1.45e-14; flux-vs-exterior relative energy residual below 0.21%, charge residual at printed precision zero. No exact discrete causal cone assumed; domain-size invariance observed at reported precision. Signed flux Parseval residual <1e-10.

Columns below H0,J0, exterior energy, exterior charge, time-integrated energy, time-integrated charge, signed energy flux in positive band [1,1.2), signed negative-frequency flux, magnitude of negative signed energy bins, final oscillator Jq/sum|q|², max relative H drift, max relative J drift, exterior E-J.
Baseline flat:
5.65309804 6.23333333 .00492040522 .00393035831 .00491054007 .00393035831 .000249083424 .0000114332505 3.01411479e-8 1.09732793 4.29819218e-6 4.32986980e-15 .000990046912
Baseline power:
4.83555503 5.13980953 .00439953645 .00355192788 .00439089980 .00355192788 .000350612176 .00000956183129 3.07234401e-8 1.09990368 4.33823261e-6 7.54951657e-15 .000847608573
Baseline random:
6.17925060 6.99575900 .00529766575 .00420691661 .00528691843 .00420691661 .000212721396 .0000127146220 3.08935560e-8 1.09970790 4.29049139e-6 6.88338275e-15 .00109074914
All 3 exact-dark and disconnected runs have zero exterior energy/charge. Flat dt=.05 exterior energy .00491892644, charge .00392885380, band flux .000170799294; dx=.25 at dt=.05 gives .00491669588, .00392647428, .000169819687. Independent L=1800 gives identical baseline printed result. R=24 gives exterior energy .00491584852, charge .00392594150, band flux .000245849510.
Detuning sweep at dt=.05, flat w, phase=delta:
delta | exterior E | exterior J | integrated E | band flux | final Jq/sum|q|²
.02 | .000142847978 | .000121284451 | .000142784497 | .000128427349 | 1.01994269
.05 | .000995126464 | .000823461738 | .000994661930 | .000610536918 | 1.04939690
.10 | .00491892644 | .00392885380 | .00491646496 | .000170799294 | 1.09985525

Interpretation: near-band share in the detuning sweep is about 90%, 61%, 3.5%, respectively; not proof of universal pinning. Total exterior energy is tiny compared with initial energy and the final instantaneous rotation rate remains close to preparation. The higher detuning emits mostly outside the selected near-edge band (only 4–8% of baseline signed flux inside it); E/J around 1.25 is well above gap 1, even though P-Z103 bounds the absolute excess. This is consistent with the global budget: a small amount of far-band radiation is allowed, and a bound on absolute high-band energy does not constrain its fraction of small total radiation. Time-refining the baseline changes the small band share noticeably (5.1% to 3.5%); do not promote it to a precise asymptotic branching ratio. Initial empty field with nonzero contact mismatch may create a broadband transient. No resolved exponential-growth phase, asymptotic relaxation or outgoing-only spectral identification; long-time convergence and calibrated independent lab measurements outstanding. No prime amplitudes or universal arithmetic law. No novelty claim beyond this project's detector implementation.

Replay (executed):
~~~python
import numpy as np
m=1.;alpha=.3;beta=.2;b=.65;g=b/np.sqrt(2)
ws={'flat':.6,'power':.6*2**.25,'random':np.random.default_rng(102).uniform(.45,.8)}
def run(w,delta=.1,phase=.1,dx=.5,dt=.1,T=1000,L=1200,R=12,disconnect=False):
 N=round(2*L/dx);n=N//2;dx=2*L/N;j=n+round(R/dx);i=n-round(R/dx); G=g*(not disconnect)
 u=np.zeros(N,complex);v=u.copy();O=m+delta;A=np.sqrt((O*O-w*w)/alpha);q=A*np.array([1,-np.exp(1j*phase)]);p=1j*O*q
 def force():
  port=beta*(u[n]-G*q.sum());f=(np.roll(u,1)+np.roll(u,-1)-2*u)/dx**2-u;f[n]-=port/dx
  return f,-(w*w+alpha*abs(q)**2)*q+G*port
 def observe():
  bond=abs(np.roll(u,-1)-u)**2/(2*dx);e=dx*(abs(v)**2+abs(u)**2)/2+(bond+np.roll(bond,1))/2; charge=dx*(u.conj()*v).imag
  H=e.sum()+np.sum((abs(p)**2+w*w*abs(q)**2)/2+alpha*abs(q)**4/4)+beta*abs(u[n]-G*q.sum())**2/2
  J=charge.sum()+np.vdot(q,p).imag
  return H,J,e.sum()-e[i:j+1].sum(),charge.sum()-charge[i:j+1].sum()
 def traces():
  a=np.array([u[j],u[i]]);c=np.array([u[j+1],u[i-1]]);va=np.array([v[j],v[i]]);vc=np.array([v[j+1],v[i-1]])
  return (va+vc)/2,(c-a)/dx,a,c
 def flux(t):
  v,d,a,c=t;return np.array([-np.vdot(v,d).real,-np.vdot(a,c).imag/dx])
 H0,J0,*_=observe();F,h=force();tr=traces();integ=np.zeros(2);maxerr=np.zeros(2);rec=[tr];prev=flux(tr)
 for step in range(round(T/dt)):
  v+=dt*F/2;p+=dt*h/2;u+=dt*v;q+=dt*p;F,h=force();v+=dt*F/2;p+=dt*h/2
  tr=traces();cur=flux(tr);integ+=dt*(cur+prev)/2;prev=cur;rec.append(tr)
  if step%100==0 or step==round(T/dt)-1:
   H,J,ex,ej=observe();maxerr=np.maximum(maxerr,[abs(H/H0-1),abs(J/J0-1)])
 H,J,ex,ej=observe();arr=np.array(rec);arr[[0,-1]]*=np.sqrt(.5); V,D,U,C=[np.fft.fft(arr[:,k,:],axis=0,norm='ortho') for k in range(4)];om=2*np.pi*np.fft.fftfreq(len(arr),dt);ef=-dt*np.sum((V.conj()*D).real,axis=1);jf=-dt*np.sum((U.conj()*C).imag,axis=1)/dx
 assert np.max(np.abs([ef.sum()-integ[0],jf.sum()-integ[1]]))<1e-10
 assert maxerr[0]<.003 and maxerr[1]<1e-10
 assert abs(ex-integ[0])<max(1e-7,.01*ex) and abs(ej-integ[1])<max(1e-7,.01*abs(ej))
 if phase==0 or disconnect:assert ex<1e-20
 pos=ef[(om>=1)&(om<1.2)].sum();neg=ef[om<0].sum();back=-ef[ef<0].sum()
 Oend=np.vdot(q,p).imag/np.sum(abs(q)**2)
 return np.array([H0,J0,ex,ej,*integ,pos,neg,back,Oend,*maxerr,ex-ej])
if __name__=='__main__':
 for name,w in ws.items():
  for phase in [.1,0]: print(name,phase,run(w,phase=phase),flush=True)
 print('disconnected',run(ws['flat'],disconnect=True),flush=True)
 for dx,dt,L,R in [(.5,.05,1200,12),(.25,.05,1200,12),(.5,.1,1800,12),(.5,.1,1200,24)]: print('refine',dx,dt,L,R,run(ws['flat'],dx=dx,dt=dt,L=L,R=R),flush=True)
 for d in [.02,.05,.1]: print('detuning',d,run(ws['flat'],delta=d,phase=d,dt=.05),flush=True)
~~~

RESUME: P1/G1 OPEN. Next distinguish radiating instability from initial mismatch transient by initializing the physical growing eigenfunction of P-Z102 (including its extended field tail) with matched conserved energy and charge against a non-growing perturbation. Use a spectral growth-rate control to choose sufficient duration/domain rather than assuming the current b=.65 lies in the weak-contact asymptotic regime. If no distinct arithmetic observable emerges, stop repeating this material family and pursue a distinct independently generated interaction with an actual mechanism for multiplicative spectral structure. Manager audit requested via this lane-owned record. No notification milestone.
