# PCE71 — signed local energy flux is not wave-action flux

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped conservation identities and counterexample; local certificate executed. P1/G1 OPEN. Manager audit requested via this owned note. No user-facing discovery notification: generic model result, not arithmetic-specific physics. Preflight read AGENTS, latest BOARD M75 (explicit cone-energy handoff: reciprocal vertex current cancellation and finite local flux), CONE_ENERGY main Hessian tail, PCE70 commit 0bc5788326ddae9b4cd033349d4a6a34e65d6220, old state/log/protocol/continuity beginnings, CI summary PASS 4e63fa2 at 21:35 UTC (not verdict on this work). Board searched for M²/P, anticommutator, local energy current, two-hop and cut flux; no matching prior identity found there. Historical transcripts and all auxiliary notes not exhaustively reconciled. No old queue, gate, registry, schedule or workflow edits.

## Exact native identity, with a specified local energy convention

Use the PCE70 two-rail wave-rotor Hamiltonian, in the frame without the immaterial common wave phase. Let psi_j=(b_j,c_j), W real symmetric nonnegative hopping matrix with zero diagonal, D=diag(W1), L=D-W, h_j=g[[-cos q_j, i sin q_j],[-i sin q_j,cos q_j]], M=L tensor Id_2+direct sum h_j. The Hamiltonian is H=psi* M psi+sum p_j²/(2I); i psi_dot=M psi, q_dot=p/I, p_dot=-psi_j* h'_j psi_j. Norm A=psi*psi conserved. Reduced units hbar=1; dimensional energy current restores 1/hbar in the M² expression and action current restores 1/hbar in the M expression. Hopping frequency units and rotor inertia as in PCE70; not calibrated physical units.

For any fixed vertex subset S, P projects on both rails in S. Adopt equal bond-energy partition E_S=psi*{P,M}psi/2+sum_{j in S} p_j²/(2I). This is a convention, not a unique microscopic energy density; E_S may be signed. Differentiate exactly along the nonlinear trajectory. Explicit q dependence gives sum_{j in S} psi_j* h'_j psi_j qdot_j, which cancels kinetic-energy derivative locally without approximation. Remaining wave derivative is i psi*[M,{P,M}]psi/2 = i psi*[M²,P]psi/2. Thus

 dE_S/dt = Im sum_{j in S,k outside S} psi_j* (M²)_jk psi_k,
 dA_S/dt = 2 Im sum_{j in S,k outside S} psi_j* M_jk psi_k.

Pair currents are antisymmetric under swapping j,k. No rotor velocity or rotor momentum appears explicitly in the instantaneous flux, although past rotor motion affects psi,q. For j≠k,
 (M²)_jk = (W²)_jk Id_2 - W_jk[(D_j+D_k)Id_2+h_j+h_k].
Consequently the energy-density current has range two graph steps, while action current has range one. This is not instantaneous signaling between initially unexcited sites; half-bond energy changes via the intermediate site's wave derivative. A physical test must measure the specified bond energy convention, not infer energy flow from action alone.

For any cut, |E_dot| ≤ ||P M²(1-P)||_2 sqrt(A_S A_complement) ≤ A ||P M²(1-P)||_2/2. More locally only action on the two-step cut collars enters the first norm bound. For degree bounded by d_max, ||M||≤2 d_max+g, so total cut flux ≤ A(2 d_max+g)²/2. This all-time bound does not assume a uniform background or linear rotor dynamics. It is not a nontrivial thermodynamic bound for extensive A without further control of collar action.

Counterexample: choose two nonadjacent vertices j,k sharing a neighbor, initialize psi_j=(1,0), psi_k=(i,0), other waves zero, arbitrary q,p. Then A_dot_j=0 but E_dot_j=(W²)_jk>0. Reverse relative phase to reverse energy current; both signs have same initial occupation and same initial energy for fixed q,p. This falsifies inferring signed transport from norm/action or positive couplings alone. M -> M+κ Id changes E_S by κ A_S and energy flux by κ A_dot_S, so the zero-action/nonzero-energy counterexample is invariant to the global energy reference. In general energy-current comparisons require a common reference.

A useful causal extension, not numerically tested here: along any native solution treat the onsite blocks D_j Id+h_j(q(t)) as known time-dependent Hermitian matrices; remove them by local unitary interaction frames. Remaining edge block norms equal W_jk. Dyson series bounds the propagator block between vertices by sum_{m≥distance(j,k)} t^m (W^m)_jk/(m! t^0), with the first form simply sum t^m(W^m)_jk/m! (t≥0). In particular ≤ exp(d_max t)(d_max t)^distance/distance!. Hence rotor feedback cannot defeat finite-range wave tail suppression on bounded-degree finite graphs; |p_dot_j|≤g A_j also bounds the remote torque by integrated local action. No strict relativistic light cone or arithmetic spectrum inferred. For dense power-law hopping graph distance is one and this bound does not establish a spatial tail. Next test this bound against actual arrival-time and integrated torque data at growing graph distance with fixed local action and matched geometry; compare distance-based versus elapsed-clock statistics, no repeated resonance sweeps.

