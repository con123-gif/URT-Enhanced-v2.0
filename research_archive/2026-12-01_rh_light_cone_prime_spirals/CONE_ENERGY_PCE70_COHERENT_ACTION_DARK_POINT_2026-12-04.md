# PCE70 — conserved action obstructs autonomous tuning of the two-parent dark point

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped identities and obstruction; local numerical certificate executed. P1/G1 remain OPEN. Manager audit requested. No user-facing discovery alert: model-specific diagnostic, no arithmetic-specific physical result. Direct continuation of PCE69 (c79b39d8db0ee2415804314f9c3563aa84d3605e) and PCE68 (9cc48b33f5e93d5b59bd4d0c20b2e1eb26d0b723); PCE53 already ruled out a different mean-tension tuning mechanism in a string. AGENTS, BOARD through M74, CONE_ENERGY Hessian tail, PCE68/69/53, old state/log/protocol/continuity beginnings read; Cathedral CI summary PASS at b4f5d21, 20:55:45 UTC, run 47419348069, not a verdict on this note. Full historical conversations and ledgers not exhaustively reconciled. No old queue, registry, workflow or gate edits.

## Exact obstruction within the uniform-background mechanism

Native two-rail wave-rotor equations from PCE69, real weighted Laplacian L, g,I>0, wave fields b,c, rotor q,p. In reduced hopping units, total action A=||b||²+||c||² is exactly conserved. Write c=Cbar*1+c_perp, Cbar=mean(c) complex, sum(c_perp)=0. Independently of excitation, time, instability, or spectral truncation,
  A=N|Cbar|²+||b||²+||c_perp||².
Define a_eff=g|Cbar|²/I, a_max=g A/(NI), Q=||b||²+||c_perp||².
Then a_eff=a_max(1-Q/A), hence 0<=a_eff<=a_max exactly. This is an observable frozen-uniform-background parameter, NOT an instantaneous eigenfrequency of the moving nonlinear state.

For two distinct positive parent spatial eigenvalues ell1,ell2 with an additive daughter h=ell1+ell2 and positive-frequency resonance, PCE69 shows dark coupling requires omega_j=ell_j. Substitute into native tangent dispersion (a+omega²)((2g-ell)²-omega²)=2(2g-ell)ga, assuming the PCE69 admissible low branches. Because ell>0, get a=2ell(g-ell). Set B_j=2ell_j(g-ell_j). Simultaneously satisfying both requires g=ell1+ell2 and a=2ell1 ell2, so g cannot be repaired by any redistribution of conserved wave action. Moreover for fixed g,a the quadratic has at most two distinct spatial eigenvalues satisfying omega=ell; degeneracy does not count as additional distinct values. Thus a continuum of independently neutral additive parent eigenvalues cannot arise from a single uniform background in this model.

Stronger quantitative bound: let m=clip((B1+B2)/2,0,a_max), R=min_{0<=a<=a_max} max_j |a-B_j|=max_j |m-B_j|. For every native trajectory and time, max_j |a_eff(t)-B_j|>=R>=|ell2-ell1| |g-ell1-ell2|. Proof: the maximum of two absolute deviations is half their separation plus distance from their midpoint. If g=h and a_max<2ell1ell2, R=2ell1ell2-a_max. This is an all-time obstruction to *uniform-background tuning*, not an obstruction to all nonlinear frequency shifts or all other cancellation mechanisms.

If g=h and a_max=2ell1ell2, exact attainment requires Q=0, hence b=0,c=Cbar*1. Persistence on an open interval requires b'=g sin(q)c=0, so every q_j is a constant integer multiple of pi, p=0. Then c'=i g(1-cos q)c remains uniform only if all cos(q_j) agree; p'=0 automatically. Such states have no active rotor motion and are stationary modulo common phase. Thus sustained exact dark tuning through this action-saturated uniform-background route is incompatible with an active wave/rotor population. Isolated hits are not excluded. The parity-odd stationary configuration need not have the PCE69 tangent spectrum; this is only a necessary persistence characterization for Q=0.

