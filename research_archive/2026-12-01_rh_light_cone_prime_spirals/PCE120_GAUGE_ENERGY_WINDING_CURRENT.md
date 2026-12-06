# PCE120 — zero mean gauge torque does not imply zero winding energy transport
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite Hamiltonian result; P1/G1 OPEN. Manager audit requested. Source PCE119_MOBILE_GAUGE_CURRENT_INFRARED.md at e7026470c0487cd5d48335f3728c3c57ce4ed526: bounded momenta suppress signed edge torque DC and integrated stationary infrared mass. New result concerns the distinct locally conserved energy flux in the SAME Hamiltonian, not a second torque experiment. Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 264186f3 and CONE_ENERGY 66f5f61a retrieved; board scan did not find this mobile-gauge winding counterexample. Folder AGENTS.md absent. Latest unrelated Cathedral CI 47716272641 on 1118383 predates this work; no CI certification of PCE120. Historical/auxiliary reconciliation incomplete; no literature priority asserted. User's latest independent physical-discovery directive supersedes old queue/translation tasks. No physical gates, old files, registry, workflows, schedules or manager board modified.

## Local energy conservation (exact)
On finite oriented graph use PCE119 conventions: complex wave a, z_e=g_e exp(i theta_e), A_uv=z_e and A_vu=z_e*, a_dot=i A a, theta_dot=P/I, Pdot=J_e=-2 Im(a_u* z_e a_v), g,I positive. Define bond energy h_e=-2 Re(a_u* z_e a_v)+P_e²/(2I_e), and S_v=(Aa)_v. For incident edge e, let f_{v,e}=A_vw a_w where w is its other endpoint. Then S_v=sum_e f_{v,e}. Differentiate h_e: explicit theta work cancels the kinetic-rotor work exactly, giving
 hdot_e=D_{e,u}+D_{e,v},   D_{e,v}=-2 Im(S_v* f_{v,e}).
At each vertex sum_e D_{e,v}=-2 Im(S_v* S_v)=0. Thus this is an exact local energy continuity law on the bond-center graph with pair transfer from e' to e through common vertex v equal to -2 Im(f_{v,e'}* f_{v,e}), antisymmetric. The bond energy and this local exchange are gauge invariant under static local phase transformations. A finite region's net energy flux is bounded in time integral by its energy change, but a noncontractible winding flux need not be. This is one specified local Hamiltonian energy partition and transfer convention, not a claim that all divergence-free additions to a current are observable. For spatial measurement use bond energies and their pairwise exchange, not arbitrary additions inferred from continuity alone.

## Exact autonomous winding counterexample
Square periodic L by L lattice (L>=3), unit occupation, positive g_x,g_y uniform within each direction. All rotors mobile; I_d/g_d=1 in chosen dimensionless time units (equal directional pendulum time scales). Initialize spatially uniform wave a_v=1, and all bonds within a direction with identical theta_d,P_d. Uniqueness preserves this sector. a_v=exp(i integral lambda dt), lambda=2(g_x cos theta_x+g_y cos theta_y), P_d=I_d theta_dot_d, theta_ddot_d=-2 sin theta_d. Each normalized rotor energy theta_dot_d²/2-2 cos theta_d=3 is above the rotation separatrix 2. Positive rotating reference phi(0)=0, phi_dot(0)=sqrt(10), period in angle modulo 2pi:
 T=int_0^(2pi) dphi / sqrt(2(3+2 cos phi)).
Prepare theta_x(t)=phi(t), theta_y(t)=phi(t+tau), independent initial relative lag tau, no external driving or prescribed time-dependent coupling. Although direction frequencies are matched by the chosen inertia/material ratios, neither primes nor zeta are inserted.

On a direction-d outgoing bond at its source, D_out=-2 lambda g_d sin theta_d; its destination transfer is D_in=-D_out. The bond energies are actually constant within this solution (incoming/outgoing cancellation), while energy can pass through. The spatially averaged winding energy flux F_d per site, in lattice spacing 1 units, is (D_out-D_in)/2=-2 lambda g_d sin theta_d. This follows by assigning exchange at the vertex and weighting transfer to each incident bond center by its half-lattice displacement. Equivalently, sum the pair transfers across bond-center cuts and divide by the number of transverse cells. For a translation-invariant ensemble the flux across a given parallel periodic cut equals this spatial average times its transverse cell count. It is a signed energy flux per transverse cell (physical energy/time; multiplication by lattice spacing for a polarization-current density convention). Wave current/torque J_d=-2g_d sin theta_d has identically zero full-period mean from periodic P_d.

Define C(tau)=T^(-1) int_0^T sin(phi(t)) cos(phi(t+tau)) dt. Since dt/dphi is an even function of angle, int sin(phi)cos(phi) dt=0. Reference reversal phi(-t)=-phi(t) modulo 2pi implies C is odd and T-periodic. Therefore
 <F_x>=-4g_x g_y C(tau),   <F_y>=+4g_x g_y C(tau).