## Executed numerical certificate

Python NumPy/SciPy locally, OPENBLAS_NUM_THREADS=1. N=36, g=1, time 0..8, 321 samples, two inertias .2 and 2, ring/grid/seeded randomly weighted 4-regular graph/inverse-square dense ring (mean degree 1). Two preparations: two-site phase pair (action 2), and random broadband waves (action 36). Different graph/case draws; not matched across preparations, inertia comparisons share initial p rather than angular velocity or kinetic energy. 16 settings with 2 tolerances = 32 full native Hamiltonian integrations. Integrated all local energy/action currents as auxiliary ODEs; compared to energy/action computed independently from state. Independently formed full M² cut matrix and checked spectral norm bound and energy-reference covariance at every sampled state. First coarse run at rtol 2e-9 failed assertion on ring broadband; tightened both tolerances by factor 10 and reran from seed. Final assertions passed. Maximum local energy integral residual 3.52224472e-10, local action residual 2.52157184e-11, total conservation drift 4.48636683e-10, cut formula residual/bound excess 3.21964677e-15, energy reference covariance residual 6.27276009e-15; maximum coarse/fine discrepancy over cut observables 1.77606823359433e-7.

Initial one-vertex pure energy currents with zero action current: ring .25 (0,2), grid .125 (0,7), random graph .1915617859360992 (5,18). Dense inverse-square graph has direct bonds for all pairs, so no nonadjacent test; chosen pair (6,8) direct weight .07864850653346879. These are initial analytic checks, not experimentally observed remote signaling. Half-index cut diagnostics (peak absolute energy/action flux, delta energy/action):
ring pair .2: .379229,.292589; -.750419,-.429999
ring pair 2: .609476,.432142; -.766835,-.663699
ring broadband .2: .553199,.874251; -1.236391,-1.325745
ring broadband 2: 1.137015,.927483; 3.004692,.828824
grid pair .2: .066019,.144429; -.142128,-.252553
grid pair 2: .056195,.159510; -.139641,-.770312
grid broadband .2: 1.930412,1.330851; 3.145079,2.893586
grid broadband 2: 1.955499,1.356538; 5.648013,1.866484
random pair .2: .319454,.231679; -.340351,.365051
random pair 2: .651887,.161871; -.704377,-.155605
random broadband .2: 2.439894,2.404055; 3.311103,2.957633
random broadband 2: 4.577855,4.353210; 1.211471,2.481922
power pair .2: .001020,.003902; .003524,-.013124
power pair 2: .002501,.005679; .007840,-.018534
power broadband .2: .691982,.769784; .430295,1.622001
power broadband 2: 1.241085,.950617; 1.221452,.748098

Parameters and cut investigator-selected without fitting; cut does not separate every selected pair, hence half-cut numbers are distinct from the initial one-site counterexample. Finite simulations are not independent ensemble statistics. No laboratory or arithmetic tests, no claim of literature novelty (local energy continuity in lattice Hamiltonians is general). Physical prediction: phase-controlled two-site wave preparation with intermediate site initially empty, measure time derivative of assigned onsite plus half-link energy, rotor kinetic energy and wave occupation. Reversing relative phase reverses initial energy derivative, while occupation derivative remains zero. Use power-law direct coupling control and measure actual hopping weights; no fitted coefficient. Not a fundamental law or proof of RH.

## Reproduction (executed)

~~~python
import numpy as np, networkx as nx
from scipy.integrate import solve_ivp
N=36; rng=np.random.default_rng(711204); g=1.; idx=np.arange(N)
def graph(kind):
 if kind=='ring': W=nx.to_numpy_array(nx.cycle_graph(N))/2
 elif kind=='grid': W=nx.to_numpy_array(nx.grid_2d_graph(6,6,periodic=True))/4
 elif kind=='power':
  r=abs(idx[:,None]-idx);r=np.minimum(r,N-r);W=np.zeros((N,N));W[r>0]=r[r>0].astype(float)**-2;W/=W.sum(1)[0]
 else:
  W=nx.to_numpy_array(nx.random_regular_graph(4,N,seed=711204));R=rng.uniform(.8,1.2,(N,N));W*=(R+R.T)/2;W/=W.sum(1).mean()
 return W,np.diag(W.sum(1))-W