## Native broadband test (executed)

36-site periodic grid, ring, degree-normalized inverse-square ring, one seeded randomly weighted regular graph. Random complex wave and real rotor perturbations (not eigenmode preparations), total action exactly matched A=.72, q and velocity scales .01 and .05; common parameters g,a_max=(1,.25),(1,.375),(1,.55),(1.25,.375), positive-control dark grid point at (1,.375). In other graphs use eigenvalues nearest .25 and .75, not asserting an additive spatial daughter exists there. These are diagnostic controls only, not actual channel coefficient comparisons. 32 trajectories, repeated with 100-fold tighter tolerances: 64 native Hamiltonian integrations to t=24 with 481 samples. All assertions passed. Maximum sampled absolute H,A,J drift 7.91633425e-12, max action decomposition residual 4.03588274e-12, max coarse/fine difference of selected observables 3.23012173e-10.

Grid results: columns a_max,g,noise scale, minimum residual, fraction of samples residual<.01, final Q/A:
 .25 1 .01 .125045849 0 .957388609
 .25 1 .05 .126134654 0 .969484621
 .375 1 .01 .00007575715 .232848233 .989610470
 .375 1 .05 .00125489736 .0977130977 .987726755
 .55 1 .01 .00106780135 .00623700624 .975051079
 .55 1 .05 .00226685685 .00415800416 .980060154
 .375 1.25 .01 .375072107 0 .976912176
 .375 1.25 .05 .376835703 0 .893116346
For above-budget grid runs the residual briefly passed near zero but did not persist. Near-dark samples also occur in the power and random graph controls (up to .0103950104 and .0166320166 of samples respectively); proximity is not evidence of a selected resonance. For a_max=.25 all controls exclude exact target pair. For g=1.25,a_max=.375 all controls exclude exact target pair. All 32 residual bounds held. This does not demonstrate actual instantaneous modal frequency shifts or nonlinear attraction; sampled occupancy and final incoherent fraction are observables, no statistical ensemble inference, no claim of asymptotic equilibration. Parameters/threshold/window/candidate eigenvalues investigator-selected without fitting, one random initial draw per setting and independent draws rather than paired noise across materials, one graph seed, no dimensional lab calibration. No zeta/prime input or physical arithmetic discovery.

Physical discriminator: measure total wave action, coherent mean symmetric wave amplitude and both parent eigenvalues independently. At fixed g,I,A the above residual has a strictly positive floor if g misses the eigenvalue sum or action is insufficient. At the saturated dark point, a persistently active population must displace the uniform diagnostic from exact darkness. Actual time-dependent nonlinear frequencies require separate phase-resolved measurements; do not infer them from this residual. Compare coherent amplitude and measured two-parent transfer with matched power/random controls. 

## Reproduction (executed locally; OPENBLAS_NUM_THREADS=1 python pce70.py)

~~~python
import numpy as np, networkx as nx
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
N=36; C0=np.sqrt(.02); A0=N*C0**2; rng=np.random.default_rng(701204)
idx=np.arange(N)
def setup(kind):
 if kind=='grid': W=nx.to_numpy_array(nx.grid_2d_graph(6,6,periodic=True))/4
 elif kind=='ring': W=nx.to_numpy_array(nx.cycle_graph(N))/2
 elif kind=='power':
  r=abs(idx[:,None]-idx);r=np.minimum(r,N-r);W=np.zeros((N,N));W[r>0]=r[r>0].astype(float)**-2;W/=W.sum(1)[0]
 else:
  W=nx.to_numpy_array(nx.random_regular_graph(4,N,seed=701204)); R=rng.uniform(.8,1.2,(N,N));W*= (R+R.T)/2;W/=W.sum(1).mean()
 L=np.diag(W.sum(1))-W;l,V=eigh(L)
 if kind=='grid':
  ell=np.array([.25,.75]);x,y=np.indices((6,6));u=np.cos(2*np.pi*x.ravel()/6);w=np.cos(4*np.pi*y.ravel()/6);v=u*w;h=(v@L@v)/(v@v);assert abs(h-1)<1e-12
 else:
  ell=np.array([l[np.argmin(abs(l-.25))],l[np.argmin(abs(l-.75))]])
 return L,ell

