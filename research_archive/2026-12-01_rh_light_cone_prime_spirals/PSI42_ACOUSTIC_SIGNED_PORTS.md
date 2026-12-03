# PSI42 — 2026-12-03 — signed reciprocal acoustic radiation from multiple escape ports

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped identities and symmetry; P1/G1 OPEN. Not a notification-worthy RH discovery. Manager handoff below.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, current BOARD M48 blob 50fe37dcfcb796c135b959f90c0cdc6b04ee6f81, owned SPIRAL_INTERACTIONS.md 63cdcb79adaff0e73b99febd50ea8b2024083f55, PSI41 commit 2c5f128906fbbffc4201c7666e1fe5031e92d5c7 and current conversation. Dedicated AGENTS not found. M48 requests a many-channel joint return/escape measurement; this work addresses unpinned acoustic emission from actual optical transport rather than M48's scale/impedance law or manager's proposed local scale actuator. Full older archives and historical transcripts not exhausted. No modifications to prior research, board, physical gates, queues or protected workflows. No literature novelty claim (acoustic multipole cancellation is conventional physics).

## Model

Three identical optical tight-binding leads with N sites each connect to a single central mode, hopping -J on all edges. One incident packet enters on lead 0; leads 1,2 escape. An independent periodic unpinned acoustic chain of M sites has real displacement q, velocity v, mass m, spring K, strain r_j=q_(j+1)-q_j. The first B optical bonds on each escape lead couple to acoustic strains r_(i_a) through hopping -(J+g_a r_(i_a)); mappings may overlap or be mirror images. Define optical coherence B_a=-2 Re(conj(u_a)u_(a+1)) (not population). Signed acoustic stress S_j=sum_(mapped a) g_a B_a. H=H0(u)+sum_j S_j r_j + sum_j (m v_j²+K r_j²)/2. i udot=partial H/partial conj(u), qdot=v, m vdot=-D^T(Kr+S), Dq=r. H and A=sum|u|² conserved, mechanical momentum P=sum m v conserved because D annihilates constants. No drive/damping/prime/zeta inputs. Units: u square root of action, J and g*r angular frequencies, q length, g frequency/length; m mass and K energy/length². A frequency offset multiplying A is irrelevant. Choose units J=m=K=1 and lattice spacing one for simulation. The interaction is reciprocal, not prescribed stress. For each port j, dA_j/dt=2J Im(conj(u_center)u_(j,first)), so all three fluxes independently account for port action and center return. Mechanical energy derivative is -sum_j S_j rdot_j. No claim of frequency-resolved optical energy current.

Unpinned finite-energy control: even if couplings extend along all output bonds with uniform bound gmax, sum |B_a| <=2A for disjoint output leads, hence |interaction|<=2gmax A ||r||_2. H0>=-3JA (maximum graph degree 3). Completing Young's inequality gives H+3JA+4gmax² A²/K >= K||r||²/4 + m||v||²/2. On an infinite acoustic/optical graph with finite energy/action and a trajectory in this strain phase space, r tends to zero at spatial infinity even though q need not. The frozen hopping perturbation tends to zero and is compact on the optical lead Hilbert space (truncate its finite-band matrix). Consequently finite energy cannot change the far-field frozen band edges, but local time-dependent frequency exchange remains possible. This extends PSI41's pinning requirement for physical strain coupling, not for absolute displacement coupling. The executed apparatus below has only compact coupling regions.

## Exact signed radiation relation

Let k=2pi l/M, d=e^(ik)-1, Omega=sqrt(K/m)|d|, unitary DFT with exp(-ikj). Z_k=vhat_k+i Omega qhat_k. The canonical equations give Zdot=i Omega Z-conj(d) Shat/m. At zero initial acoustic displacement and velocity,
Z_k(T)=-conj(d)/m exp(i Omega T) integral_0^T exp(-i Omega t) Shat_k(t) dt.
Because the fields are real, acoustic energy summed over all k is m/2 sum |Z_k|² (the opposite-k imaginary cross terms cancel). In particular E_{k,-k}=m(|vhat_k|²+Omega²|qhat_k|²)=m/2 (|Z_k|²+|Z_-k|²). The exactly conserved zero momentum mode cannot radiate. For fixed finite observation time and compact stress support, use coordinates relative to an arbitrary fixed origin at the acoustic junction. Let I0=integral sum_j S_j dt and I1=integral sum_j j S_j dt. For fixed stress history the continuous Fourier interpolation gives m² M |Z_k|²/|d|² -> |I0|² as k->0. This is a radiation density statement (individual unitary Fourier mode energy also carries 1/M), not a half exponent. Finite ring comparisons approach the corresponding infinite medium at fixed time; that limit is only numerically checked here, not a theorem about arbitrary long trajectories.