def run(L,I,z0,rtol):
 def apply(b,c,q):
  co=np.cos(q);si=np.sin(q)
  return L@b-g*co*b+1j*g*si*c,L@c+g*co*c-1j*g*si*b
 def terms(z):
  b,c,q,p,_,_=np.split(z,6);q=q.real;p=p.real
  mb,mc=apply(b,c,q);mmb,mmc=apply(mb,mc,q)
  E=(b.conj()*mb+c.conj()*mc).real+p*p/(2*I);A=abs(b)**2+abs(c)**2
  F=(b.conj()*mmb+c.conj()*mmc).imag;J=2*(b.conj()*mb+c.conj()*mc).imag
  return b,c,q,p,mb,mc,E,A,F,J
 def rhs(_,z):
  b,c,q,p,mb,mc,E,A,F,J=terms(z)
  return np.r_[-1j*mb,-1j*mc,p/I,g*np.sin(q)*(abs(c)**2-abs(b)**2)-2*g*np.cos(q)*np.imag(c.conj()*b),F,J]
 t=np.linspace(0,8,321); sol=solve_ivp(rhs,(0,8),z0,t_eval=t,method='DOP853',rtol=rtol,atol=rtol*.01);assert sol.success
 E0,A0=terms(z0)[6:8];errs=[]; drift=0.; bounderr=0.; obs=[]; shift=0.; cut=np.arange(N)<N//2
 for z in sol.y.T:
  b,c,q,p,mb,mc,E,A,F,J=terms(z); fe,fa=np.split(z,6)[4:];errs.append([max(abs(E-E0-fe.real)),max(abs(A-A0-fa.real))]);drift=max(drift,abs(E.sum()-E0.sum()),abs(A.sum()-A0.sum()))
  M=np.block([[L-np.diag(g*np.cos(q)),1j*g*np.diag(np.sin(q))],[-1j*g*np.diag(np.sin(q)),L+np.diag(g*np.cos(q))]])
  u=np.r_[b,c];P=np.r_[cut,cut];K=M@M; block=K[np.ix_(P,~P)]; val=np.vdot(u[P],block@u[~P]).imag
  cap=np.linalg.norm(block,2)*np.linalg.norm(u[P])*np.linalg.norm(u[~P]);bounderr=max(bounderr,abs(val)-cap,abs(val-F[cut].sum()))
  Q=M+.37*np.eye(2*N);sh=(u.conj()*(Q@(Q@u))).imag;shift=max(shift,max(abs(sh[:N]+sh[N:]-F-.37*J)))
  obs.append([F[cut].sum(),J[cut].sum(),E[cut].sum(),A[cut].sum()])
 err=np.max(errs,axis=0); assert max(err)<2e-7 and drift<2e-7 and bounderr<1e-12 and shift<1e-12, (err,drift,bounderr,shift)
 return np.array(obs),np.r_[err,drift,bounderr,shift]

if __name__=='__main__':
 errors=[];refs=[]
 for kind in ['ring','grid','random','power']:
  W,L=graph(kind)
  C=W@W;np.fill_diagonal(C,0);mask=(W==0)&(~np.eye(N,dtype=bool));a,b=np.unravel_index(np.argmax(np.where(mask,C,-1) if mask.any() else C),C.shape)
  u=np.zeros(N,complex);u[a]=1;u[b]=1j;v=np.zeros(N,complex);q=rng.uniform(-np.pi,np.pi,N);p=rng.normal(0,.3,N)
  if W[a,b]==0:
   expected=C[a,b]; M=L-np.diag(g*np.cos(q));assert abs((M@M)[a,b]-expected)<1e-12
   assert abs((u.conj()*(M@u)).imag[a])<1e-12
   assert abs((u.conj()*(M@(M@u))).imag[a]-expected)<1e-12
   print('PURE',kind,a,b,'energy',expected,'action',0.,flush=True)
  else: print('DIRECT',kind,a,b,'bond',W[a,b],flush=True)
  for case in ['pair','broadband']:
   if case=='pair': x,y=u,v
   else:
    x=rng.normal(size=N)+1j*rng.normal(size=N);y=rng.normal(size=N)+1j*rng.normal(size=N);norm=np.sqrt((np.vdot(x,x)+np.vdot(y,y)).real/N);x/=norm;y/=norm
   for I in [.2,2.]:
    z=np.r_[x,y,q,p,np.zeros(2*N)]
    a1,e1=run(L,I,z,2e-10);a2,e2=run(L,I,z,2e-12);ref=np.max(abs(a1-a2));assert ref<2e-6
    errors.append(e2);refs.append(ref)
    print(kind,case,I,'peak F,J',np.max(abs(a2[:,:2]),axis=0),'delta E,A',a2[-1,2:]-a2[0,2:],'err',e2,'ref',ref,flush=True)
 print('TOTAL',2*len(errors),'max errors',np.max(errors,axis=0),'max refinement',max(refs))
~~~

RESUME HERE: measure propagation and integrated rotor impulse versus distance and actual clock time under matched local action; distinguish local energy partition from physical transport and sparse versus long-range hopping. Do not infer logarithmic clocks from nonlinear local current. Manager audit requested, no direct dispatch. No user-facing notification.
