# PA130 — Independent M130 audit and equilibrium collision-flux spectral cusp
2026-12-07. REVIEW + scoped THEOREM / physical discriminator. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595 (state/log partially inspected), protocol ca67d897, continuity 61459cfd, BOARD 174778472e289b41d20dbe7913deee937de863c4 (M130), OBLIGATIONS 3c88d0de, PA129 d9e75cb1dca1b313440d0b3b37a1f6125b9baeda. Root CI cb049eea PASS at cdaba11, unrelated to this result. Recovered current conversation includes PA119–129 and user reversal of physics/RH priorities. Board searched for collision flux, stationary collision spectra and correlation cusp; M75 finite mean collision clock and PA129 higher cumulants relevant but do not establish this cusp. Full historical transcripts, auxiliary files and literature priority not established. No native gates, queues or protected files changed.

## Independent review of M130: ACCEPT scoped analytical result

Pair momentum conservation and reversal of relative velocity give w'=w-2(w·n)n with n proportional to e_i/sqrt(m_i)-e_j/sqrt(m_j). n·sqrt(m)=0, so this is a reflection in the two-dimensional COM plane preserving the mass-weighted kinetic energy. For unit tangent angle beta modulo pi, reflection is theta'=2 beta-theta modulo 2pi. In the board's orthonormal basis n=(-sin beta,cos beta), consistent with its atan2 convention. Signed word c_n=-c_(n-1)+e_i follows by induction; sum c_n=(1-(-1)^n)/2; an even zero word returns velocity, not necessarily position. For integer q>=1, all beta in (pi/q)Z imply the stated at-most-2q orbit and conserve J=cos(q theta); the grid is necessary and sufficient for J to be invariant for EVERY incoming angle at every contact (cosine equality on an open angular interval extends identically). The weaker I_q=cos(2q theta) allows half-grid axes, as M130 correctly states. For J the Lipschitz word bound is 2q|sum c_i delta_i|, and for I_q it is 4q times that sum. No density theorem for actual itineraries. Dot product of adjacent normals with common middle mass b m equals -1/(1+b) when the outer masses equal m; interior triangle angle is acos(1/(1+b)), outer two equal (pi-alpha)/2. Rational examples q=3,8,10 and controls correct. They are calibrated mass ratios, not autonomous selection. M130's trajectories not replayed; independent equilibrium quadrature below is a different observable and not another long trajectory scan.

## Exact physical discriminator: infinitesimal detuning makes the second spectral moment infinite in the ideal impact model

Consider the same three hard points, fixed circular order, free length ell>0, positive masses, COM momentum zero and E>0. Prepare the invariant microcanonical probability: gaps g_i>=0 with sum g_i=ell uniformly on simplex, independent velocity angle theta uniform on [0,2pi). Translation can be integrated out. The mass-weighted canonical volume transformation and gap-coordinate Jacobian are constant; fixed-energy shell in the COM plane is uniform in angle. Free flight and specular reflections preserve this measure by Hamiltonian phase-volume/flux conservation. Exclude simultaneous/triple contacts and endpoint ambiguity, null for this measure. No ergodicity assumption.

Let a_i=e_i/sqrt(m_i)-e_(i+1)/sqrt(m_(i+1)), n_i=a_i/||a_i||, U_i=sqrt(2E)||a_i||, and V=max U_i. Before reflection, gap closing speed c_i=w·a_i=U_i sin(theta-beta_i), positive for incoming contact. Each gap has density 2(ell-g)/ell^2. Consequently mean flux of contacts of type i is lambda_i=2 U_i/(pi ell), because the angular mean of positive sine is 1/pi. The angle u=theta-beta_i at incoming contacts is distributed with density sin(u)/2 on (0,pi). This is a flux-weighted ensemble law, not uniform sampling of collision angles.