If sum S_j(t)=0 at EVERY time, expand the spatial Fourier factor: integral exp(-i Omega t) sum S_j(t)e^(-ikj) dt = -ik I1+O(k²). Thus m² M |Z_k|²/(|d|² k²) -> |I1|², with spectral energy density O(k^4) rather than O(k²), strictly leading quartic if I1 nonzero. If only I0=0 but not instantaneous cancellation, the temporal first moment also enters because Omega~c|k|; do not use the spatial-only coefficient in that case. The signed cross term between port stress transforms is 2 Re(F1 conj(F2)), with F_a=integral exp(-i Omega t) sum_j g_a B_a exp(-ikj)dt. Its sign and phase arise from actual bond coherence and calibrated coupling, not random-phase assumptions.

Two exact symmetry controls:
* Co-located equal and opposite couplings and identical outgoing optical states, initially q=v=0. The solution with both output states equal and S=0, q=v=0 satisfies the full equations; uniqueness of the finite ODE forces exact acoustic darkness although each outgoing port stress and action is nonzero.
* Spatially mirrored opposite couplings: acoustic reflection j->-j mod M, r_i -> -r_(M-1-i), interchange the two optical leads. With symmetric optical initial state and zero mechanics, invariance under this combined involution forces q even, r odd, output states equal and S antisymmetric on reflected bonds. Thus sum S=0 pointwise, but S need not vanish locally and finite acoustic radiation is possible. This cleanly separates total acoustic energy from infrared spectral power. It is a prepared symmetry, not autonomous arithmetic selection.

## Executed receipt

Local container Python NumPy/SciPy DOP853 with OPENBLAS_NUM_THREADS=1. 20 co-located integrations (7 profiles, 9 size refinements, 4 tolerance refinements) and 5 mirrored integrations (4 sizes and 1 tolerance refinement). All assertions passed; no failed preliminary runs. Max combined energy, action, total mechanical momentum, integrated mechanical work, port-current or signed-stress ledger residual 4.50267978e-9; max independent complex Fourier-source convolution discrepancy 2.61043463e-16. Refined outputs agreed within absolute 1e-6. Endpoint/antipodal checks <1e-7 in sampled interval, not rigorous absence of all finite-lattice effects.

At M=512, bright/colocated dark/detuned (g2=-.8g1)/decoupled final mechanical energies .00267922811, 0, .0000268025912, 0; outgoing action in each port about .4274 in every case. Dark integrated individual stresses -.897048087,+.897048087 exactly opposite. Golden prepared amplitude, generic power and seeded random profiles give mechanical energies .00214885574,.00207673996,.000955791112. No fitting and no self-generated phi pattern. Bright I0=-1.78536972; M|Z|²/|d|² at M=512,1024,2048,4096 is 3.16888312,3.18286963,3.18637555,3.18725261, converging numerically toward I0². Mirror: final mechanical energy .00134032134, both port actions .427409424, individual stresses -.894836992,+.894836992, net integrated stress below 8e-16. M|Z|²/(|d|² k²) at the four sizes 2743.36095,2846.94039,2873.33625,2879.96688; the first-mode unscaled ratio M|Z|²/|d|² drops from .413145254 to .00677684159. Supports the quartic density law; I1 was not separately integrated, so no independent coefficient comparison for the mirror case. Acoustic energy in mirror case is nonzero even though total stress and zero-momentum mode vanish. These are finite-time spectra, not a proof of asymptotic scattering. Optical end and mechanical antipode checks do not establish true infinite medium convergence.

