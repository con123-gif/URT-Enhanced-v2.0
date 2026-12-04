# P-G59 — 2026-12-04 — reciprocal dynamical deformation removes finite-aperture protection

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated reduced Hamiltonian and linear instability. P1/G1 remain OPEN. Manager handoff only; no notification. Prior work PG58 commit 4c9a2282c5e3112693aeb6be9b1239d229c73ae1: static angular corrugation preserves residues mod q, with exact closed sectors below the next channel threshold. PG57 64c71ae2fb055cb579da2014d6ac04af36294e24: additive energy not multiplicative shell conservation. PG52 all-open planar radiation contrasts with cylinder. Manager M59 board blob 4a949ad8e04236e3f0f7c3f2950eb3060d8b303a requests homogeneous channel/symmetry investigation. Read AGENTS 8db0201d, continuity 61459cfd, state cb6b54a1, log 8b070977, protocol ca67d897, PRIME_GEOMETRY c633efb8 and current board. These are separate research lanes; no old gate, queue, workflow or board edits. Earlier full discussion transcripts and complete auxiliary archive not retrieved, independent CI not checked. Conventional three-wave decay background: https://doi.org/10.1017/S0022377819000667 (section 6.8.3); no novelty claim for general parametric decay.

## Model: a reciprocal angular momentum channel, not a frozen grating

Take one traveling bound wave a with angular label m≠0, a mechanical shape wave c of the same angular label, and axially propagating zero-angular-momentum wave band b_j. All amplitudes canonical complex action amplitudes, i dot z=∂H/∂z*, with H in frequency × action units. Hamiltonian
H=ωa |a|²+Ω |c|²+Σ ωj |bj|²+2g Re(a c* Σ f_j bj*).
Here real f_j with Σ f_j²=1, g has frequency / sqrt(action) units, all frequencies positive. Rotational invariance under (a,c)->exp(i m θ)(a,c) permits this conversion even though a frozen symmetric boundary disallows the zero channel. It is a rotating-wave modal model motivated by the density/deformation coupling, not derived coefficients or exact reduction of PG58's scalar PDE. Traveling wave rather than standing wave selected so its unperturbed intensity is angularly uniform; exact pump-only trajectory in this model. The independent frequencies and couplings are investigator-selected test controls, not fitted or derived from primes. There is no imposed grating, forcing or damping. Exact invariants N=|a|²+Σ|bj|², J/m=|a|²+|c|² and H (physical angular momentum proportional to J). Both quadratic invariants bound all finite-mode amplitudes, so even though cubic H is not globally positive on unconstrained amplitude space, solutions exist globally on each fixed invariant manifold. Energy and action are not conflated.

Tune the independently measurable difference ωa−Ω to the band center ω0. Rotate a at ωa, c at Ω, b at ω0; H'=Σ d_j |bj|²+2g Re(a c* Σ f_j bj*), d_j=ωj−ω0; H=H'+ω0 N+Ω J/m. Pump-only equilibrium a=A real, c=b=0 remains exact but may be unstable. With G=gA, the linear system for (b,c*) is i dot b_j=d_j b_j+G f_j c*, i dot c*=−G Σ f_j b_j. This indefinite linearized generator arises from autonomous pump energy, not dissipative or non-Hamiltonian forcing.

## Finite-band threshold and continuum limit

Assume pairs d_j=±d_k, d_k>0 distinct, equal weights f_j² within each pair, and no center bin. Set w_j=f_j²>0. For spectral z off the bare frequencies,
z=−G² Σ w_j/(z−d_j).
By symmetry z=0 is a root and remaining roots obey
1+G² Σ_pairs (w_++w_-)/(z²−d_k²)=0.
For G>0 the rational function of x=z² strictly decreases on each pole-free interval, with one zero between consecutive positive poles and one below the smallest pole (limits 1 at minus infinity and −infinity at first pole from left); no zero above last pole. This accounts for all N+1 eigenvalues including multiplicities. Hence a negative x occurs exactly if G² Σ w_j/d_j²>1; one growing and one decaying eigenmode then occur with z=±iγ. At equality zero is degenerate and no assertion of bounded time evolution is made; G=0 is trivially stable. Below threshold all roots simple real (except G=0 can be treated directly). The growing rate is unique positive solution of
1=G² Σ w_j/(γ²+d_j²).
For uniform midpoints across [−W,W], N even, d_j=(2j+1−N)W/N, w=1/N, the sum equals N/W² times the sum of reciprocals of squared odd integers from −(N−1) to N−1. The latter tends to π²/4. Thus Gcrit ~2W/(π sqrt(N)). Finite discretization creates a protection threshold that collapses at continuum aperture; this is not a universal threshold at 1/2.