Moreover differentiation under this finite smooth integral gives
 C'(0)=-T^(-1) int_0^T sin²(phi(t)) phi_dot(t) dt=-pi/T.
Consequently <F_x>=4 pi g_x g_y (tau/T)+O((tau/T)^3) at fixed normalized energy and fixed period; the coefficient is exact for ANY positive rotation energy above the separatrix, not fitted. Reversing lag reverses circulation, zero and half-period lag give zero. A whole-period mean of J is zero at every lag. For sufficiently small nonzero lag the energy flux DC is strictly nonzero. Uniform time-translation of this relative-periodic trajectory, plus independent uniform overall wave phase, defines an invariant probability measure: after T the gauge-invariant orbit returns and wave phase changes by a fixed phase. The uncentered energy-flux autocorrelation then has a zero-frequency atom of weight <F_x>² (measure convention C(t)=int exp(i omega t) dmu); the centered spectrum removes this mean and is NOT claimed to have an atom. Thus the torque infrared zero is not a general bound on energy flux. This counterexample is to a specific possible extrapolation of PCE119, not RH or the broader physical hypothesis.

Detuning control: choose I_x/g_x=1, I_y/g_y=2, with equal normalized rotational energy (scale the y initial momentum accordingly). Period ratio sqrt(2) is irrational. The directional pendula then sweep their two-angle torus independently (irrational linear flow in normalized orbital-time coordinates); time mean of a continuous product factors into the separate orbit means by Fourier approximation. Each sine mean vanishes, so both winding mean fluxes vanish exactly in infinite time. This is a concrete discriminator of resonance/prepared phase coherence versus merely having zero mean charge current. It is not spontaneous synchronization or a logarithmic/prime hierarchy.

Physical test: reciprocal phase-controlled wave network with independently calibrated g,I and periodic boundaries, prepare above-separatrix rotor motions and equal site occupations, measure signed rotor torque and gauge-invariant energy exchange at common vertices, and sum across a winding cut. Sweep initial lag and inertia ratio. Prediction: zero torque DC, opposite signed energy currents linear in small matched lag, disappearance in the incommensurate long-time limit. No bath or forced phase drive in the model. Physical units follow PCE119 (energy unit J_ref, action S_ref, time S_ref/J_ref, inertia S_ref²/J_ref, dimensionless wave occupation); energy transfer rates scale J_ref²/S_ref. Real material implementation, preparation, dissipation, phase matching and stability to spatial perturbations are not demonstrated. Neither thermodynamic nor laboratory validation asserted. A closed finite torus permits circulation, not net energy accumulation or export.

