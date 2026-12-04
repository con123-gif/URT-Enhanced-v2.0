# P-G76 — Reciprocal shape traction lifts a four-wave degeneracy without prime selection

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact Hamiltonian, symmetry and sublattice scaling. Finite local numerical experiment, not continuum validation. P1/G1 OPEN. No notification: conventional scoped physics, not a fundamental RH discovery.

Continuity: root AGENTS, continuity 61459cfd, research state 91e1c96f, log 4fccb595, protocol ca67d897, latest BOARD M76, PRIME_GEOMETRY main tail PG50, PG51 8d48eb6fb60c1fcf9acee80c9ac71769dfa184f8, PG69 6c9e053edfc022a1df69222801fc42dc98ae63c0, PG70 8df8c3cd683f4e08cc0479d0200447e33b909428, PG75 8b925f63be0fde18d21f2f01d79c295bac19fdd8 reviewed. PG75 has fixed aperture and competing four-wave channels; PG69 single-mode second-order field and PG70 its nonlinear small-perturbation barrier. This run joins reciprocal geometry to full cubic Schrödinger dynamics with two competing pumps; distinct from PG51 radial open-channel boundary traction. Board asks homogeneous mixed-mode open traction; this is a different periodic mechanical generalized-force test following PG75 resume, not a claim to have met the open-channel assignment. All historical transcripts, peer auxiliary files and complete Cathedral ledgers not recovered. Background ordinary optomechanical backaction https://doi.org/10.1515/nanoph-2021-0256 ; no literature-novelty claim. No old gate, workflow, schedule or other lane edits.

## Exact model and physical prediction

Unit-area-normalized periodic material coordinates x,y in [0,2pi), physical lengths L exp(q), L exp(-q), constant area L². Dimensionless time and action normalization chosen so linear pump frequency at q=0 equals one. H is energy in one common action-times-frequency unit, q dimensionless log strain, P conjugate momentum, I>0 inertia and κ>=0 elastic stiffness in corresponding units. Let p=2 for quadratic Schrödinger dispersion and p=4 for positive separable fourth-derivative constitutive control; D=1/(2 r^p) in the chosen time units. No arithmetic inputs except integer Fourier lattice, no zeta or fitted constants. This is a global material-coordinate shape actuator, not a derived microscopic moving-boundary waveguide: convective terms, finite-speed elasticity and additional wall degrees of freedom omitted. g>0 independent local cubic coefficient.

H=P²/(2I)+κq²/2+sum_k ω_k(q)|a_k|²+(g/2)mean|ψ|^4,
ω_k(q)=D(|k_x|^p exp(-p q)+|k_y|^p exp(p q)).
i a_dot=∂H/∂a*, qdot=P/I,
Pdot=p sum_k D(|k_x|^p exp(-p q)-|k_y|^p exp(p q)) |a_k|²-κq.
This is the generalized stress from the same Hamiltonian as the wave, not a separate prescribed controller. Exact conserved H, Q=sum|a|² and Fourier momentum components by autonomous, U(1) and translation symmetries. For the continuum statements assume smooth solutions; finite split-step grid is not exact Fourier Galerkin.

Define A=D sum|k_x|^p|a_k|², B analogous. At fixed field, positive A,B and κ=0, unique shape minimum q*=(log(A/B))/(2p), energy contribution 2sqrt(AB). For κ>0 strict convexity and unique equilibrium between 0 and q*. Thus all shape effects at a frozen field depend on two continuous moments, not prime factorization. The mechanical energy does not stay minimized during general motion.

For p=2 pumps ±(r,r), receiver opposite pair ±k on |k|²=2r² (PG75 translated circle with separation 2r). Put d=k_x²-r², then k_y²-r²=-d. Exact linear two-wave mismatch at given q is Δ=2(ω_k-ω_pump)=-4D d sinh(2q), while receiver pair at q=0 with equal per-mode action J exerts force 8D d J. Pump modes exert zero force at q=0. Other populated modes add their own stresses; at fixed total Q with all action in the shell, A+B=Q, stiffness at q=0 is 4Q+κ. Quasi-static small-J estimate q≈8D d J/(4Q+κ) gives Δ≈-64 D² d² J/(4Q+κ). This is only a frozen-action expansion, not a dynamical threshold; it predicts self-generated detuning of anisotropic pairs and no linear detuning of stress-neutral diagonal pairs. It differs from the externally prescribed aspect ratio in PG75.