In the continuum with an even normalized nonnegative density ρ(d), finite support [−W,W], continuous and positive at zero, the same growing root satisfies 1=G²∫ρ(d)/(γ²+d²)dd. The integral decreases continuously from infinity to zero; exactly one γ>0 exists for every nonzero G. The mode b(d) proportional to f(d)/(iγ−d), f²=ρ, is square integrable for γ>0, so this is a genuine unstable eigenvector of the linearized continuum model, not a real-axis resonance. As G→0, γ→0; γ∫ρ/(γ²+d²)→πρ(0) by approximate identity, giving γ~πρ(0)G². Uniform density gives exact γ=(G²/W)atan(W/γ). A genuine spectral hole near zero instead makes the integral finite at γ=0 and retains a threshold for a purely imaginary root. No claim about the entire continuum spectrum in that case or for asymmetric weights. Growth refers to initial linear instability, not infinite-time exponential energy extraction from a finite pump.

Physical discriminator: calibrate ωa, Ω, mode overlap g and zero-channel spectral density independently, prepare a traveling bound wave, seed weak shape fluctuations, measure joint appearance of shape excitation and zero-angular outgoing energy. In a finite sampled symmetric band compare onset versus mode spacing and pump action, and change density (uniform, power-law, random symmetric, true hole). In the ideal smooth centered continuum, the prediction is zero nonzero-amplitude threshold and initial growth proportional to pump action. Detune to a spectral hole as a separate control, and compare static corrugation removed vs dynamical deformation uncoupled. Angular momentum carried by the shape, not the zero-channel output, is an independent observable. Finite-box channel populations do not measure outgoing radiation flux; actual geometry/overlap and local PDE derivation, continuum nonlinear convergence, losses, spectral asymmetry and laboratory validation remain open. No arithmetic selection, no zeta or logarithmic spectrum. The instability is conventional and does not warrant a fundamental-discovery notification.

## Executed certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 45 finite linear cases, 27 of these cross-checked by dense eigensolver, max growth disagreement 2.740863092043355e-16. Uniform thresholds N=16,32,64,128,256: .08060353597888949, .05662940504517638, .03991530950278772, .028179531582817517, .01991013434874413. Four continuum root comparisons against N=16384 quadrature: G=.02,.04,.08,.16 -> γ=.0012546296581959512,.004994583971579271,.01960457286865488,.073001832825743; relative agreement <1e-6. 24 full nonlinear reciprocal trajectories (12 cases at two tolerances). Max invariant absolute drift 1.9586998689646862e-11, max trajectory refinement difference 1.6447634476612913e-7. All final assertions passed. Above threshold pump minimum action fractions .1958056805 to .2649175605; below threshold >.9999999989 approximately (lowest .9999999989847999); uncoupled unchanged. Above-threshold initial disturbance deliberately aligned to growing eigenvector, not an unbiased noise test. Max observed relative slope discrepancy <2e-7. First attempt with t capped at 250 failed the depletion assertion although linear slope agreed: extended the prescribed duration to 12 e-foldings for all unstable cases, not tuning the physics. No empirical validation, interval proof or independent replay. Exact executed final script (save as pg59.py):