def run(L,ell,g,amax,amp,noise,rtol):
 I=g*C0**2/amax; qn,bn,cn,pn=noise; q=amp*qn; b=amp*C0*bn; cfl=amp*C0*cn; p=amp*I*pn
 c=np.sqrt((A0-np.vdot(b,b).real-np.vdot(cfl,cfl).real)/N)+cfl
 z0=np.r_[b,c,q,p];tt=np.linspace(0,24,481)
 def rhs(_,z):
  b,c,q,p=np.split(z,4);q=q.real;p=p.real;co=np.cos(q);si=np.sin(q)
  return np.r_[1j*(-L@b+g*(1+co)*b)+g*si*c,1j*(-L@c+g*(1-co)*c)-g*si*b,p/I,g*si*(abs(c)**2-abs(b)**2)-2*g*co*np.imag(c.conj()*b)]
 sol=solve_ivp(rhs,(0,tt[-1]),z0,t_eval=tt,method='DOP853',rtol=rtol,atol=rtol*.01);assert sol.success
 b,c,q,p=np.split(sol.y,4);q=q.real;p=p.real
 H=np.sum((b.conj()*(L@b)+c.conj()*(L@c)).real-g*np.cos(q)*(abs(b)**2-abs(c)**2)+2*g*np.sin(q)*np.imag(c.conj()*b)+p*p/(2*I),axis=0);A=np.sum(abs(b)**2+abs(c)**2,axis=0);J=np.sum((c.conj()*b).real-p,axis=0)
 drift=max(np.max(abs(x-x[0])) for x in [H,A,J]); assert drift<1e-8
 cm=c.mean(0);a=g*abs(cm)**2/I;loss=np.sum(abs(b)**2+abs(c-cm)**2,axis=0)/A0
 ident=np.max(abs(a/amax+loss-1));assert ident<1e-8
 target=2*ell*(g-ell); center=np.clip(target.mean(),0,amax);bound=max(abs(center-target));r=np.max(abs(a[:,None]-target),axis=1)
 assert min(r)>=bound-1e-8
 return np.array([a[0],a.min(),a.max(),r.min(),np.mean(r<.01),loss[-1],drift,ident,bound])
if __name__=='__main__':
 rows=[]; convergence=[]
 for kind in ['grid','ring','power','random']:
  L,ell=setup(kind)
  for g,amax in [(1.,.25),(1.,.375),(1.,.55),(1.25,.375)]:
   for amp in [.01,.05]:
    qn=rng.normal(size=N);bn=(rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2);cn=(rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2);cn-=cn.mean();pn=rng.normal(size=N);noise=(qn,bn,cn,pn)
    a=run(L,ell,g,amax,amp,noise,2e-10);b=run(L,ell,g,amax,amp,noise,2e-12)
    err=np.max(abs(a[[0,1,2,3,5]]-b[[0,1,2,3,5]]));convergence.append(err);assert err<2e-5
    rows.append(b);print(kind,'ell',ell,'g,a,amp',g,amax,amp,'a0,min,max; rmin; fraction; lossfinal; drift; identity; bound',b,'refine',err,flush=True)
 print('TOTAL',len(rows)*2,'max drift, identity, refinement',np.max(np.array(rows)[:,6:8],axis=0),max(convergence))
~~~

RESUME HERE: stop repeated frozen-background resonance sweeps. The necessary dark condition is fine-tuned and no logarithmic hierarchy appeared. Seek an independent conservative mechanism with physically observable multiplicative scale/energy exchange; first read manager's M74 and earlier cone energy causal transport records to avoid duplication. If retaining this model, directly measure local energy currents and return-time distribution under matched extensive action rather than identifying transient spectral coincidence with a physical law. Manager audit requested; no direct dispatch.