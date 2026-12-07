# P-Z121 — 2026-12-07 — Noncommuting reciprocal pumps: principal-angle degeneracy protects collective rank

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian result. P1/G1 OPEN. Manager audit requested via this owned file. Preflight root AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, opening research state 91e1c96f, opening old log 4fccb595, BOARD 84860041 through M128, ZERO_EXCLUSION 9dcabf1b, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c, URT_SPIRALS bf50a2e6. P-Z120 exact note via commit 30d8b1a76f39789bc5bd8d8ee3e9537c516bcd82: one common scalar stiffness protects rank two. M83 concerns ordered propagating wave dwell, not the following autonomous mechanical two-pump system. Searched main files for two pumps, principal angles, noncommutation and projection overlaps; auxiliary records and full historical conversations not exhaustively recovered. Canonical geometry is established two-projection theory, e.g. https://doi.org/10.1016/j.jmaa.2013.09.024 section 2.1; no novelty claim. Separate RH project only; no edits to old state/queue, registry, manager board, schedules, gates or protected workflows.

## Independently specified conservative model

In mass-normalized coordinates x in R^(2m), pumps q,r with momenta b,d and common positive bare receiver stiffness w², take

E = (|v|²+w²|x|²+b²+d²+Om1² q²+Om2² r²+g q² x^T P x+g r² x^T Q x)/2,

where P,Q are fixed real orthogonal projections, g>=0, all bare frequencies positive. Scale time by 1/omega_ref, displacement by L and energy by m_eff L² omega_ref²; g in physical units corresponds to quartic coefficient m_eff omega_ref²/L². Hamilton equations x''=-(w² I+g q² P+g r² Q)x, q''=-(Om1²+g x^T P x)q and similarly for r,Q. Exact conservation by differentiation; positive compact energy sublevels ensure global solutions. Receiver bare energy B changes by B'=-g v^T(q²P+r²Q)x; complementary energy changes by -B'. No external drive, fitted constants, primes or zeta amplitudes.

Use m two-coordinate receiver cells, P block diag diag(1,0), Q blocks [[c_j²,c_j s_j],[c_j s_j,s_j²]], c_j²+s_j²=1, 0<=c_j,s_j<=1. Both spectra consist of m ones and m zeros. Commutator has off-diagonal entries +/-c_j s_j on each block, so squared Frobenius norm=2 sum_j c_j²(1-c_j²). For all identical principal angles (c_j=c), P and Q are I_m tensor fixed 2x2 matrices, yet are noncommuting for 0<c<1. Write receiver component columns u,z in R^m. S=span{u(0),z(0),u'(0),z'(0)}. The pair of projections onto S-perp solves a homogeneous two-component linear ODE with zero data along the actual autonomous pump history, hence vanishes identically. Thus rank of [u(t1)...u(tM),z(t1)...z(tM)] is at most 4 and full receiver trajectory lies in S tensor R², dimension <=8, however large m, even though pumps can exchange energy. More generally split cells by distinct angles; each group has the same bound with its own S, total full trajectory rank <=sum_groups 2 min(m_group,4). This is a bound on spatial directions, not a count of scalar Fourier frequencies or proof of spectral decay. It requires the fixed material geometry and equal bare frequencies, not merely conservation. Two-projection theorem explains why the noncommuting algebra is reducible; within the prescribed block model the proof is elementary.

Match noncommutation magnitude by setting a=3/16 and c_j²=(1-sqrt(1-4t_j))/2 with t_j=a+.05 f_j, mean f=0, max |f|=1. Identical angles t=a and all three heterogeneous controls have exactly ||[P,Q]||_F²=2ma and identical separate coupling eigenvalues, but the heterogeneous models no longer have the same S protection. This does not assert all heterogeneous preparations leak or that total energy alone controls leakage. At q=r=0 the initial energy is identical for all models with same initial x,v,b,d. Taylor derivative x^(4)(0)=w^4 x0-2g(b0² P+d0² Q)x0. Let D project onto S-perp, acting on both receiver component columns. Terms involving x0 and P x0 vanish under D; projected x(t) begins with -g d0² D Q x0 t^4/12+O(t^5). This is an independent small-time spatial leakage prediction using a calibrated static stiffness map, not a fit to observed frequencies.

