# AS148 — repulsive interacting cavity condensate: sound-stiffness obstruction
2026-12-07 | Arithmetic Spectrum | exact effective-model bound + executed numerical check | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | manager handoff

Hypothesis: repulsive interactions in the AS147 aperture-hopping array could restore finite collective sound speed as the chemical potential approaches the rare-cavity band edge. No primes, zeta frequencies or RH entered the dynamics. Prior ledger: AS147 (fc6d829ab1c3a54166005abdaf9ec62deb1741cf) directly read; its single-particle tail/current bounds do not determine collective sound. AS146 fixed-hopping result and AS142/143 antecedents from AS147, not independently reread. Root AGENTS, opening state/log/protocol/continuity, shared BOARD, latest CI summary (21:24:03 UTC run 47918432580, not a validation of this work) checked. Full archive duplicate audit incomplete. The separate RH physics mission supersedes old board targets; no changes to gates, workflows, schedules or other lanes.

## Physical model and exact bound
Use AS147 H=D-g D A D on a periodic square graph, D=diag(v), 0<v<=1, g<1/8; energy unit E0, length a0. Introduce a classical discrete Gross-Pitaevskii field, local repulsive U>0, grand energy G=psi* (H-mu I) psi + U/2 sum |psi_i|^4. Hamiltonian dynamics i d psi/dt=H psi+U |psi|^2 psi (time unit hbar/E0), conserve particle number and energy. U is selected, not derived; one-mode aperture model not continuum-derived. Ground-state phases align because all hopping is negative. For densities rho_i the hopping contribution is -2g sum_edges v_i v_j sqrt(rho_i rho_j), convex in nonnegative densities since geometric mean is concave. Adding U>0 makes this strictly convex. On a finite connected graph the nonvacuum minimizer has all amplitudes a_i=sqrt(rho_i)>0 (inserting amplitude at an empty site adjacent to occupied lowers energy at first order). Stationarity: H a=(mu-U a_i^2)a. At a maximal amplitude site, sum neighboring v_j a_j/a_i <=4, so U max a_i^2 <=mu. Hence ||H a||<=mu||a||, and H=(I-g D A)D implies ||D a||<=mu||a||/(1-4g).

For uniform twist per x-link, phase stiffness Y is the minimum, divided by N, of sum_edges w_ij (f_ij+theta_j-theta_i)^2, w_ij=2g v_i v_j a_i a_j, f=1 on forward x-edges and 0 elsewhere. Amplitude readjustment is second order in twist (time reversal, unique positive ground state) and does not affect the quadratic coefficient. The uniform phase trial and 2xy<=x²+y² give 0<=Y<=2g||D a||²/N<=2g mu² n/(1-4g)², n=||a||²/N.

K=2(H-mu I+3U diag(a²)) is the amplitude Hessian, positive definite by strict density convexity and positive amplitudes. Differentiating stationarity gives compressibility kappa=dn/dmu=4 a^T K^-1 a/N. Because a^T K a=4U sum a_i^4, Cauchy-Schwarz gives kappa>=n²/(U mean a_i^4)>=n/mu. Consequently:

    0 <= Y/kappa <= 2g mu³/(1-4g)².

If a homogenized phase-density hydrodynamic description exists, its sound speed squared is (a0 E0/hbar)^2 Y/kappa. Thus at fixed g and U the collective sound speed must vanish at least as fast as mu^(3/2) as mu tends to zero in this model; even a nonzero stiffness at every positive mu cannot evade this upper bound. This is a bound on a hydrodynamic coefficient ratio, not a direct propagation simulation or proof of homogenization, and not a universal quantum many-body theorem. Does not establish the interacting rare-tail asymptotic or exact zeta modes. Clean uniform v0 gives n=(mu-v0+4g v0²)/U, kappa=1/U, Y=2g v0² n for positive density. No arithmetic input.

## Executed certificate
Container Python SciPy/NumPy, OPENBLAS_NUM_THREADS=1 python as148.py. 144 minimizations, 142 nonvacuum, 2 vacuum confirmed separately by smallest sparse eigenvalues .1871934390172422 and .18588580312715489 (L12 seed89 power, g .025/.1, mu .18). All assertions passed. Maximum absolute stationary gradient 1.069912271879725e-8; max clean error 2.0475510176254375e-10. Phase solve uses regularized weights only for trial theta, with original weights for reported energy, so measured stiffness is an upper estimate, not certified relative-accuracy value for extremely small stiffness. No independent CI/laboratory check. At L20, g=.1, medians over 3 seeds (n, disconnected n0, kappa, trial Y, Y/kappa, exact ratio upper bound; medians taken separately):
```
exp .18 .0004336443 .0004096114 .02015678 1.910882e-14 2.509805e-12 .00324
exp .25 .003114322 .002792482 .070217 1.255846e-07 1.788521e-06 .008680556
exp .35 .01679905 .01318292 .2322148 7.328721e-05 .0003156009 .02381944
exp .50 .08915719 .0512123 .6931529 .00290333 .004164355 .06944444
power .18 .0003233426 .0003123926 .01003026 1.472928e-16 2.93382e-14 .00324
power .25 .00163794 .001585998 .02354993 5.584602e-10 2.371388e-08 .008680556
power .35 .005556699 .004977787 .06843599 1.392402e-06 2.357619e-05 .02381944
power .50 .03134726 .01812547 .4071188 .0009782011 .002402741 .06944444
clean .18 .039 .03 1 .0001755 .0001755 .00324
clean .25 .109 .1 1 .0004905 .0004905 .008680556
clean .35 .209 .2 1 .0009405 .0009405 .02381944
clean .50 .359 .35 1 .0016155 .0016155 .06944444
```

