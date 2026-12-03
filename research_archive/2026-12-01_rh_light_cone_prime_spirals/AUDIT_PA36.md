# PA36 — 2026-12-03 — independent M36 audit: native self-gravity versus frozen dipole response

Internal manager handoff; no routine notification. Root AGENTS 8db0201d; continuity 61459cfd; research state ea4e4f49; protocol ca67d897; research log 2d220dbe; BOARD M36, AUDIT e667c91f, PA35, OBLIGATIONS 68c3cf3e, MANUSCRIPT 35403dd0 read. Recovered M36 dated conversation summary (06:20 UTC), M35 and M33; no retrieved earlier dedicated self-gravity dipole comparison. General translation/force conservation previously appears in lattice and rotor models. Historical transcripts and auxiliary files not exhaustively recovered. Literature: Zagorac et al., Phys Rev D 105 103506 (2022), DOI 10.1103/PhysRevD.105.103506, https://arxiv.org/abs/2109.01920, abstract checked: frozen SP eigenbasis is used as approximation, with time-dependent potential correction. Do not attribute a claim of exact frozen modes to that work. Galilean/Ehrenfest identities are established physics; no literature-priority claim.

## M36 independent analytic audit — AGREE, scoped

For dimensionless i psi_t = -Delta psi/2 + V psi, V=-K_s*rho, K_s=|x|^-s in 3D, rho=|psi|², substituting psi_lambda=lambda^a psi(lambda x,lambda² t) yields V_lambda=lambda^(2a-3+s) V(lambda x,lambda² t). Matching kinetic term sets a=(5-s)/2. Q exponent 2-s, energy exponent 4-s, rms radius exponent -1. This is comparison of different conserved-charge preparations, not changing Q in a single trajectory. Fixed-Q rescaling has H(b)=b² T+b^s W, derivative 2T+sW and stationary second derivative 2(2-s)T. The second derivative is only a constrained one-direction test. Using continuity, I'=2 int x dot j; differentiating j, integrating kinetic term by parts gives I''=4T-2 int rho x dot grad V. Pair symmetrization gives int rho x dot grad V=-sW. Thus I''=4T+2sW. Smooth finite-variance localized states and suitable decay required. The physical units Q0=hbar²/(G m³ ell), E0=hbar²/(m ell²), t0=hbar/E0 follow from Poisson and kinetic scaling. M36 units and scaling accepted. M36 code inspected: radial measure, DST Dirichlet kinetic, trapezoidal double integration and initial phase derivative consistent. Finite-box boundary and spatial quadrature are not scale-covariant exactly; no independent replay of its radial trajectories, no rigorous error enclosure or relativistic claim. No absolute scale selection or specific arithmetic emerges from this theorem.

## Independent physical discriminator: spurious restoring stiffness from frozen potential

In the same autonomous 3D reciprocal wave theory, define Q=int rho, P=Im int psi* grad psi, X=int x rho/Q, in the dimensionless units above. Under sufficiently smooth localization, Xdot=P/Q, Pdot=-int rho grad V=0 because grad K is odd under interchange of the two coordinates. This holds for any even translation-invariant interaction kernel for which the operations exist, not just Newton gravity, and for arbitrary internal evolution. Uniform external force f(t), with potential -f(t) dot x, instead gives Xddot=f(t). In physical units, acceleration F/m for force per constituent F. No internal dipole restoring force. An initial uniform phase boost v yields X(t)=X(0)+[P(0)/Q+v]t. Explicitly psi_v(x,t)=exp(i[v dot x-|v|²t/2]) psi(x-vt,t). Internal profile is merely translated. Energy change for the boost is v dot P + Q|v|²/2. For real stationary localized f0, differentiation of its stationary equation yields L_plus partial_j f0=0, where L_minus=-Delta/2+V0-mu, L_plus eta=L_minus eta-2 f0[K*(f0 eta)]. Thus the exact translation zero direction is lost if the induced potential is omitted. No claim about other internal eigenfrequencies.

