# PCE60 — macroscopic cycle-flux defects at vanishing energy per unit wave action
2026-12-04. Manager audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite-graph family and asymptotic statement; P1/G1 OPEN. No routine notification. Preflight: PCE59 commit d59718a6ed32f96329e5a05437a1a7e367d549be (patch read), CONE_ENERGY.md 66f5f61a6a3dc2d3a34961b14a268c496b4681aa (HESSIAN tail), BOARD.md 808150cff7771ac65d92638e234cabb284874c61 (M64 tail and M1/M2), AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf (relevant excerpts). Prior PCE59 energy protection exact at fixed depth but explicitly leaves increasing-depth limit open. This is a separate specialist file, no board edits or Cathedral gate/queue/registry/workflow changes. Historical full transcripts and other auxiliary archives not completely reconciled. No claim of literature novelty.

## Analytical counterexample to uniform unweighted flux protection
Keep the PCE59 normalized wave action N=1 and native Hamiltonian H=-a* A(theta)a+sum p_e²/(2I_e), with i adot=-A(theta)a, theta'=p/I, p'=-2g_e Im(conj(a_u)exp(i theta)a_v). Complete binary tree of depth L, real parent-child hopping J=1/sqrt(2), one sibling chord per pair at every nonroot shell, positive g=.5 (the earlier fixed model choice, not an arithmetic fit). Each chord is a fundamental triangle holonomy when tree phases vanish. Time unit hbar/J0 and energy unit J0 per unit action, as PCE59.

The normalized radial shell basis has amplitudes a_j=y_l/2^(l/2) for vertices j of depth l. For all chord angles zero, the restricted adjacency is a real Jacobi matrix with offdiagonal sqrt(2)J=1 and diagonal (0,g,...,g). Its positive top eigenvector is also the full graph Perron vector by positivity and connectedness. Denote largest eigenvalue lambda and normalized radial coefficients y. Comparison with constant diagonal g on all L+1 sites, and strict principal-submatrix interlacing for the chain excluding the root, gives
g+2cos(pi/(L+1)) < lambda < g+2cos(pi/(L+2)).
For L>=2, lambda=g+2cos k with pi/(L+2)<k<pi/(L+1). The free end recurrence is exactly y_l=C sin((L+1-l)k); C^-2=sum_{m=1}^{L+1} sin²(mk). Since L k -> pi, the Riemann sum divided by L tends to integral_0^1 sin²(pi x)dx=1/2, and L sin k -> pi. Hence
y_L² ~ 2 pi²/L³.
Also y_0²=O(L^-3) since (L+1)k is within pi/(L+2) of pi.

Prepare that positive unperturbed wave with p=0; quench ALL last-shell chord angles to pi, leaving other angles zero. This is a finite phase quench, not an infinitesimal bond perturbation. For a sibling edge flipped to pi, H increases by 4g |a_u|². The 2^(L-1) flipped chords therefore cost exactly
delta H = 2g y_L² ~ 4g pi²/L³.
There are 2^L-1 fundamental chord cycles; the unweighted fraction with maximal flux tends to 1/2, and the unweighted mean of |1-exp(i theta)|² tends to 2. Each single boundary defect costs 4g y_L²/2^L. Thus no depth-uniform implication from vanishing energy excess to small unweighted holonomy (even averaged over all chord cycles) can hold in this family. This does not contradict PCE59's fixed-depth weighted inequality. At fixed nonzero action per site the absolute energy cost is extensive up to the L^-3 factor; the vanishing statement is per unit total action, not fixed-density absolute energy.

Stronger: this defect distribution is persistent in native dynamics, not merely a kinematically accessible configuration. All shell-uniform real signed chord hoppings (theta_l=0 or pi) preserve radial wave amplitudes. On any chord a_u=a_v, so Im(conj(a_u) exp(i theta_l) a_v)=0. The rotors remain exactly at rest and all phases remain fixed by ODE uniqueness, independent of each inertia, while y(t) evolves unitarily under the signed radial Jacobi matrix. This applies for any radial initial wave and any positive shellwise chord strengths, including inverse-square and randomized shell controls. No claim of attraction or stability to arbitrary perturbed preparations. Alternatively, take the top eigenvector of the signed radial matrix for a stationary wave up to its overall phase. Its excess relative to the zero-phase global minimum is between 0 and 2g y_L², by the Perron absolute-value comparison and the trial unperturbed radial state. Full signed adjacency need not have that eigenvector as its top eigenvector; stationarity only needs it to be an eigenvector.