## Falsifiable measurement and scope

Use two elastic pump elements reciprocally changing two rank-one stiffness directions in each of m nominally degenerate two-axis receiver cells. Independently calibrate the projectors (angles and spectra), use matched pump velocities with initially zero pump positions, measure both displacement components, pump positions and velocities. Compare repeated equal angles with different angles at equal commutator norm; use flat, linear, power-law and randomized geometry controls. Form the initial S from measured displacement and velocity, project later data onto S-perp, and measure fifth singular value of concatenated component data and bare receiver energy. Equal angles predict zero projected displacement and fifth singular value at all times; heterogeneous controls can show leakage starting at order four, measurable after subtracting calibrated sensor noise. Energy exchange alone does not establish independent channels. Sensor mixing, losses, pump asymmetry, unequal bare modes or time-dependent coupling geometry may invalidate exact protection. No actual laboratory apparatus tested. Model geometry and numerical preparation are investigator choices, not fundamental constants. Noncommutation strength, separate stiffness spectra and total energy do not uniquely select collective rank. No independently generated arithmetic spectrum, no H(s) cancellation estimate. Neither general RH-physics hypothesis nor possible scalar prime-like lines excluded.

## Executed local certificate

Executed /tmp/pz121.py with OPENBLAS_NUM_THREADS=1 in container Python/NumPy/SciPy. 15 full reciprocal nonlinear trajectories (five geometry profiles, three matched initial states) plus 15 short-time trajectories. DOP853 t=0..65 with 3251 points, tolerances 2e-11/2e-13, max step .07. Short time .04 requested rtol 2e-14, SciPy warned and clamped to 2.220446049250313e-14; atol 2e-16, max step .002. All assertions passed. Equal/commuting max projected relative Frobenius norm 1.9339844984108802e-15; fifth/first singular ratio <=1.1044656666987307e-15. Distinct angles minimum leakage .07763525002428351 and minimum fifth/first ratio .04883060194636936. Max sampled relative energy drift 1.574074204313547e-12. Minimum receiver energy excursion divided by E .07950402413753456. Max relative early-time derivative error .03494724546068875 (finite time, not a rigorous error bound); protected projected fourth derivative absolute numerical error <=3.910001090981352e-9. Commutator squared norm 3.75 for all noncommuting models, 0 commuting. Matched initial energies 1.99125, 2.335115625, 2.7269625. No independent solver, CI or lab verification. Exact rank result independent of sampled integration.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(121)
m=10; n=2*m; w=1.; g=.9; om=np.array([1.2,1.43]); ts=np.linspace(0,65,3251)
P=np.diag(np.tile([1.,0.],m)); eye=np.eye(n)
a=3/16
raws=[np.linspace(-1,1,m),np.arange(1,m+1,dtype=float)**(-.7),rng.uniform(-1,1,m)]
def projector(t):
 c=np.sqrt((1-np.sqrt(1-4*t))/2); s=np.sqrt(1-c*c)
 B=np.zeros((n,m)); B[::2]=np.diag(c); B[1::2]=np.diag(s)
 return B@B.T
models=[('commuting',projector(np.zeros(m))),('equal',projector(np.full(m,a)))]
for name,raw in zip(['linear','power','random'],raws):
 d=raw-raw.mean(); d/=np.max(abs(d)); models.append((name,projector(a+.05*d)))