Frozen V0=-K*rho0 changes the physics: for density displaced by d, instantaneous total force F_i(d)=-int rho0(x-d) partial_i V0(x) dx. At d=0 zero; derivative -S_ij where
S_ij=int rho0 partial_ij V0.
For attractive Riesz kernels K_s=|x|^-s, 0<s<2, with Fourier convention hat f(k)=int exp(-ikx) f(x) dx, Parseval yields
S_ij=(2pi)^-3 int hat K_s(k) k_i k_j |hat rho0(k)|² dk.
The Fourier coefficient is strictly positive for k !=0, proportional to |k|^(s-3); hence S positive definite for nonzero smooth localized positive density (hat rho0(0)=Q>0 and continuity). Frozen acceleration to first order is -S d/Q. This is instantaneous stiffness, NOT an exact mode frequency. For Newtonian potential Delta V0=4pi rho0, trace S=4pi int rho0². If rho0 spherical, S=(4pi/3 int rho0²) identity, so apparent isotropic frozen stiffness per unit mass is 4pi/(3Q) int rho0². Restore physical units: trace of acceleration stiffness =4pi G int rho_mass²/M; spherical value one third. Both are inverse-time-squared. Native freely translating body has zero restoring stiffness for identical initial density. An independent uniform acceleration measurement tests self-consistency, not spectral peak fitting. This rules out interpreting frozen dipole restoring response as autonomous self-gravitational normal-mode physics; it does NOT exclude internal breathing, tidal modes, multi-body relative dipoles or an arithmetic structure in those modes.

## Executed numerical certificate

3D periodic FFT surrogate with L=24, zero Fourier mode removed (neutralizing uniform background), N=48 and dt=.02, gravitational kernel -4pi/k²; controls use -4pi|k|^(s-3), not claimed exact infinite-space normalization. Localized anisotropic Gaussian preparations plus independently seeded randomized widths; no stationary ground state assumption. Two preparations per exponent .75,1,1.25. Periodic boost v=2pi/L; compare native recomputed density potential to externally held initial V. Total norm 1; integrate t=1.2. Native energy includes half potential expectation, frozen full expectation. Check stiffness by independent shifted-density finite difference and reciprocal-force cancellation. Periodic trace subtracts Q²/L³ from int rho². Nyquist derivative zero convention used for force; trace uses full kinetic k². For x moment, periodic wrapping is an approximation to whole-space measurement, justified numerically by tiny edge density, not a rigorous bound. A repeat and a simultaneous resolution/time refinement in Newtonian case give eight paired runs (16 evolutions) and eight force comparisons, four Poisson trace checks (two seeds, one repeat, one refinement). All assertions passed in local container. Maximum relative stiffness finite difference error 6.280649e-6, native instantaneous force 1.388e-17, native COM deviation 3.400e-10, frozen lag at t=1.2 ranges .006063634 to .009063106, max energy drift 1.802e-6, edge norm fraction 1.796e-14; all norm errors below 1e-10. Refinement of Newtonian seed0 COM endpoint difference 1.351e-10 native and 1.6644e-6 frozen. For Newtonian seed0 initial stiffness .1293997542, frozen lag .00873901036 vs refined .00874067486. No fitted arithmetic constants, no prime or zeta input. Grid, preparations, time interval, boost and tolerances investigator chosen. No independent CI or laboratory result.