Manager handoff: mean-field repulsion cannot produce a nonzero band-edge hydrodynamic sound-speed limit in the AS147 model, regardless of disorder distribution. This does NOT exclude finite-density sound, true quantum correlations or other physical realizations. Selected U=1, finite grids, clean v=.15 selected to ensure occupied control throughout; g and distributions inherited. No fundamental discovery or broader RH-as-physics falsification. RESUME HERE: rather than further variants of the same vanishing-hopping model, test a different independently motivated physical mechanism: scale-invariant propagation with a microscopic dynamical field (rather than imposed exponential confinement), and require both independent spectral counting and mode correlations. Alternatively derive a real aperture Hamiltonian including diagonal shifts if pursuing cavity route. Shared note is manager handoff, receipt unconfirmed.

## Reproduction (as148.py)
```python
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import spsolve
import json

def run():
 rows=[]; maxres=0.; maxclean=0.
 for L in (12,20):
  N=L*L; j=np.arange(N); x=j%L; y=j//L
  r=y*L+(x+1)%L; d=((y+1)%L)*L+x
  i=np.r_[j,j]; k=np.r_[r,d]; f=np.r_[np.ones(N),np.zeros(N)]
  B=coo_matrix((np.r_[-np.ones(2*N),np.ones(2*N)],(np.r_[np.arange(2*N),np.arange(2*N)],np.r_[i,k])),shape=(2*N,N)).tocsr()
  for seed in (17,43,89):
   u=np.random.default_rng(seed).uniform(size=N)
   for kind,v in [('exp',1/(1-np.log(u))),('power',u**(1/3)),('clean',np.full(N,.15))]:
    for g in (.025,.1):
     t=g*v[i]*v[k]; H=diags(v)+coo_matrix((np.r_[-t,-t],(np.r_[i,k],np.r_[k,i])),shape=(N,N)).tocsr()
     for mu in (.18,.25,.35,.5):
      def fun(a):
       h=H@a-mu*a
       return a@h+.5*np.sum(a**4),2*(h+a**3)
      a0=np.sqrt(np.maximum(mu-v,0))+.001
      opt=minimize(fun,a0,jac=True,method='L-BFGS-B',bounds=[(0,None)]*N,options={'ftol':1e-15,'gtol':1e-11,'maxiter':3000})
      a=opt.x
      for _ in range(15):
       val,grad=fun(a)
       if np.max(abs(grad))<1e-11: break
       K=2*(H+diags(3*a*a-mu)); delta=spsolve(K,grad)
       scale=1.
       while scale>1e-8 and (np.min(a-scale*delta)<0 or fun(a-scale*delta)[0]>val+1e-13): scale*=.5
       a=a-scale*delta
      res=float(np.max(abs(fun(a)[1]))); maxres=max(maxres,res)
      assert res<2e-7
      n=float(np.mean(a*a)); n0=float(np.mean(np.maximum(mu-v,0)))
      if n<1e-14:
       rows.append(dict(L=L,seed=seed,kind=kind,g=g,mu=mu,n=0,n0=n0,kappa=0,stiff=0,upper=0,ratio=0,ratio_bound=2*g*mu**3/(1-4*g)**2)); continue
      assert np.max(a*a)<=mu+1e-7
      K=2*(H+diags(3*a*a-mu)); kap=float(4*a@spsolve(K,a)/N)
      w=2*t*a[i]*a[k]
      W=diags(np.maximum(w,1e-24)); M=B.T@W@B; rhs=-(B.T@(W@f))
      theta=np.r_[0.,spsolve(M[1:,1:].tocsc(),rhs[1:])]
      stiff=float(np.dot(w,(f+B@theta)**2)/N)
      uniform=float(np.dot(w,f*f)/N); upper=2*g*mu**2*n/(1-4*g)**2
      assert kap>=n/mu-1e-7 and stiff<=uniform+1e-12 and uniform<=upper+1e-10
      if kind=='clean':
       exact=mu-.15+4*g*.15**2
       err=max(abs(n-exact),abs(kap-1),abs(stiff-2*g*.15**2*exact));maxclean=max(maxclean,err);assert err<1e-7
      rows.append(dict(L=L,seed=seed,kind=kind,g=g,mu=mu,n=n,n0=n0,kappa=kap,stiff=stiff,upper=upper,ratio=stiff/kap,ratio_bound=2*g*mu**3/(1-4*g)**2))
 return dict(rows=rows,maxres=maxres,maxclean=maxclean)
if __name__=='__main__':
 out=run(); print(json.dumps(out,indent=2))
```
Separate vacuum check: reconstruct H in the two configurations above and run scipy.sparse.linalg.eigsh(H,k=1,which='SA',return_eigenvectors=False); both values exceed mu.