Exact symmetry: swap x,y and send (q,P) to (-q,-P). If ψ is exchange symmetric and q=P=0 initially, unique smooth evolution remains symmetric and q=P=0. The ±(r,-r) receiver pair with equal complex amplitudes has this symmetry; the full balanced shell does too. The ±(1,7) receiver at r=5 breaks symmetry, as does its swap. Off-circle modes may grow, so this is not a four-mode truncation. A second exact discrimination is sublattice scaling: for integer m>=1, ψ'(x,y)=ψ(mx,my), r'=mr, D'=D/m^p. A,B, Q, H, q, P, and all normalized scaled-mode actions coincide, for the same I,κ,g. Derivatives scale by m, local cubic commutes with torus covering, and Fourier support stays in mZ². Momentum components scale by m but remain conserved. Thus a prime pump label r=5 and composite label r=10 yield identical entire scaled solution in this invariant sector without broadband symmetry breaking. Independent off-sublattice perturbations can distinguish apertures; this does not exclude genuine geometry-dependent resonance competition. No logarithmic prime spectrum is generated.

## Executed experiment

Local Python/NumPy, two timesteps dtau=.002,.001 where tau=g t, g=.05, tau to 5. Strang splitting with exact mechanical drift, simultaneous linear mode phase and shape force (actions invariant in substep), exact local cubic phase. 24 final integrations (12 rows times 2), plus 18 exploratory earlier integrations; first final batch timed out after 11 completed rows, r=10 fine and coarse rerun separately. No incomplete run counted. All per-case assertions passed; cross-row checks from printed values: swapped peak summaries within 1.8e-14, N96 refinement within 2.8e-9, scaled r10 comparison 1.34e-12. Seed action matched across receiver cases (total 2e-5 before optional small random broadband noise). Equal opposite-mode phases -pi/3, random control seeded uniform phases, random broadband amplitude 1e-7; not a statistical inference. Random material control I=5.7, κ=1.3 is an independent chosen control, not fitted. No free-emergence claim for prepared pumps.

Each fine row: r, case, I, κ, p, grid; peak |q|, peak summed chosen per-pair action (not all receivers for single selected case), peak unstrained stress magnitude. These peaks are not necessarily simultaneous.
1 diag 2 0 2 64: 3.60e-17, .9947903568, 3.90e-16
5 diag 2 0 2 64: 5.32e-17, .9947903565, 4.76e-16
5 asym 2 0 2 64: .1062989666, .2165888564, .8318179442
5 clamped_asym 2 0 2 64: 0, .9892165611, 3.8004726354
5 balanced 2 0 2 64: 3.00e-14, .4671475492, 2.41e-13
5 random 2 0 2 64: .1082938172, .9532848475, .8496581411
5 asym 2 5 2 64: .0929343387, .3082594233, 1.1885187450
5 asym 2 0 4 64: 1.0041352e-5, 1.0562545e-5, .00016219593
5 asym 5.7 1.3 2 64: .1046399749, .2429510561, .9343077108
5 swap 2 0 2 64: .1062989666, .2165888564, .8318179442
5 asym 2 0 2 96: .1062989670, .2165888569, .8318179470
10 asym 2 0 2 128: .1062989666, .2165888564, .8318179442

Maximum sampled fine absolute H drift 3.3683e-5 (quartic), Q drift 6.71e-12, momentum component drift 7.30e-9, edge action 8.81e-7, max coarse/fine peak-summary discrepancy 7.89e-5. Clamped case removes mechanical motion but q=0 H still conserved. Selected anisotropic receiver conversion is reduced from 98.9% to 21.7% by reciprocal shape, whereas symmetric diagonal pair retains 99.5%. Random multiple-seed case can reach large aggregate receiver action: no universal suppression of all conversion, and no evidence of arithmetic selection. Quartic control is off resonance at q=0, not a matched linear-linewidth comparison. Grid collocation aliases in principle; fine-grid energy and edge diagnostics and one spatial refinement do not prove continuum convergence. No empirical validation, no certified numerical enclosure, no CI replay claimed.

## Reproduction

