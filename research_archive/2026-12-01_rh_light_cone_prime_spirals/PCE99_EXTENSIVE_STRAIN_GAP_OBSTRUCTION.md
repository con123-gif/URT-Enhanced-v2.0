# PCE99 — finite-energy obstruction to strain-generated bulk gaps

2026-12-06. Scoped OBSTRUCTION, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager audit requested. Preflight: root AGENTS.md, state/log/protocol/continuity excerpts, CONE_ENERGY.md and BOARD.md opening read; exact PCE98 commit 85ab1e8155f6119aed7b79a3ad3ed0547a2a11e1 including derivation and replay read. CI summary on cathedral-research-state 01:42:23–01:42:39 UTC: recorded PASS at d8f8035, run 47592829156, not this calculation. Full historical ledger, board tail and older source files not reconciled. No old gate, queue, workflow, schedule or manager file altered. PCE98 moved only the impurity stiffness; this step moves the bulk edges, as prescribed by its RESUME. No claim of literature novelty.

## Exact energy and essential-spectrum obstruction

Take two semi-infinite nearest-neighbor pinned leads, mass-normalized, on either side of a pinned impurity. Unstrained left upper edge U=8+delta/2 and right lower edge L=8-delta/2 (squared angular frequency); 0<delta<2 lambda. Positive link stiffnesses J_i, center couplings c_i. A uniform dimensionless strain y shifts left diagonal by -lambda tanh y and right by +lambda tanh y. Thus a bulk gap between these two bands requires y>d=atanh(delta/(2 lambda)); gap width 2 lambda tanh y-delta. This is a property of the frozen leads, not a sufficient condition for an impurity bound state.

Finite equal apertures N per side: set elastic energy N K y^2/2 and strain kinetic energy N M ydot^2/2 (K and M include both leads per paired cell). D(y) is the resulting real symmetric stiffness. H=(||p||^2+<q,D(y)q>+N M v^2+N K y^2)/2. Assume uniform D>=kappa I>0 (strict diagonal dominance suffices with the chosen pins). Reciprocal equations q'=p, p'=-Dq, y'=v, N M v'=-N K y - (lambda/2) sech^2(y) sum_j sign_j q_j^2, sign=-1 on left, +1 on right, 0 on center. Exact conservation follows by cancellation of the wave and strain work. Units: y dimensionless, D and lambda have time^-2, q mass-normalized displacement, K energy per paired cell, M energy*time^2 per paired cell.

For total energy E, |y|<=sqrt(2E/(NK)). In particular a global gap can never open if E<=NK d^2/2. With y(0)=v(0)=0, omega=sqrt(K/M), the exact forced-oscillator variation of constants and ||q||^2<=2E/kappa imply the stronger finite-time bound |y(t)|<=lambda E t/(N M kappa omega). No small-strain approximation. Thus fixed localized excitation generates at most O(N^-1) coherent strain on any fixed time interval. The energy-density control E proportional to N avoids this bound's vanishing, but does not guarantee gap opening.

Local strain alternative: replace uniform y by site strains y_j with local positive elastic energy (K/2) sum_j y_j^2, positive local inertia and reciprocal force as in the certificate. May add nonnegative gradient strain energy without weakening the bound. Any finite-energy state has y in ell^2, hence y_j -> 0 as |j| -> infinity. The diagonal perturbation lambda sign_j tanh y_j tends to zero, so it is compact: truncate the diagonal at radius R, whose finite-rank remainder has operator norm tending to zero. The frozen wave operator differs from the unstrained one by this compact operator. Weyl's theorem, or normalized sine packets translated arbitrarily far into either lead, gives unchanged essential spectrum (union of both overlapping unstrained bands). Therefore finite local strain cannot open a global radiation gap anywhere in the overlap, even if a local measurement appears gapped. At most 2E/(K d^2) sites can exceed the uniform gap strain threshold in magnitude, independently of aperture. This counts strains, not actual local band gaps. This obstruction permits nonlinear localized oscillations, embedded eigenstates, finite stop-band regions, strain-dependent asymptotic phases prepared at extensive energy, and other elastic models with degenerate vacua. No statement about the full nonlinear Floquet spectrum or RH.

Physical discrimination: fixed pulse energy versus aperture N; measure uniform strain peak and distant-lead transmission within the original overlap. For positive elastic cost and fixed duration, the coherent strain peak must shrink at least as 1/N. Localized strain can remain O(1), but distant wave propagation remains available in the frozen far field. Test both localized fixed-energy and spatially distributed fixed-density excitations; calibrate pins, couplings and strain energy separately. No zeta data or fitted constants.

## Executed certificate

Local container NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce99.py. 18 primary trajectories (12 aperture/local/density cases, 2 generic power-law link controls, 4 seeded random material controls); two half-step refinements with two repeated baseline trajectories. Four free-lead sine-packet residual computations. All assertions passed. Peak coherent y at fixed E=.5 and N=32,128,512: .00260534944,.000651289297,.000162819267, approximately 4-fold reduction per 4-fold aperture. Local strain peaks all .07535788. Distributed E/N=.5 coherent peaks .12505446,.12639477,.12673107: remain below d=.2027325541, no sampled global gap. Local density controls N=32 had 3 sites above d, N=128,512 none; this is not a local spectral test. Max relative primary energy error .0006370391432144462; half-step errors .000152175102 (uniform), .00015216 (local). Sine-packet residuals at squared frequency 8 for L=32,128,512,2048: .1610890599,.0792766233,.0387059648,.0192501883. Finite packets demonstrate the free-lead residual scaling; compactness proof handles strained infinite leads, not the finite computation. No gap opened in primary coherent trajectories; absence of gap in high-density control is empirical only. Selected tanh strain law, pins, elastic/inertial constants and initial preparations are investigator-selected, not fitted. Finite times, boundary reflections possible (especially N=32); no laboratory or fresh CI, no scattering transmission measurement, no independent audit. No RH-specific law or parameter-free spectral prediction.