Exact executed script:
~~~python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.fft import fftn,ifftn,fftfreq
rng=np.random.default_rng(361203)
def run(s,seed,N=48,dt=.02):
 L=24.;dx=L/N;dv=dx**3;x=(np.arange(N)-N//2)*dx
 X=np.meshgrid(x,x,x,indexing='ij',sparse=True)
 k=2*np.pi*fftfreq(N,dx);K=np.meshgrid(k,k,k,indexing='ij',sparse=True);k2=sum(a*a for a in K);F=np.zeros_like(k2);np.power(k2,(s-3)/2,where=k2>0,out=F);F*=-4*np.pi
 widths=np.array([1.1,1.4,1.7]) if seed==0 else np.random.default_rng(seed).uniform(.95,1.7,3)
 u=np.exp(-sum((a/w)**2 for a,w in zip(X,widths))/2).astype(complex);u/=np.sqrt(dv*np.sum(abs(u)**2))
 rho=abs(u)**2;rh=fftn(rho);V=ifftn(F*rh).real
 kk=k.copy();kk[N//2]=0;Kx=kk[:,None,None];g=ifftn(1j*Kx*F*rh).real
 stiff=-dv*np.sum(abs(rh)**2*F*Kx**2)/N**3
 eps=.005;dplus=ifftn(rh*np.exp(-1j*Kx*eps)).real;dminus=ifftn(rh*np.exp(1j*Kx*eps)).real
 af=-dv*np.sum((dplus-dminus)*g)/(2*eps);an=-dv*np.sum(dplus*ifftn(1j*Kx*F*fftn(dplus)).real)
 assert stiff>0 and abs(af+stiff)/stiff<3e-5 and abs(an)<1e-12
 if s==1:
  trace=-dv*np.sum(abs(rh)**2*F*k2)/N**3;assert abs(trace-4*np.pi*(dv*np.sum(rho*rho)-1/L**3))<1e-12
 v=2*np.pi/L;phase=np.exp(-.5j*k2*dt);t=np.arange(round(1.2/dt)+1)*dt
 edge=np.broadcast_to(abs(X[0])>L/2-2,(N,N,N)) | np.broadcast_to(abs(X[1])>L/2-2,(N,N,N)) | np.broadcast_to(abs(X[2])>L/2-2,(N,N,N))
 def pot(a):return ifftn(F*fftn(abs(a)**2)).real
 def sim(frozen):
  a=u*np.exp(1j*v*X[0]);rows=[]
  for j in range(len(t)):
   den=abs(a)**2;ah=fftn(a);p=V if frozen else pot(a)
   en=.5*dv*np.sum(k2*abs(ah)**2)/N**3+dv*np.sum(den*p)*(1 if frozen else .5)
   rows.append([dv*np.sum(den*X[0]),dv*np.sum(den),en,dv*np.sum(den[edge])])
   if j==len(t)-1:break
   a*=np.exp(-.5j*dt*p);a=ifftn(phase*fftn(a));a*=np.exp(-.5j*dt*(V if frozen else pot(a)))
  rows=np.array(rows);assert np.max(abs(rows[:,1]-1))<1e-10;assert np.max(abs(rows[:,2]-rows[0,2]))<1e-5;assert max(rows[:,3])<1e-6
  return rows
 a=sim(False);b=sim(True);err=max(abs(a[:,0]-v*t));lag=a[-1,0]-b[-1,0];assert err<5e-6 and lag>1e-3,(err,lag)
 print(s,seed,N,dt,'stiff',stiff,'force error',abs(af+stiff)/stiff,'native force',an,'native COM error',err,'frozen lag',lag,'energy drift',max(np.max(abs(z[:,2]-z[0,2])) for z in [a,b]),'edge',max(a[:,3].max(),b[:,3].max()),flush=True)
 return a,b
for s in [.75,1,1.25]:
 for seed in [0,47]:run(s,seed)
a,b=run(1,0,48,.02);c,d=run(1,0,64,.01)
print('refinement COM end',abs(a[-1,0]-c[-1,0]),abs(b[-1,0]-d[-1,0]));assert abs(b[-1,0]-d[-1,0])<1e-4
~~~

Physical measurement: prepare freely translating isolated coherent matter configuration, measure full mass density and total COM before/after a uniform impulse, independently compare with a calibrated fixed potential reproducing its initial gravitational field; for spherical gravity the frozen initial acceleration slope follows directly from density squared integral. An optical nonlocal-wave implementation would require independent calibration of kernel, effective dimension, boundary effects and propagation-time correspondence. No inference from scalar COM to detector-visible internal resonances. Generic power-law controls show nonarithmetic nature of the effect.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped M36 analytic review and translation/frozen-stiffness discriminator. No fundamental new discovery or broad decisive falsification; P1/G1 OPEN. RESUME HERE: manager may accept M36 scaling and use PA36 to distinguish frozen scattering basis from native collective modes. Next independent audit: check actual relativistic charge-mass and turning-point assumptions, or open scattering probe versus self-consistent perturbation if manager pursues it. No more generic COM or scaling sweeps. Separate lane file only; previous files, gates, protected workflows, schedules and board unchanged. No notification warranted.