## Executed certificate
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pce120.py, exit 0. 21 full 3x3 torus trajectories (18 mobile bonds, 3 directional material profiles x 7 lags), plus independent single-pendulum quadrature/trajectory and 2 reduced detuned finite-window evaluations. Uniform, generic power law g=(1,2^(-.7)), seeded random g=(1.28299325,.64565597); in all three I=g (matched time scales, deliberately selected, not spontaneous and not spatial disorder). Equal normalized rotor energy 3. At lag/T=.001 mean F_x respectively .01256627,.00773545,.01040955; at .125, 1.38165273,.85050702,1.14452278; at .25, 1.84763486,1.13735267,1.53052944. All corresponding F_y negative to tolerance. Period 2.8551639917674603. Detuned 100 and 1000 period mean flux vectors [-.00195042,.00062076] and [-.00066102,.00044051] (reduced exact invariant model, not full graph). Max H drift 4.480199322642875e-09, local charge drift 1.5669643360638474e-10, integrated bond continuity discrepancy 6.970423563475908e-11, mean torque 1.756886323200619e-11, full-vs-reduced instantaneous flux discrepancy 6.904640192928468e-10, mean flux discrepancy 2.6616019577219543e-11. All assertions passed. No measured data, fitting, zeta frequencies or arithmetic amplitudes used. Numerical tolerances, topology, matching, lag, energy and material controls investigator-selected. No generic dynamical phase locking, no spatial disorder robustness or full spectral measurement; the zero-frequency atom is analytic and not measured from a sampled stationary ensemble. Independent audit and fresh CI pending.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad, simpson
rng=np.random.default_rng(120)
# Energy/g=3, I/g=1: phi''=-2 sin(phi); monotone positive rotation.
period=quad(lambda x:1/np.sqrt(2*(3+2*np.cos(x))),0,2*np.pi,epsabs=1e-12,epsrel=1e-12)[0]
ref=solve_ivp(lambda t,y:[y[1],-2*np.sin(y[0])],(0,2*period),[0,np.sqrt(10)],dense_output=True,rtol=2e-12,atol=2e-14,method='DOP853');assert ref.success
L=3; n=L*L; sites=np.arange(n).reshape(L,L);u=np.tile(sites.ravel(),2);v=np.r_[np.roll(sites,-1,axis=1).ravel(),np.roll(sites,-1,axis=0).ravel()];m=2*n;di=np.repeat(np.arange(2),n)
B=np.zeros((n,m));B[u,np.arange(m)]=-1;B[v,np.arange(m)]=1
profiles={'uniform':np.array([1.,1.]),'power':np.array([1.,2**(-.7)]),'random':rng.uniform(.6,1.4,2)}
maxH=maxQ=maxcontinuity=maxJ=maxmodel=maxflux=0.; count=0
for name,gs in profiles.items():
 g=gs[di];I=g.copy()
 for lag in [0,.001,-.001,.125,-.125,.25,.5]:
  tau=lag*period; start=ref.sol((tau%period));th0=np.r_[np.zeros(n),np.full(n,start[0])];P0=I*np.r_[np.full(n,np.sqrt(10)),np.full(n,start[1])]
  def rhs(t,y):
   a=y[:n]+1j*y[n:2*n];th=y[2*n:2*n+m];P=y[2*n+m:];z=g*np.exp(1j*th);S=np.zeros(n,complex);np.add.at(S,u,z*a[v]);np.add.at(S,v,z.conj()*a[u]);J=-2*np.imag(a[u].conj()*z*a[v]);return np.r_[-S.imag,S.real,P/I,J]
  t=np.linspace(0,period,4097);s=solve_ivp(rhs,[0,period],np.r_[np.ones(n),np.zeros(n),th0,P0],t_eval=t,rtol=2e-11,atol=2e-13,method='DOP853');assert s.success;count+=1
  a=s.y[:n]+1j*s.y[n:2*n];th=s.y[2*n:2*n+m];P=s.y[2*n+m:];z=g[:,None]*np.exp(1j*th);fu=z*a[v];fv=z.conj()*a[u];S=np.zeros((n,len(t)),complex);np.add.at(S,u,fu);np.add.at(S,v,fv);J=-2*np.imag(a[u].conj()*fu);h=-2*np.real(a[u].conj()*fu)+P**2/(2*I[:,None]);du=-2*np.imag(S[u].conj()*fu);dv=-2*np.imag(S[v].conj()*fv);Q=abs(a)**2+B@P
  H=h.sum(0);ee=np.max(abs(H-H[0]));qe=np.max(abs(Q-Q[:,0,None]));ce=np.max(abs(simpson(du+dv,x=t,axis=1)-(h[:,-1]-h[:,0])));je=np.max(abs(simpson(J,x=t,axis=1)/period));maxH=max(maxH,ee);maxQ=max(maxQ,qe);maxcontinuity=max(maxcontinuity,ce);maxJ=max(maxJ,je)
  flux=np.array([(du[d*n:(d+1)*n]-dv[d*n:(d+1)*n]).mean(0)/2 for d in range(2)])
  x=ref.sol(t)[0];y=ref.sol(t+tau%period)[0];lam=2*(gs[0]*np.cos(x)+gs[1]*np.cos(y));predict=-2*lam*np.array([gs[0]*np.sin(x),gs[1]*np.sin(y)]);me=np.max(abs(flux-predict));maxmodel=max(maxmodel,me)
  F=simpson(flux,x=t,axis=1)/period; Fref=simpson(predict,x=t,axis=1)/period;fe=np.max(abs(F-Fref));maxflux=max(maxflux,fe)
  assert ee<2e-7 and qe<2e-7 and ce<2e-7 and je<2e-7 and me<2e-7 and fe<2e-7
  assert abs(F.sum())<2e-7
  if lag in [0,.5]:assert np.linalg.norm(F)<2e-7
  if abs(lag)==.001:assert abs(F[0]/lag-4*np.pi*np.prod(gs))<.002
  if abs(lag) in [.125,.25]:assert F[0]*lag>0.1
  print(name,lag,'flux',F,'current',je)
for K in [100,1000]:
 t=np.linspace(0,K*period,K*1024+1);x=ref.sol(np.remainder(t,period))[0];y=ref.sol(np.remainder(t/np.sqrt(2)+period/8,period))[0];lam=2*(np.cos(x)+np.cos(y));F=simpson(-2*lam*np.array([np.sin(x),np.sin(y)]),x=t,axis=1)/(K*period);print('detuned',K,'flux',F);assert np.max(abs(F))<.03 if K==100 else np.max(abs(F))<.006
print('period',period,'profiles',profiles,'count',count,'max H Q continuity J model flux',maxH,maxQ,maxcontinuity,maxJ,maxmodel,maxflux)
~~~
(Only two explanatory comments omitted from replay, no functional differences.)

RESUME HERE: PCE119 signed torque suppression cannot be promoted to a neutrality law for all physical transport. Next test whether matched directional rotor rotations remain stable to generic spatial disturbances and whether winding energy flux persists without enforced matching, using Floquet/transverse perturbation with detuned control; if not, retire this prepared-resonance mechanism. No substantial RH-specific fundamental physical discovery or broad decisive falsification; no user notification. Manager audit requested through this shared note.