Exact replay:
~~~python
import numpy as np
rng=np.random.default_rng(9906)
def run(N,E,J=(1.,1.),c=(.45,.45),delta=.4,lam=1.,K=1.,M=1.,dt=.02,T=60.,local=False,spread=False):
 J=np.array(J);c=np.array(c);n=2*N+1
 # unstrained inner edges 8 +/- delta/2, overlap delta
 b=np.r_[np.full(N,8+delta/2-2*J[0]),8.,np.full(N,8-delta/2+2*J[1])]
 off=np.r_[np.full(N-1,-J[0]),-c,np.full(N-1,-J[1])]
 sign=np.r_[-np.ones(N),0.,np.ones(N)]
 assert np.min(b-lam-np.r_[0,abs(off)]-np.r_[abs(off),0])>0
 q=np.zeros(n);p=q.copy();p[:N]=np.sqrt(2*E/N) if spread else 0.;
 if not spread:p[N-1]=np.sqrt(2*E)
 y=np.zeros(n) if local else np.zeros(1);v=y.copy();vol=1 if local else N
 def forces():
  th=np.tanh(y);diag=b+lam*sign*th
  f=-diag*q;f[:-1]-=off*q[1:];f[1:]-=off*q[:-1]
  s=lam*sign*q*q/2;ss=s if local else np.array([s.sum()]);h=(-vol*K*y-(1-th*th)*ss)/(vol*M)
  return f,h,diag
 f,h,diag=forces();err=0.;peak=0.;gapcount=0;ysq=0.;peaklocal=0.;steps=round(T/dt)
 d=np.arctanh(delta/(2*lam));assert delta<2*lam
 for i in range(steps+1):
  en=.5*(p@p+q@(diag*q)+2*np.dot(off*q[1:],q[:-1])+vol*(M*(v@v)+K*(y@y)))
  err=max(err,abs(en/E-1));peak=max(peak,float(np.max(y)));ysq=max(ysq,float(y@y))
  if local:
   # number of positively strained cells above the uniform gap threshold
   count=np.count_nonzero(y>d);peaklocal=max(peaklocal,count)
   assert count*K*d*d/2<=en+1e-10
  else:gapcount+=int(y[0]>d)
  if i==steps:break
  p+=dt*f/2;v+=dt*h/2;q+=dt*p;y+=dt*v;f,h,diag=forces();p+=dt*f/2;v+=dt*h/2
 assert err<.002 and vol*K*ysq/2<=E*(1+err)+1e-10
 if not local and E*(1+err)<N*K*d*d/2:assert gapcount==0
 return np.array([peak,gapcount/(steps+1),err,peaklocal,ysq])
rows=[]
for N in (32,128,512):
 for local in (False,True):
  for dense in (False,True):
   E=.5*N if dense else .5
   r=run(N,E,local=local,spread=dense);rows.append(r);print('N,E,local,spread',N,E,local,dense,r)
for k in (-.2,.2):
 r=run(128,.5,J=(2**k,3**k));rows.append(r);print('power',k,r)
for i in range(4):
 r=run(128,.5,J=rng.uniform(.8,1.2,2),c=rng.uniform(.3,.5,2),delta=rng.uniform(.3,.5),K=rng.uniform(.8,1.2));rows.append(r);print('random',i,r)
for local in (False,True):
 r=run(128,.5,dt=.01,local=local);print('refine',local,r);assert abs(r[0]-run(128,.5,local=local)[0])<.002
# Local-strain Weyl packet: free lower lead at z=8 in overlap, exact finite Dirichlet sine mode with nearest grid k.
for L in (32,128,512,2048):
 j=round((L+1)*np.arccos((6.2-8)/2)/np.pi);k=j*np.pi/(L+1);w=np.sqrt(2/(L+1))*np.sin(k*np.arange(1,L+1));z=6.2-2*np.cos(k)
 r=np.r_[-w[0],(6.2-8)*w-np.r_[0,w[:-1]]-np.r_[w[1:],0],-w[-1]]
 err=np.linalg.norm(r);assert abs(err**2-((z-8)**2+w[0]**2+w[-1]**2))<1e-12
 print('weyl L,residual',L,err)
print('max energy err',max(r[2] for r in rows))
~~~

RESUME HERE: the cost of global strain obstructs bulk-gap nucleation from a finite pulse in a unique elastic vacuum. Examine a symmetry-broken two-vacuum local strain field with finite-energy domain wall (different asymptotic sectors), deriving its wave spectral thresholds from the self-consistent background and distinguishing a topologically protected mode from accidental or material-dependent ratios. A preexisting different vacuum sector must not be mislabeled as dynamically generated by a finite pulse. Manager audit requested; no user notification recommended for this conventional scoped obstruction.