~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(591204)
# Positive frequencies: pump omega_a=3, shape Omega=1, guide band [1.5,2.5].
# Dimensionless units, frequency unit arbitrary; G=g*A.
W=.5; center=2.; A=1.; Om=1.; wa=3.
def weights(d,kind):
    if kind=='uniform': w=np.ones_like(d)
    elif kind=='power': w=(1+abs(d)/W)**-1.4
    else:
        half=rng.uniform(.6,1.4,len(d)//2);w=np.r_[half,half[::-1]]
    return w/w.sum()
def growth(d,w,G):
    if G*G*np.sum(w/d**2)<=1:return 0.
    return brentq(lambda y:G*G*np.sum(w/(d*d+y*y))-1,0,2*G,xtol=1e-14)
rows=[];err=0;count=0
for kind in ['uniform','power','random']:
 for N in [16,32,64,128,256]:
    d=W*(2*(np.arange(N)+.5)/N-1);w=weights(d,kind);crit=1/np.sqrt(np.sum(w/d**2))
    for ratio in [.75,1.25,2.]:
      G=ratio*crit;y=growth(d,w,G)
      # rotating frame: b frequencies d, negative-action c* frequency 0
      M=np.zeros((N+1,N+1));M[:N,:N]=np.diag(d);M[:N,-1]=G*np.sqrt(w);M[-1,:N]=-G*np.sqrt(w)
      # use dense eig for bounded sizes; other sizes verify determinant directly
      if N<=64:
       ev=np.linalg.eigvals(M);actual=max(ev.imag);err=max(err,abs(actual-y));assert abs(actual-y)<1e-9
      if y:assert abs(G*G*np.sum(w/(d*d+y*y))-1)<1e-9
      count+=1;rows.append((kind,N,ratio,crit,y))
# Uniform continuum comparison and discrete mesh convergence
continu=[]
for G in [.02,.04,.08,.16]:
 y=brentq(lambda y:y-G*G/W*np.arctan(W/y),1e-15,2*G)
 d=W*(2*(np.arange(16384)+.5)/16384-1);w=np.ones_like(d)/len(d);yn=growth(d,w,G)
 continu.append((G,y,yn, y/(np.pi*G*G/(2*W))))
 assert abs(y-yn)/y<1e-6
# Full autonomous nonlinear Hamiltonian in rotating frame.
# z=(a,c,b), H'=sum d|b|²+2g Re(a conj(c) sum sqrt(w)conj(b)).
# invariants N=|a|²+sum|b|², J/m=|a|²+|c|²; physical H=H'+2N+J/m.
rec=[];maxdrift=0;maxref=0
for kind in ['uniform','power','random']:
 N=32;d=W*(2*(np.arange(N)+.5)/N-1);w=weights(d,kind);f=np.sqrt(w);crit=1/np.sqrt(np.sum(w/d**2))
 for ratio in [0.,.75,1.6,2.5]:
  g=ratio*crit;y=growth(d,w,g);c0=1e-5
  if y>0:
   b0=g*f*c0/(1j*y-d) # eigenvector c* initial real
  else:b0=np.zeros(N,dtype=complex)
  z0=np.r_[1.+0j,c0+0j,b0];tf=12/y if y>0 else 250.
  def fun(t,z):
   a,c=z[:2];b=z[2:];B=f@b
   return -1j*np.r_[g*c*B,g*a*np.conj(B),d*b+g*a*np.conj(c)*f]
  def inv(z):
   a,c=z[:2];b=z[2:];n=abs(a)**2+sum(abs(b)**2);j=abs(a)**2+abs(c)**2;h=sum(d*abs(b)**2)+2*g*np.real(a*np.conj(c)*np.conj(f@b));return np.array([n,j,h+2*n+j])
  sol=[]
  for tol in [1e-9,1e-11]:
   s=solve_ivp(fun,[0,tf],z0,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,tf,401));assert s.success
   drift=max(np.max(abs(inv(z)-inv(z0))) for z in s.y.T);maxdrift=max(maxdrift,drift);sol.append(s)
  ref=np.max(abs(sol[0].y-sol[1].y));maxref=max(maxref,ref)
  s=sol[-1];p=np.abs(s.y[0])**2; c=np.abs(s.y[1]);
  slope=np.polyfit(s.t[(c<.002)&(s.t<tf/2)],np.log(c[(c<.002)&(s.t<tf/2)]),1)[0] if y else 0.
  if y:print(kind,ratio,y,slope,p.min(),tf,flush=True);assert abs(slope/y-1)<.005 and p.min()<.98
  else:assert p.min()>.9999
  rec.append((kind,ratio,y,slope,float(p.min()),float(c.max()),ref))
assert maxdrift<1e-7 and maxref<1e-5
print('linear cases',count,'eigen error',err,'threshold rows',[r for r in rows if r[2]==1.25]);print('continuum',continu);print('trajectories',len(rec)*2,'max drift',maxdrift,'max refinement',maxref,'rows',rec)
~~~

Manager handoff: audit characteristic-root count, threshold asymptotic, exact reciprocal action ledger and continuum eigenvector. Do not promote a conditional modal instability into a cylinder-PDE result. Static residue rule holds for fixed geometry; full rotational symmetry alone permits angular momentum exchange with a mechanical mode. Next executable step: derive actual deformation overlap and dispersion from a local elastic interface and test spectral-density edge behaviour, or if no self-consistent band conversion exists, record obstruction. No further generic three-wave parameter sweeps. Previous research and schedules unchanged. No notification.
