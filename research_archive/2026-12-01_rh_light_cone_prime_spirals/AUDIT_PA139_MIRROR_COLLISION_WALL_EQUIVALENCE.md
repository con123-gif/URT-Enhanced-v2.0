# PA139 — head-on mirror collisions are exactly rigid-wall reflections
2026-12-07 | Independent audit | REVIEW AGREE with scoped M139 conservation and finite-window interpretation; additional exact control. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: AGENTS.md, initial portions of state/log/protocol/continuity, BOARD tail M139 commit 1821ac9cd30340fb7fa0f330eb0f00c07eefcc58, AUDIT tail, PA138 commit 385057505a98230009fa8d3e0b22c85b7de16ba6. Board searches for clamped, fixed wall, odd reflection, antisymmetric, half-chain, reflection wall, Dirichlet found related waveguide/mirror/boundary work but not this nonlinear packet equivalence. Recovered history search found earlier kernel/phase work and no direct evidence of this spring-chain result; incomplete old transcripts and auxiliary files. No literature priority claimed. Separate project overrides native queue; no native CI claim.

## M139 audit
For r_j=q_(j+1)-q_j, F(r)=r+b r^3, the acceleration of the combined displacement q^A+q^B minus the sum of separate accelerations is D[3b r^A r^B(r^A+r^B)], D f_j=f_j-f_(j-1). Thus applied nonlinear force minus acceleration of proposed superposition has precisely this sign. Exact conservation H and P and local current J_j=-(p_j+p_(j+1))F(r_j)/2 follow by telescoping. Pair setup p_B=-p_A reflected about j=0, on even periodic lattice (np.roll(-p[::-1],1) implements -p_(-j)); supports disjoint and equal kinetic energies, so pair has P=0, H=8. Isolated profile comparisons do not hold P fixed. Accept reported numerical scope, not an independent repeat of M139 trajectories; global quadratic departure is not nonlinear interaction energy; high profile correlation does not tag a carrier or prove asymptotic stability.

## Exact blind spot in the selected collision preparation
Let N=2M, periodic indices, even bond potential U with smooth force F=U' odd, bounded finite-energy trajectories (e.g. U=r²/2+b r⁴/4, b>=0), no external drive. Define reflection-sign involution (Sq)_j=-q_(-j), same for p. This is a symmetry of the full Hamiltonian: r_j(Sq)=r_(-j-1)(q), hence force transforms correctly. Initial q=0 and p_B=-p_A reflected implies S(q,p)=(q,p); uniqueness preserves it for all time. In particular q_0=p_0=q_M=p_M=0 identically. The positive half j=1,...,M-1 obeys precisely the same equations as an independent spring chain with two rigid clamped endpoints at 0 and M. Conversely any such half-chain trajectory extends by odd reflection to the full ring. No approximation or integrability assumption; applies at any amplitude and contact time for this smooth model. The negative half is determined by symmetry, not an independent channel. For each side allocate all bonds lying in that half, interior kinetic energies and half of the two shared endpoint kinetic energies. Define
  E_R=sum_(j=1..M-1) p_j²/2 + sum_(j=0..M-1) U(r_j) +(p_0²+p_M²)/4.
Then E_L=H-E_R and exact
  E_R'=-p_0(F(r_0)+F(r_(-1)))/2 + p_M(F(r_M)+F(r_(M-1)))/2.
This follows by direct summation, splitting endpoint kinetic power equally. For odd reflection both endpoint velocities vanish, so E_R=E_L=H/2 forever; the endpoint forces balance and no physical work is done through the mirror sites. Full dynamics and all local observables are exactly equivalent to a single packet reflecting from a rigid wall in the half-domain. Therefore M139's head-on preparation cannot distinguish elastic passage of independently identifiable carriers from a wall reflection. This does NOT contradict M139's window retention, supersonic peak or nonlinear-superposition residual, and does not prove a real microscopic packet is reflected rather than transmitted: no tagged identity exists in the selected symmetric field. For an independent-carrier scattering test, break the mirror symmetry while retaining both input energies, total momentum and initial site energies, and measure cross-midplane net energy via the exact ledger. Note that zero net energy transfer would not in general prove no exchange of individual packets. In a ring the ledger includes both cuts; for a long line before remote returns only the center term is relevant.

Physical units: displacement ell, pitch a, time sqrt(m/K), energy K ell²; flux unit K ell² sqrt(K/m). No prime, golden ratio or spectral fit. Experimental discriminator: independently calibrate reciprocal nonlinear springs, record boundary velocity and force for mirrored kicks versus a clamped half-chain; then change a complete signed velocity pair on one side without altering local kinetic energy or momentum. Measure both cut fluxes and energy partition. Damping, asymmetric hardware, finite resolution and imperfect symmetry limit the rigid-wall prediction. This is a falsification of using this specific symmetric scattering setup as an identification of independent transmission, not of RH-as-physics generally.