Set J(theta)=cos(q theta) with q a positive integer and fixed tangent reference as in M130. At a contact of type i the jump is
Delta J=cos(q(beta_i-u))-cos(q(beta_i+u))=2 sin(q beta_i) sin(q u).
Then mean squared jump per event is (8 q^2/(4q^2-1)) sin^2(q beta_i), since integral_0^pi sin(u) cos(2qu) du=-2/(4q^2-1). Define the exact physical inverse-time coefficient
D_q = [8 q^2/(4q^2-1)] sum_i lambda_i sin^2(q beta_i).
For a finite physical time t>0, the stationary mean-square increment satisfies
E[(J(t)-J(0))^2] = D_q t + O(t^2).
Proof, including the rare multiple-contact error: for fixed initial angle write s_i=max(c_i,0), S=sum s_i. Until the first hit gaps decrease linearly. For tS<=ell, the simplex survival probability equals (1-t S/ell)^2 by translating gaps by t s_i. Its wall-i first-hit density at time h is 2 s_i(1-h S/ell)/ell: a strip of width s_i dh next to that face in the remaining translated simplex. Hence the expectation of squared first jump, taking zero if no hit, is exactly
F(t)=t D_q - t^2 M_q,
M_q = E_theta sum_i [2 s_i/ell] (Delta J_i)^2 S/(2ell).
Here 0<=M_q<=3V D_q/(2ell). At least two successive contacts require distinct walls (a reflected closing speed reverses, free flight cannot immediately hit same wall). Initial gaps of those two walls must both be <=Vt because |g'_i|<=V at all noncontact times by energy conservation and gaps continuous. For 2Vt<=ell each such pair has probability 2(Vt/ell)^2 by integrating constant simplex density; union bound over three pairs gives <=6(Vt/ell)^2. Squared differences of J lie in [0,4], hence |E[(J(t)-J(0))^2]-F(t)| <=24(Vt/ell)^2. For t<=ell/(3V) this proves the claimed cusp with explicit error bound. No assumption of independent contact times or long-time mixing.

Let C(t)=E[J(t)J(0)]. Stationarity gives C(0)=1/2, mean zero, C even and C(0)-C(t)=D_q |t|/2+O(t^2). Its nonnegative finite spectral measure mu is defined by C(t)=integral exp(i omega t) mu(domega), angular frequency in physical inverse-time units. Existence follows from positive definiteness and continuity (bounded J and almost surely no collision at fixed time). If integral omega^2 mu(domega) were finite then 2(C(0)-C(t))<=t^2 integral omega^2 mu(domega), from 2(1-cos x)<=x^2. Thus:
* Exactly on the rational grid D_q=0, J is invariant, mu=(1/2) delta_0 and second spectral moment zero.
* Off the grid D_q>0 (every lambda_i>0), so integral omega^2 mu(domega)=infinity, however small the nonzero detuning. No claim of continuous spectrum, exact pointwise tail or individual frequencies.
* For beta_i=b_i pi/q+delta_i and small delta, D_q=[8q^4/(4q^2-1)] sum lambda_i delta_i^2+O(sum lambda_i q^4 delta_i^4) for fixed q (constant may depend on q); thus the finite-time local observable weakens quadratically while the full ideal spectral second moment changes discontinuously. At fixed masses D_q scales as sqrt(E)/ell.

This is an exact falsification of interpreting the appearance of unbounded high-frequency second spectral weight as an arithmetic transition: it occurs for generic arbitrarily small geometric perturbation in a conservative model without any primes or zeta. It is not a falsification of the broad RH physical-law hypothesis, nor of a particular smooth-contact model. No logarithmic temporal hierarchy emerges. The singular second moment is caused by hard instantaneous jumps, not energy divergence (E is fixed).

Physical test: independently weigh three bodies, calibrate free length, launch repeat preparations at fixed COM energy with uniform allowed gaps and angle, image velocities and calculate J before/after short windows. Compare exact-grid null, nearby mass deviations, inverse-power and random controls, and independently vary E and ell. Estimate the slope of mean-square increments vs physical elapsed time and compare with measured per-contact flux and squared jump, using ensemble repetitions rather than assuming ergodicity. Finite contact time, triple hits, friction, measurement bandwidth and uncertainty in masses alter the ideal formula; smooth finite-stiffness velocities regularize the short-time cusp when J is a smooth velocity observable away from zero relative total speed. A finite-bandwidth experiment cannot prove an infinite second moment. Test the order of contact-duration and time-window limits; finite compliance is a separate next model. The ensemble and q are specified, not physically selected; no arbitrary fit.