Matched-count random control: choose uniformly a subset of 2^(L-1) chords without replacement from all 2^L-1. At the same unperturbed wave and p=0, expectation of initial energy excess is exactly 2g [2^(L-1)/(2^L-1)] (1-y_0²) -> g. Thus the low cost is a spatial boundary occupation effect, not a generic consequence of flipping half the cycles. Random initial phase masks are not necessarily radial and need not be dynamically dark. PCE59 still bounds rotor kinetic energy by their respective excess. No arithmetic frequencies, no primes, no zeta modes, no fundamental RH evidence.

## Executed certificate and controls
Local container Python /tmp/pce60.py, OPENBLAS_NUM_THREADS=1, NumPy/SciPy. Seven exact radial-reduction numerical eigensolves at L=8,16,32,64,128,256,512 (not full graphs of exponential size), including independent sine-vector and signed stationary-energy checks. L³ y_L²=10.792771,14.507590,16.900963,18.260070,18.984078,19.357683,19.547447 respectively, versus limiting 2pi²=19.7392088. At L=512, boundary quench excess 1.456398329347186e-7, stationary radial defect excess 7.292683168458325e-8, same-count random expected cost .49999996763532356. Max sine-vector discrepancy 1.11755e-11.

18 full native graph DOP853 integrations, L=3,4,5, constant/inverse-square/random shell coupling and two masks (boundary and matched-count random), same randomized heterogeneous inertia within each pair, time 0..30, 151 sample points. All assertions passed on first execution. Max full adjacency eigen residual 6.1565e-16, absolute energy drift 2.6421e-9, norm drift 1.1764e-9, boundary phase/momentum/sibling deviation 3.80085e-15, sampled K/delta<=.436554. Boundary runs max K=1.09e-30, random runs peak K=.0013239.. .2644903. Random mask cost .0849815.. .7905281; boundary cost .00099858.. .1656202. These finite measurements check the equations, not prove the large-depth limit (analytic above). Control strengths, sizes, seed, sampling and quench prepared by investigator, not fitted. No interval certification, laboratory validation, independent audit or CI replay.

Physical discriminator: in a waveguide/resonator tree with tunable sibling loop phases and independent mechanical or synthetic rotor inertia, measure the shell occupation before a calibrated phase quench; monitor chord Wilson phases, rotor kinetic energy and wave action. At constant hopping and fixed total wave action, predicted boundary energy cost 2g y_L² and L^-3 asymptotic, whereas random matched-count mean cost approaches g. Radial phase mask remains static while energy is exchanged between radial wave modes. Random symmetry-breaking disorder can excite rotor motion; no claim of radial protection against arbitrary noise. External preparation work, phase implementation, loss, finite dynamic range at deep sites, and occupation-weighted versus raw flux sensitivity must be separately calibrated. The predicted effect is not a thermal or spontaneous mechanism; no arithmetic-specific discovery or decisive falsification of the broad physical RH hypothesis.

Exact executed code:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
rng=np.random.default_rng(601204)
g=.5; J=1/np.sqrt(2)
maxerr=0.; rows=[]; count=0
for L in (8,16,32,64,128,256,512):
 d=np.r_[0.,np.full(L,g)]; off=np.ones(L)
 lam,y=eigh_tridiagonal(d,off,select='i',select_range=(L,L)); lam=lam[0]; y=y[:,0]
 k=np.arccos((lam-g)/2); assert np.pi/(L+2)<k<np.pi/(L+1)
 sine=np.sin(k*np.arange(L+1,0,-1)); sine/=np.linalg.norm(sine)
 err=np.linalg.norm(abs(y)-sine);maxerr=max(maxerr,err);assert err<1e-10
 p=y[-1]**2; cost=2*g*p
 dm=d.copy();dm[-1]*=-1
 lm=eigh_tridiagonal(dm,off,select='i',select_range=(L,L),eigvals_only=True)[0]
 assert 0<lam-lm<=cost+1e-12
 frac=2**(L-1)/(2**L-1)
 expected_random=2*g*frac*np.sum(y[1:]**2)
 rows.append((L,p,L**3*p,cost,lam-lm,expected_random));count+=1
 print('depth',rows[-1])