## Reproduction

Equivalent combined transcription of the two executed scripts (the first used direct co-located summation rather than add.at; the second generalized indices and ran mirrored cases). Original code executed locally, no CI or laboratory run.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(421203)
def run(N,M,g1,g2,tol=2e-10,T=65,mirror=False):
 J=K=m=1.; L=3*N+1; B=len(g1); start=M//2-B//2
 idx=np.arange(start,start+B); idx2=idx if not mirror else M-1-idx
 if mirror: idx=idx-30; idx2=idx2+30
 ks=2*np.pi*np.array([1,2,3,-1,-2,-3])/M; om=2*np.abs(np.sin(ks/2)); d=np.exp(1j*ks)-1
 F=np.exp(-1j*ks[:,None]*idx)/np.sqrt(M); F2=np.exp(-1j*ks[:,None]*idx2)/np.sqrt(M)
 u=np.zeros(L,complex); x=np.arange(N)
 u[1:N+1]=np.exp(-.5*((x-42)/7)**2-1j*np.pi*x/3);u/=np.linalg.norm(u)
 starts=[1,N+1,2*N+1]; a=np.arange(N+1,N+1+B); b=a+N
 def obs(u,q,v):
  r=np.roll(q,-1)-q; rd=np.roll(v,-1)-v
  B1=-2*np.real(u[a].conj()*u[a+1]);B2=-2*np.real(u[b].conj()*u[b+1])
  return r,rd,g1*B1+g2*B2,B1,B2
 def rhs(t,z):
  u=z[:L];q=z[L:L+M].real;v=z[L+M:L+2*M].real;r,rd,S,B1,B2=obs(u,q,v)
  h=np.zeros_like(u)
  for p in starts:
   w=u[p:p+N];h[p+1:p+N]-=J*w[:-1];h[p:p+N-1]-=J*w[1:];h[0]-=J*w[0];h[p]-=J*u[0]
  for a0,g,ix in [(a,g1,idx),(b,g2,idx2)]:
   h[a0]-=g*r[ix]*u[a0+1];h[a0+1]-=g*r[ix]*u[a0]
  stress=np.zeros(M);np.add.at(stress,idx,g1*B1);np.add.at(stress,idx2,g2*B2)
  acc=K*(r-np.roll(r,1))+stress-np.roll(stress,1)
  flux=np.array([2*J*np.imag(u[0].conj()*u[p]) for p in starts])
  return np.r_[-1j*h,v,acc,-np.dot(g1*B1,rd[idx])-np.dot(g2*B2,rd[idx2]),flux,np.sum(S),np.dot(g1,B1),np.dot(g2,B2),np.exp(-1j*om*t)*(F@(g1*B1)+F2@(g2*B2))]
 z0=np.r_[u,np.zeros(2*M+7+6)]; ts=np.linspace(0,T,261)
 sol=solve_ivp(rhs,(0,T),z0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.001); assert sol.success
 U=sol.y[:L];Q=sol.y[L:L+M].real;V=sol.y[L+M:L+2*M].real
 W,FI,F1,F2,IS,I1,I2=sol.y[L+2*M:L+2*M+7].real
 H=[]; Me=[]
 for u,q,v in zip(U.T,Q.T,V.T):
  r,rd,S,B1,B2=obs(u,q,v); M0=.5*(np.dot(v,v)+np.dot(r,r));Me.append(M0)
  H0=-2*J*sum(np.real(np.vdot(u[p:p+N-1],u[p+1:p+N])+u[0].conj()*u[p]) for p in starts)
  H.append(H0+M0+np.dot(r[idx],g1*B1)+np.dot(r[idx2],g2*B2))
 H=np.array(H); Me=np.array(Me)
 pop=np.array([np.sum(abs(U[p:p+N])**2,axis=0) for p in starts]); fluxes=np.array([FI,F1,F2])
 err=max(np.max(abs(np.sum(abs(U)**2,axis=0)-1)),np.max(abs(H-H[0])),np.max(abs(Me-W)),np.max(abs(pop-pop[:,0,None]-fluxes)),np.max(abs(np.sum(V,axis=0))),np.max(abs(IS-I1-I2)))
 assert err<2e-7,err
 qhat=np.fft.fft(Q[:,-1])/np.sqrt(M);vhat=np.fft.fft(V[:,-1])/np.sqrt(M)
 modes=np.array([1,2,3,-1,-2,-3]); Z=vhat[modes]+1j*om*qhat[modes]
 pred=-np.conj(d)*np.exp(1j*om*T)*sol.y[-6:,-1]
 ferr=max(abs(Z-pred)); assert ferr<1e-7,ferr
 ratio=M*abs(Z[0])**2/abs(d[0])**2
 bound=max(np.max(abs(U[np.array(starts)+N-1])**2),np.max(abs(Q[:5])),np.max(abs(Q[-5:])))
 assert bound<1e-7,bound
 return np.array([err,ferr,Me[-1],pop[1,-1],pop[2,-1],abs(U[0,-1])**2,IS[-1],I1[-1],I2[-1],ratio,bound,ratio/ks[0]**2])