## Executed independent numerical certificate
Local Python NumPy container, /tmp/pa130.py, exit 0. Direct incoming velocity reflection and physical flux quadrature, angular intervals split at grazing angles, orders 48 and 96. Seven M130 mass controls at (E,ell)=(1,1),(4,3); 28 quadratures and 84 first-window evaluations. No long trajectory duplication; F(t) computed by exact simplex integration, not claimed to simulate full multiple-hit trajectories. Max absolute formula discrepancy 1.0658141036401503e-14, max relative nonzero 2.426236671300122e-11, max first-window correction 0.03628136574684637. At E=ell=1 exact-grid slopes numerically 7.88e-31,6.14e-30,8.30e-30; detune minus/plus 1.41655012063e-7,1.41610416774e-7; power/random 3.55023165815,3.87775883816. At E=4 ell=3 all slope values scale by 2/3 as predicted. All assertions passed; floating-point quadrature tolerances not interval certificates. No independent CI or laboratory validation, no literature novelty claim.

Executed replay:
~~~python
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(130)
profiles=[('equal',1.,3),('rational8',np.sqrt(2)-1,8),('rational10',np.sqrt(5),10),('minus',np.sqrt(5)*(1-1e-4),10),('plus',np.sqrt(5)*(1+1e-4),10),('power',2**-1.5,10),('random',rng.uniform(.6,1.8),10)]
max_rel=max_abs=maxwin=0.; count=0
for name,b,q in profiles:
 for E,ell in [(1.,1.),(4.,3.)]:
  root=np.sqrt([1.,b,1.]); raw=[]
  for i in range(3):
   v=np.zeros(3);v[i]=1/root[i];v[(i+1)%3]=-1/root[(i+1)%3];raw.append(v)
  raw=np.array(raw);norm=np.linalg.norm(raw,axis=1);ns=raw/norm[:,None];ey=ns[0];ex=np.cross(ey,root);ex/=np.linalg.norm(ex)
  beta=np.arctan2(-ns@ex,ns@ey);rate=2*np.sqrt(2*E)*norm/(np.pi*ell)
  pred=np.sum(rate*8*q*q/(4*q*q-1)*np.sin(q*beta)**2)
  cuts=np.sort(np.r_[0.,2*np.pi,np.mod(beta,2*np.pi),np.mod(beta+np.pi,2*np.pi)])
  prev=None
  for order in (48,96):
   nodes,weights=leggauss(order);D=0.;M=0.;rnum=np.zeros(3)
   for lo,hi in zip(cuts[:-1],cuts[1:]):
    if hi-lo<1e-14:continue
    th=(hi+lo)/2+(hi-lo)/2*nodes;wt=weights*(hi-lo)/(4*np.pi)
    w=np.sqrt(2*E)*(np.cos(th)[:,None]*ex+np.sin(th)[:,None]*ey)
    closing=np.maximum(w@raw.T,0);S=closing.sum(axis=1);j0=np.cos(q*np.arctan2(w@ey,w@ex))
    for i in range(3):
     wr=w-2*(w@ns[i])[:,None]*ns[i];jr=np.cos(q*np.arctan2(wr@ey,wr@ex));flux=2*closing[:,i]/ell;integrand=flux*(jr-j0)**2
     D+=wt@integrand;M+=wt@(integrand*S/(2*ell));rnum[i]+=wt@flux
   assert np.max(abs(rnum-rate))<1e-11
   err=abs(D-pred);max_abs=max(max_abs,err)
   if pred>1e-12:
    max_rel=max(max_rel,err/pred);assert err/pred<1e-8
   else:assert D<1e-24
   if prev is not None:assert abs(D-prev)<1e-10
   prev=D;count+=1
   V=np.sqrt(2*E)*max(norm)
   for tau in (.02,.01,.005):
    t=tau*ell/V;first=D-t*M
    assert first>=-1e-20 and first<=D+1e-20
    assert D-first<=t*3*V/(2*ell)*D+1e-18
    maxwin=max(maxwin,abs(D-first))
  print(name,'E',E,'ell',ell,'slope',format(D,'.12g'),'rate',format(sum(rate),'.12g'),'first hit normalized at last t',format(first,'.12g'))
print('quadratures',count,'max_abs',max_abs,'max_rel_nonzero',max_rel,'max_first_window_correction',maxwin)
~~~

RESUME HERE / manager handoff: accept M130 within scope; distinguish collision flux from time samples, sharp J from I_q, angular recurrence from temporal recurrence, and ultraviolet hard-impact artifacts from a true arithmetic spectrum. For manager's planned smooth contact model demand independent finite contact duration and short-time window crossover (verify positive Hamiltonian and stationary ensemble). Do not treat appearance of high-frequency weight as new fundamental physics. No broad RH result, no routine notification. All previous evidence, physical gates, workflows and schedules unchanged.