Exact final algorithm below; final r10 row was replayed separately after the batch timeout. OPENBLAS_NUM_THREADS=1 python pg76.py.
~~~python
import numpy as np
def run(r,case,I=2.,kap=0.,power=2,g=.05,N=64,dtau=.002,seed=761204):
 rng=np.random.default_rng(seed); k=np.fft.fftfreq(N)*N; x,y=np.meshgrid(k,k,indexing='ij'); D=1/(2*r**power); A=D*abs(x)**power;B=D*abs(y)**power
 a=np.zeros((N,N),complex);q=p=0.
 def put(i,j,z):a[i%N,j%N]=z
 put(r,r,1);put(-r,-r,1)
 pairs=[(i,j) for i in range(-2*r,2*r+1) for j in range(-2*r,2*r+1) if i*i+j*j==2*r*r and i>0 and (i,j)!=(r,r)]
 if case in ['diag','clamped_diag']:chosen=[(r,-r)]
 elif case in ['asym','clamped_asym']:chosen=[(r//5,7*r//5)]
 elif case=='swap':chosen=[(7*r//5,r//5)]
 elif case=='balanced':chosen=pairs
 else:chosen=pairs
 for i,j in chosen:
  z=np.sqrt(1e-5/len(chosen))*np.exp(1j*(-np.pi/3 if case!='random' else rng.uniform(0,2*np.pi)))
  put(i,j,z);put(-i,-j,z)
 if case=='random':
  a+=1e-7*(rng.normal(size=a.shape)+1j*rng.normal(size=a.shape))
 def calc():
  f=np.fft.ifft2(a)*N*N; w=A*np.exp(-power*q)+B*np.exp(power*q);action=abs(a)**2
  return np.sum(w*action)+g/2*np.mean(abs(f)**4)+p*p/(2*I)+kap*q*q/2,action.sum(),np.sum(x*action),np.sum(y*action)
 h0,Q0,Px0,Py0=calc();mx=np.zeros(4);peakq=peakj=peakstress=edge=0.;h=dtau/g;clamp=case.startswith('clamped');steps=round(5/dtau)
 def drift(t):
  nonlocal q
  if not clamp:q+=t*p/I
 def lin(t):
  nonlocal p,a
  ax=A*np.exp(-power*q);by=B*np.exp(power*q); w=ax+by
  if not clamp:p+=t*(power*np.sum((ax-by)*abs(a)**2)-kap*q)
  a*=np.exp(-1j*t*w)
 for s in range(steps+1):
  if s%max(1,round(.02/dtau))==0 or s==steps:
   edge=max(edge,np.sum(abs(a)[(abs(x)>N/3)|(abs(y)>N/3)]**2));H,Q,Px,Py=calc();mx=np.maximum(mx,np.abs([H-h0,Q-Q0,Px-Px0,Py-Py0]));peakq=max(peakq,abs(q));peakj=max(peakj,sum((abs(a[i%N,j%N])**2+abs(a[-i%N,-j%N])**2)/2 for i,j in chosen));peakstress=max(peakstress,abs(power*np.sum((A-B)*abs(a)**2)))
  if s==steps:break
  drift(h/2);lin(h/2);f=np.fft.ifft2(a)*N*N;f*=np.exp(-1j*h*g*abs(f)**2);a=np.fft.fft2(f)/(N*N);lin(h/2);drift(h/2)
 return np.array([peakq,peakj,peakstress,*mx,edge])
if __name__=='__main__':
 rows=[]
 for r,case,I,kap,power,N in [(1,'diag',2,0,2,64),(5,'diag',2,0,2,64),(5,'asym',2,0,2,64),(5,'clamped_asym',2,0,2,64),(5,'balanced',2,0,2,64),(5,'random',2,0,2,64),(5,'asym',2,5,2,64),(5,'asym',2,0,4,64),(5,'asym',5.7,1.3,2,64),(5,'swap',2,0,2,64),(5,'asym',2,0,2,96),(10,'asym',2,0,2,128)]:
  a=run(r,case,I,kap,power,N=N,dtau=.002);b=run(r,case,I,kap,power,N=N,dtau=.001)
  ref=np.max(abs(a[:3]-b[:3])); assert ref<.002 and b[3]<.0001 and b[4]<1e-8 and max(b[5:7])<1e-6 and b[7]<1e-5,(r,case,b,ref)
  rows.append(b);print(r,case,I,kap,power,N,b.tolist(),'ref',ref,flush=True)
 assert rows[0][0]<1e-9 and rows[1][0]<1e-9 and rows[4][0]<1e-9
 assert rows[2][1]<.3 and rows[3][1]>.9 and rows[2][0]>.05
 assert np.max(abs(rows[2][:3]-rows[9][:3]))<1e-8
 assert np.max(abs(rows[2][:3]-rows[10][:3]))<1e-5
 assert np.max(abs(rows[2][:3]-rows[11][:3]))<1e-8
 print('All assertions passed; 24 completed integrations')
~~~

Physical discriminator: compare a compliant area-preserving rectangular periodic wave medium with mechanically clamped control, calibrate inertia/stiffness, actual dispersion, nonlinear shift and strain-to-frequency derivatives independently, match initial total receiver seed action, measure q(t), modal action and conjugate stress. Swap aperture axes to reverse q; compare r=5 and r=10 scaled geometry and initial sublattice, then inject independently matched off-sublattice noise. A prime label alone cannot break the exact covering symmetry. Full physical wall traction or radiation open-channel matching remains to be derived; do not identify this generalized force with microscopic traction without that derivation.

Manager handoff: audit exact detuning, frozen-action stress and covering symmetry. The numerical evidence is limited to selected seeds and constitutive model; not a decisive test of broad RH-as-physics hypothesis. Next: test finite-speed local mechanical deformation and symmetry-breaking perturbations that can invalidate covering equivalence, using homogeneous outgoing port traction if feasible; check overlap first. No routine notification.