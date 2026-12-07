# P-Z127 — 2026-12-07 — Relative non-Abelian loop orientation is spectrally invisible at an articulation, detectable after one cross-link

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this finite ideal mechanical model. P1/G1 OPEN. Manager audit requested. Root AGENTS, research state/log, research protocol, continuity, BOARD ec422494 (through M134), ZERO_EXCLUSION, SCATTERING 9a87e999, URT_SPIRALS and ARITHMETIC_SPECTRUM inspected. P-Z125 6caa06ebf394dd79e32c859b8f4f78a7590c436b established static quaternionic multiplicity and port scalarity; P-Z126 1304cdcec6de7b2f9db74ca3ea1cfd64aeb468d9 established autonomous gyroscopic splitting and determinant invariance. Both exact commit diffs inspected. Board M134 assigns this lane protected degeneracy with actual energy exchange. Integration owns phase-sensitive receiver projection. This experiment instead tests geometric connectivity as a necessary ingredient for relative loop orientation to affect spectral positions. No native Cathedral operator, no old gate/queue/workflow changes. Historical and auxiliary retrieval not exhaustive; literature novelty not established; no claim of fundamental discovery. 

## Model and exact result

Five unit masses with four real generalized displacements per node, same normalization as P-Z125. Potential H_p = (sum_i b_i |x_i|² + sum_ij k_ij |x_i-Q_ij x_j|²)/2, b_i>0, k_ij>0; kinetic H_k=sum_i |v_i|²/2. Fixed passive reciprocal springs, orthogonal left-quaternion matrices Q_ij. Right-quaternion symmetry remains exact, so stiffness K has eigenvalue multiplicities divisible by four. Two triangles 0-1-2-0 and 0-3-4-0 share just vertex 0. Orient bonds from lower numbered node to higher; Q_02=U=L(i), Q_04=V=L(i cos theta+j sin theta), all other bonds I. These independent unit-quaternion Wilson holonomies (or their inverses, depending on traversal) have identical individual conjugacy traces; their relative orientation and commutator vary. Specifically U V - V U = 2 sin(theta)L(k). Thus the norm of the commutator changes from zero to nonzero. Fixed scalar spring/trap strengths are not fitted. All energies are in m ell_ref² omega_ref² and frequencies in omega_ref; theta is a mechanical calibration parameter, not a derived constant.

Remove node 0 in the stiffness pencil K-zI. The two remaining branches have scalar 2-by-2 matrices tensor I4, say B1(z), B2(z), with off-diagonal -k12,-k34. The central off-diagonal row for the first branch is C1=(-k01 I,-k02 U), for the second C2=(-k03 I,-k04 V). Their Schur contributions C_i (B_i^-1 tensor I4) C_i^T are scalar, since U U^T=V V^T=I and U+U^T=V+V^T=0. More generally each contribution depends only on the real part of its own holonomy, not on the relative axis. Therefore the characteristic polynomial det(K-zI)=det(B1)^4 det(B2)^4 times the fourth power of the scalar central Schur complement is exactly independent of theta. The identity extends across excluded branch eigenvalues as a polynomial. Central displacement resolvent P^T(K-zI)^-1 P (P embeds the central node) is exactly invariant as a rational function; hence its full linear time impulse response is invariant. Relative noncommutativity alone neither selects nor changes any frequencies in this geometry. This does NOT say all polarization-resolved inter-node transfer is invariant.

Now add independently calibrated positive bridge spring k24 with Q24=I. This creates precisely one additional triangle 0-2-4-0. Its ordered Wilson product has real part cos(theta), because Re(i conjugate(i cos theta+j sin theta))=cos(theta). In Tr K³, walks with repeated vertices contribute only fixed diagonal blocks and Q_ij Q_ij^T; old triangles have fixed real holonomy. The new triangle has six directed rooted traversals, each trace -4 k02 k04 k24 cos(theta). Thus the exact independently measurable sixth frequency moment difference is
sum_j [omega_j(theta)^6-omega_j(0)^6] = -24 k02 k04 k24 (cos(theta)-1),
with all 20 frequencies counted including polarization multiplicity. This is exact at any positive bridge stiffness (no weak-coupling limit). Both networks have the same quaternionic multiplicity protection. The cross-link makes a mixed holonomy visible without lifting that degeneracy. This isolates connectivity from noncommutativity, not a new prime or zeta law. Comparing theta and pi-theta also separates equal commutator magnitudes from different mixed Wilson traces. The count of physical modes remains finite; the lossless nonzero central impulse cannot satisfy the arithmetic infinite-time L² tail, and no logarithmic arithmetic spectrum is generated independently here.

Physical discriminator: calibrate the two pure-imaginary bond rotations, positive traps and scalar springs; sweep relative angle, measure all polarization-resolved mode frequencies and central impulse after a calibrated kick, then insert the known bridge spring and measure the sixth moment. No matching to a zeta target. Compare flat, power-law and random positive stiffness profiles with matched nominal bond sum. Need measure generalized coordinate masses, edge orientation, damping, transducer work and spectral overlap; an experimental central port may not observe all frequencies, so full modal acquisition or multiple probes is needed for the moment. The bridge changes total scalar stiffness compared with no bridge, but the angular comparison at each bridge value holds that stiffness fixed. Finite precision, high moment sensitivity to high modes and possible unresolved degeneracy limit laboratory inference.