assert abs(rows[-1][2]/(2*np.pi**2)-1)<.02
maxH=maxN=maxdark=maxbound=maxspec=0.; results=[]
for L in (3,4,5):
 n=2**(L+1)-1; ch=np.arange(1,n); par=(ch-1)//2;u=ch[::2];v=ch[1::2];m=len(u)
 lev=np.floor(np.log2(np.arange(n)+1)).astype(int); shell=lev[u]; boundary=shell==L
 for kind in ('constant','inverse_square','random_shell'):
  gl=np.full(L,g) if kind=='constant' else (g/np.arange(1,L+1)**2 if kind=='inverse_square' else g*rng.uniform(.5,1.5,L))
  ge=gl[shell-1]; d=np.r_[0.,gl]; lam,y=eigh_tridiagonal(d,np.ones(L),select='i',select_range=(L,L));lam=lam[0];r=abs(y[:,0])[lev]/np.sqrt(2.**lev)
  A=np.zeros((n,n));A[par,ch]=J;A[ch,par]=J;A[u,v]=ge;A[v,u]=ge
  maxspec=max(maxspec,np.linalg.norm(A@r-lam*r));assert np.linalg.norm(A@r-lam*r)<1e-12
  I=rng.uniform(.5,2,m)
  random=np.zeros(m,dtype=bool);random[rng.choice(m,boundary.sum(),replace=False)]=True
  for name,mask in [('boundary',boundary),('random',random)]:
   th0=np.pi*mask.astype(float); z0=np.r_[r.astype(complex),th0.astype(complex),np.zeros(m,complex)]
   delta=4*np.sum(ge[mask]*r[u[mask]]*r[v[mask]])
   if name=='boundary':assert abs(delta-2*gl[-1]*y[-1,0]**2)<1e-12
   def rhs(t,z):
    a=z[:n];th=z[n:n+m].real;p=z[n+m:].real; e=ge*np.exp(1j*th)
    Aa=np.zeros(n,complex);np.add.at(Aa,par,J*a[ch]);np.add.at(Aa,ch,J*a[par]);np.add.at(Aa,u,e*a[v]);np.add.at(Aa,v,e.conj()*a[u]);
    return np.r_[1j*Aa,p/I,-2*np.imag(a[u].conj()*e*a[v])]
   t=np.linspace(0,30,151);s=solve_ivp(rhs,(0,30),z0,t_eval=t,method='DOP853',rtol=2e-10,atol=2e-12);assert s.success
   a=s.y[:n];th=s.y[n:n+m].real;p=s.y[n+m:].real;K=np.sum(p*p/(2*I[:,None]),axis=0)
   H=K-2*J*np.sum(np.real(a[par].conj()*a[ch]),axis=0)-2*np.sum(ge[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0)
   eh=np.max(abs(H-H[0]));en=np.max(abs(np.sum(abs(a)**2,axis=0)-1));maxH=max(maxH,eh);maxN=max(maxN,en);maxbound=max(maxbound,K.max()/delta)
   assert abs(H[0]+lam-delta)<1e-12 and K.max()<=delta+1e-8 and eh<1e-8 and en<1e-8
   if name=='boundary':
    dark=max(np.max(abs(th-th0[:,None])),np.max(abs(p)),np.max(abs(a[u]-a[v])));maxdark=max(maxdark,dark);assert dark<1e-8
   results.append((L,kind,name,delta,K.max()));print('native',results[-1])
print('radial cases',count,'native cases',len(results),'max sine err',maxerr,'max full graph eigen residual',maxspec,'max energy drift',maxH,'max norm drift',maxN,'max dark err',maxdark,'max K/delta',maxbound)
~~~

RESUME HERE: uniform raw cycle-flux protection is false at fixed total action in the growing binary-tree model, despite exact nonlinear conservation; the observation is not a proof of arithmetic selection. Next distinct experiment: compare a genuinely independently excited propagating wave's boundary flux readout against the static quench result; derive whether incident and reflected wave flux can couple to these dark modes without deliberate shellwise preparation. No additional schedule or queue changes. Manager may independently check the asymptotic normalization and invariant subspace.