## Executed local control (distinct from M139's long-packet formation experiment)
Container Python NumPy/SciPy /tmp/pa139.py, OPENBLAS_NUM_THREADS=1, exit 0. 24 full DOP853 integrations (three velocity envelopes, two b, odd/broken, two tolerances), six independent clamped half integrations, 141 times over [0,14], N=64. Each profile has pair H=4, P=0, both half energies 2; equal pointwise initial velocity squares for odd and broken preparations, zero strain. Broken phase flips a whole zero-sum pair on one side; choice and random seed investigator-selected. These are short pulse controls, not matched M139 long carrier profiles, and do not independently establish a soliton collision. All assertions passed. Max symmetry error 0, full/half state error 7.895462061924263e-12, absolute energy drift 2.1261215010781598e-11, momentum drift 6.4254157550180935e-15, integrated flux ledger discrepancy 1.0630163416180949e-11, two-tolerance half-energy discrepancy 8.849667665344896e-10. Broken half-energy maximum excursions (units K ell²), final differences:
flat b=0 .7024390048783193,-.7024390048783193; b=1 .7987290435759407,-.7959366041454656
power b=0 .2698618119045393,-.2640972201654046; b=1 .4698260888030863,-.4698260888030863
random b=0 .712410419156698,-.712410419156698; b=1 .9062800535992306,-.9062800535992306.
Harmonic broken controls also exchange energy, so energy transfer alone is not nonlinear carrier transmission. No explicit remote-cut isolation in this test (both cuts included), certified integration bound, laboratory or independent CI replay.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=64; M=N//2; j=np.arange(N); mir=(-j)%N
T=np.linspace(0,14,141)
rng=np.random.default_rng(139)
profiles={'flat':np.array([1.,-1,1,-1,1,-1]), 'power':np.repeat(np.arange(1,4,dtype=float)**-2,2)*np.tile([1.,-1.],3),'random':np.repeat(rng.uniform(.25,1.25,3),2)*np.tile([1.,-1.],3)}
maxsym=maxwall=maxdr=maxmom=maxledger=maxref=0.;rows=[]
for name,v in profiles.items():
 v=v*2/np.linalg.norm(v); L=np.zeros(N); L[-np.arange(4,10)]=v
 a=L-L[mir]; c=a.copy();c[6:8]*=-1
 assert np.array_equal(a*a,c*c) and abs(a.sum())<1e-14 and abs(c.sum())<1e-14
 assert np.array_equal(a,-a[mir]) and not np.array_equal(c,-c[mir]) and not np.array_equal(c,c[mir])
 for b in [0.,1.]:
  def full(p0,tol):
   def rhs(t,y):
    q,p=y[:N],y[N:2*N];r=np.roll(q,-1)-q;f=r+b*r**3;F=-p[0]*(f[0]+f[-1])/2+p[M]*(f[M]+f[M-1])/2
    return np.r_[p,f-np.roll(f,1),F]
   s=solve_ivp(rhs,(0,T[-1]),np.r_[np.zeros(N),p0,0.],t_eval=T,rtol=tol,atol=tol/100,method='DOP853',max_step=.08);assert s.success
   q,p,z=s.y[:N],s.y[N:2*N],s.y[-1];r=np.roll(q,-1,axis=0)-q;U=r*r/2+b*r**4/4;K=p*p/2;H=(K+U).sum(0);R=K[1:M].sum(0)+U[:M].sum(0)+(K[0]+K[M])/2
   return q,p,R,z,max(abs(H-H[0])),max(abs(p.sum(0))),max(abs(R-R[0]-z))
  def half(p0,tol):
   def rhs(t,y):
    q,p=y[:M-1],y[M-1:];r=np.diff(np.r_[0.,q,0.]);f=r+b*r**3;return np.r_[p,np.diff(f)]
   s=solve_ivp(rhs,(0,T[-1]),np.r_[np.zeros(M-1),p0[1:M]],t_eval=T,rtol=tol,atol=tol/100,method='DOP853',max_step=.08);assert s.success;return s.y
  for label,p0 in [('odd',a),('broken',c)]:
   coarse=full(p0,1e-9);fine=full(p0,1e-12);q,p,R,z,dr,mo,le=fine
   maxdr=max(maxdr,dr);maxmom=max(maxmom,mo);maxledger=max(maxledger,le);ref=max(abs(coarse[2]-R));maxref=max(maxref,ref)
   assert dr<1e-8 and mo<1e-12 and le<1e-8 and ref<1e-7
   if label=='odd':
    sy=max(np.max(abs(q+q[mir])),np.max(abs(p+p[mir])));wall=np.max(abs(np.r_[q[1:M],p[1:M]]-half(p0,1e-12)));maxsym=max(maxsym,sy);maxwall=max(maxwall,wall)
    assert sy<1e-10 and wall<1e-9 and max(abs(R-R[0]))<1e-8
   else:
    ex=max(abs(R-R[0]));assert ex>1e-4;rows.append((name,b,ex,R[-1]-R[0]));print(name,b,'max half exchange',ex,'final',R[-1]-R[0])
print('max symmetry, wall, energy, momentum, ledger, refinement',maxsym,maxwall,maxdr,maxmom,maxledger,maxref)
~~~

RESUME HERE / manager handoff: accept scoped M139 carrier formation evidence; symmetric collision contains exact rigid-wall equivalence, so no independently identifiable transmission from that setup. Do not repeat long pulse runs. If studying independent recurrence, test distinct incident carriers or non-mirror matched controls with an actual port ledger, distinguish passage from phase and radiative differences. Conventional symmetry result, not a broad fundamental discovery; no routine notification. Previous files, schedules, gates and workflows unchanged.