## Executed certificate

Local container Python/NumPy/SciPy with OPENBLAS_NUM_THREADS=1, exit 0. 45 eigensystems, 135 central complex resolvent solves, 45 independently integrated Hamiltonian trajectories compared to spectral propagation. Three scalar weight profiles, five angles, three bridge factors. All assertions passed. Maximum no-bridge eigenvalue discrepancy 8.881784197001252e-15, no-bridge central resolvent discrepancy 2.1544120232613906e-16, sixth-frequency-moment discrepancy 5.002220859751105e-12, energy absolute drift 7.112255229202447e-11, trajectory discrepancy 2.4928170638816027e-11. Minimum across all preparations of peak other-node kinetic energy divided by initial energy 0.6636491358981067. Therefore central spectral invariance is not simply absence of inter-node energy exchange. Finite trajectory and frequency samples, no certified numerical enclosure or laboratory validation. One seed, analyst-selected ideal graph, angles and stiffness profiles. No CI replay claimed.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(127)
def L(q):
 a,b,c,d=q
 return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
E=np.eye(20); P=E[:,:4]; I=np.eye(4); edges=[(0,1),(1,2),(0,2),(0,3),(3,4),(0,4),(2,4)]
times=np.linspace(0,12,1201); angles=[0,np.pi/6,np.pi/2,5*np.pi/6,np.pi]; U=L([0,1,0,0]); maxspec=maxport=maxmoment=maxenergy=maxtraj=0.; minarrival=1.; nc=nr=nt=0
for profile in ['flat','power','random']:
 w={'flat':np.ones(7),'power':(1+np.arange(7))**(-.65),'random':rng.uniform(.3,1.7,7)}[profile];w*=7/w.sum()
 traps=1+np.arange(5)/5
 for bridge in [0.,.25,1.]:
  ref=None
  for th in angles:
   V=L([0,np.cos(th),np.sin(th),0]); K=np.diag(np.repeat(traps,4)); Ws=[I,I,U,I,I,V,I]
   ww=w.copy();ww[-1]*=bridge
   for (i,j),a,Q in zip(edges,ww,Ws):
    D=E[4*i:4*i+4]-Q@E[4*j:4*j+4];K+=a*D.T@D
   lam,Q=eigh(K);nc+=1;assert np.max(np.ptp(lam.reshape(-1,4),axis=1))<1e-11
   Gs=np.array([P.T@np.linalg.solve(K+s*s*E,P) for s in [.3+.2j,.1+1.4j,1+3j]]);nr+=3
   moment=np.sum(lam**3)
   if ref is None:ref=(lam,Gs,moment)
   target=-24*ww[2]*ww[5]*ww[6]*(np.cos(th)-1)
   de=abs(moment-ref[2]-target);maxmoment=max(maxmoment,de);assert de<1e-8
   if bridge==0:
    ds=max(abs(lam-ref[0]));dg=np.max(abs(Gs-ref[1]));maxspec=max(maxspec,ds);maxport=max(maxport,dg);assert ds<1e-11 and dg<1e-11
   z0=np.r_[np.zeros(20),P[:,0]]
   sol=solve_ivp(lambda t,z:np.r_[z[20:],-K@z[:20]],(0,12),z0,t_eval=times,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success;nt+=1
   x,v=sol.y[:20],sol.y[20:]; e=.5*(np.sum(v*v,axis=0)+np.sum(x*(K@x),axis=0));de=max(abs(e-.5));maxenergy=max(maxenergy,de);assert de<1e-8
   xs=Q@((Q.T@P[:,0])[:,None]*np.sin(np.sqrt(lam)[:,None]*times)/np.sqrt(lam)[:,None]);dt=np.max(abs(xs-x));maxtraj=max(maxtraj,dt);assert dt<1e-8
   minarrival=min(minarrival,np.max(np.sum(v[4:]**2,axis=0)))
   if bridge==0:
    if th==0: xref=x[:4].copy()
    else: assert np.max(abs(x[:4]-xref))<1e-8
  if bridge>0:assert abs(moment-ref[2])>1e-3
print('eigensystems',nc,'resolvents',nr,'trajectories',nt,'maxspec',maxspec,'maxport',maxport,'maxmoment',maxmoment,'maxenergy',maxenergy,'maxtraj',maxtraj,'minarrival',minarrival)
~~~

RESUME HERE: manager to independently audit Schur reduction and sixth moment. No arithmetic signed estimate paid. Next distinct physical question: does independently evolving bond holonomy with a finite reaction torque yield stable relative orientation, rather than static engineered holonomy? Avoid repeating P-Z121–124 two-axis rotor mechanism or manager M47 centrifugal family; require independently defined loop stiffness/kinetic metric and observable before proceeding. No routine user notification; previous evidence and schedules unchanged.