counts=0; emax=0.; leak_equal=0.; leak_min=1.; rank_equal=0.; rank_min=1.; min_exchange=1.; cm=[]; early=[]
for name,Q in models:
 assert np.linalg.norm(Q@Q-Q)<1e-12 and abs(np.trace(Q)-m)<1e-12
 c2=np.linalg.norm(P@Q-Q@P)**2;cm.append(c2)
 assert abs(c2-(0 if name=='commuting' else 2*m*a))<1e-12
 for rep in range(3):
  rr=np.random.default_rng(500+rep)
  x=rr.normal(size=n); x*=1.1/np.linalg.norm(x)
  v=rr.normal(size=n); v*=.8/np.linalg.norm(v)
  pumpv=np.array([.9,1.15])*(1+.15*rep)
  y0=np.r_[x,v,0.,0.,pumpv]
  S=np.column_stack([x[::2],x[1::2],v[::2],v[1::2]])
  U,_=np.linalg.qr(S); D=np.eye(m)-U@U.T
  def rhs(t,y):
   X,V,q,b=y[:n],y[n:2*n],y[-4:-2],y[-2:]
   A=P@X; B=Q@X
   return np.r_[V,-w*w*X-g*(q[0]**2*A+q[1]**2*B),b,-om**2*q-g*q*np.array([X@A,X@B])]
  def energy(Y):
   X,V,q,b=Y[:n],Y[n:2*n],Y[-4:-2],Y[-2:]
   return .5*(np.sum(V*V+w*w*X*X,axis=0)+np.sum(b*b+om[:,None]**2*q*q,axis=0)+g*(q[0]**2*np.sum(X*(P@X),axis=0)+q[1]**2*np.sum(X*(Q@X),axis=0)))
  sol=solve_ivp(rhs,(0,65),y0,t_eval=ts,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.07);assert sol.success
  Y=sol.y; X=Y[:n]; V=Y[n:2*n]; E=energy(Y); drift=max(abs(E/E[0]-1));emax=max(emax,drift);assert drift<1e-8
  M=np.concatenate([X[::2],X[1::2]],axis=1); leak=np.linalg.norm(D@M)/np.linalg.norm(M); sig=np.linalg.svd(M,compute_uv=False); rat=sig[4]/sig[0]
  bare=.5*np.sum(V*V+w*w*X*X,axis=0); ex=np.ptp(bare)/E[0];min_exchange=min(min_exchange,ex);assert ex>.005
  if name in ['equal','commuting']:
   leak_equal=max(leak_equal,leak);rank_equal=max(rank_equal,rat);assert leak<1e-10 and rat<1e-10
  else:
   leak_min=min(leak_min,leak);rank_min=min(rank_min,rat);assert leak>1e-3 and rat>1e-4
  dx4=-2*g*pumpv[1]**2*(Q@x); pred=np.column_stack([D@dx4[::2],D@dx4[1::2]])
  z=solve_ivp(rhs,(0,.04),y0,t_eval=[.04],method='DOP853',rtol=2e-14,atol=2e-16,max_step=.002).y[:n,-1]
  est=24*np.column_stack([D@z[::2],D@z[1::2]])/.04**4
  er=np.linalg.norm(est-pred)
  if name not in ['equal','commuting']:
   rel=er/np.linalg.norm(pred);early.append(rel);assert rel<.15
  else: assert er<1e-7
  counts+=1
  print(name,rep,'E',E[0],'comm2',c2,'leak',leak,'fifth ratio',rat,'exchange',ex,'drift',drift,'early absolute',er)
print('counts, max drift, max protected leak, max protected ratio, min broken leak, min broken ratio, min exchange, max early relative',counts,emax,leak_equal,rank_equal,leak_min,rank_min,min_exchange,max(early))
~~~

RESUME HERE: P1/G1 OPEN. Noncommuting fixed stiffness and ordinary conservation are insufficient to force independent collective modes; the observed rank gain uses prescribed geometry and does not establish arithmetic emergence. Not a new fundamental discovery or decisive broad falsification; no notification. Manager audit requested: verify invariant multiplicity subspace, energy matching and Taylor derivative, and distinguish spatial rank from spectral count. Next: stop fixed projection variations; investigate a genuinely autonomous changing coupling geometry with rotor inertia and reaction torque, first check cone energy rotor and manager scattering torque records to avoid duplicating them. Seek a calibrated distribution of actual recurrence events not merely controllability or imposed principal angles. No schedule or old project changes.