B=18;x=np.arange(B)/(B-1); phi=(1+np.sqrt(5))/2
base=.4*np.sin(np.pi*(np.arange(B)+.5)/B)**2
profiles={'bright':(base,base),'dark':(base,-base),'detuned':(base,-.8*base),'decoupled':(base*0,base*0),'golden':(base,base*phi**(-x)),'power':(base,base*(1+x)**(-.7)),'random':(base,base*rng.uniform(-1,1,B))}
rows=[]
for key,(g1,g2) in profiles.items():
 r=run(128,512,g1,g2);rows.append((key,512,r));print(key,512,r)
for M in [1024,2048,4096]:
 for key in ['bright','detuned','dark']:
  r=run(128,M,*profiles[key]);rows.append((key,M,r));print(key,M,r)
for key in ['bright','dark','detuned','random']:
 r=run(128,512,*profiles[key],tol=2e-12);a=next(z[2] for z in rows if z[:2]==(key,512));assert np.max(abs(r[2:10]-a[2:10]))<1e-6;rows.append((key+' refine',512,r))
for key,M,r in rows:
 if key.startswith('dark'):assert r[2]<1e-24 and abs(r[7])>1e-3 and abs(r[7]+r[8])<1e-10
 if key=='bright' and M==4096:assert abs(r[9]/r[6]**2-1)<.02
print('FINAL',len(rows),np.max([z[2][:2] for z in rows],axis=0))
mir=[]
for M in [512,1024,2048,4096]:
 r=run(128,M,*profiles['dark'],mirror=True);mir.append(r);print('mirror',M,r)
 assert abs(r[6])<1e-10 and r[2]>1e-5
r=run(128,512,*profiles['dark'],mirror=True,tol=2e-12);assert np.max(abs(r[2:10]-mir[0][2:10]))<1e-6;mir.append(r)
assert abs(mir[3][-1]/mir[2][-1]-1)<.02
print('FINAL MIRROR',len(mir),np.max(np.array(mir)[:,:2],axis=0))
~~~

## Manager handoff / resume

A physical receiver measuring only outgoing wave action or bulk acoustic energy cannot infer the signed low-frequency stress spectrum. Calibrate hopping derivatives and bond coherence independently, compare coincident opposite stress ports with spatially separated mirror ports, and measure long-wavelength acoustic modal energy density (divide the Fourier bin energy by bin width), resolved optical escape/return flux and reciprocal mechanical work. The prediction is dark versus radiating quartic infrared spectrum, with near-identical optical output actions; finite-time window and reflection symmetry are explicit controls. Acoustic spatial separation, prepared coupling sign and reflection are investigator choices, not a universal law. No prime selection or RH evidence. This is an exact scope extension from pinned displacement to unpinned strain and a standard signed multipole mechanism; no need to notify user. Independent audit and experimental validation pending. Next distinct direction: measure whether autonomous frequency-selective interference among spatially distributed reciprocal stress ports yields logarithmic rather than ordinary travel-time phase spacings, with independently measured separation and acoustic dispersion, or retire this model if phase spacings follow ordinary geometry. Avoid further amplitude sweeps and manager's local scale model. All prior research and schedules unchanged.
