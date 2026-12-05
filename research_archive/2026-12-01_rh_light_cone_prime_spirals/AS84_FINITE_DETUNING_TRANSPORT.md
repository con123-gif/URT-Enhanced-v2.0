# AS84 — finite detuning and autonomous wave-action transport, 2026-12-05

Manager handoff. Prior ledger: AS83 (8c197ef34b9cc9b5827ff5c7db1a96face551296) executed exact-resonance positive-quadrant dynamics, found no protected log moment; AS82 composite leakage; AS80/81 separability and symmetry limitations (via AS83). Read root AGENTS, research state/log/protocol/continuity excerpts, BOARD through M79 (arithmetic lane microscopic transition strengths), latest Cathedral CI PASS 47458661424 for 531799f (not this experiment). Complete auxiliary archive and literature not checked. Independent RH physics lane, not a named Cathedral operator; no gate/registry/workflow/schedule changes. Scope: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for corrected finite Hamiltonian and executed measurements, P1/G1 OPEN.

Hypothesis: finite nonlinear detuning broadening might select an autonomous logarithmic frequency hierarchy even though exact-resonance transport does not. Test all momentum-conserving two-in/two-out quartic channels, without grouping by frequency. No primes, zeta, golden ratios or RH are used to define the dynamics or initial wave states. Golden ratio only appears in a postprocessing diagnostic. Positive travelling-mode projection omits signed and three-to-one channels and is not a full causal elastic PDE.

In dimensionless frequency units omega0, time units 1/omega0 and normalized initial action one, let omega=mn (product model); controls omega=(m²+n²)/2, (mn)^.8, and mn times coordinate-indexed seeded independent uniform(.9,1.1) perturbations. Matched weights v=sqrt(mn)/3 across all models isolate dispersion from coupling. Define S_K=sum over ordered pairs with k_i+k_j=K of v_i v_j a_i a_j. Hamiltonian H=sum omega_i |a_i|² + g/2 sum_K |S_K|², g dimensionless nonlinear strength in normalized units. Canonical i a_i'=omega_i a_i + g v_i sum_j v_j conj(a_j) S_(k_i+k_j). H, total action, and two momentum components conserved by time translation and phase symmetries. Linear energy alone not conserved at finite coupling.

**Normalization correction to AS83:** the derivative of (1/2)sum |S|² for ordered pairs is v_i sum_j v_j conj(a_j) S, not twice this. The previous AS83 RHS was twice the gradient of its stated H; its pure quartic trajectories are therefore equivalent to a rescaled slow time (or Hamiltonian 2H), and all reported invariants still hold. Do not interpret its reported slow time as the canonical normalization in this note. In AS84 the distinction matters because the linear term is present. First 112 trajectories with the erroneous factor 2 failed the full-energy assertion (max relative drift .00477985803). Corrected and reran the entire ensemble; no tolerance relaxation. The two models must not be compared quantitatively as if their initialization and time were identical.

Weak-drive discriminating prediction: if an initially empty mode i is fed by populated j,l,h with k_i+k_j=k_l+k_h and negligible depletion, its interaction-picture amplitude contribution is proportional to g v_i v_j v_l v_h conj(a_j(0))a_l(0)a_h(0) times the time integral of exp(i Delta t), with Delta=omega_i+omega_j-omega_l-omega_h. The amplitude factor has magnitude T*abs(sinc(Delta*T/2)), where sinc(x)=sin(x)/x; phases and ordered-pair multiplicities must be retained before squaring. Thus generic detuned channels need not vanish at finite time, unlike exact-resonance averaging. This leading-order prediction is not uniform at long times T=1/g when depletion and nonlinear shifts matter. No fitted threshold. The actual finite-drive solver below retains the full quartic term. It does not establish a universal resonance-width scaling, which would require independent detuning calibration or a controlled long-time limit.

Executed local container NumPy/SciPy DOP853: final 112 trajectories (4 dispersions x 3 strengths x 3 phases x 3 resolution/tolerance settings, plus four linear controls). Modes initially m,n<=2 with equal action and seeded phases 84/85/86; M=4,5. T=1/g for g=.05,.2,.8 (fixed nominal nonlinear time, not fixed physical time); linear controls T=20. Measure fraction of initial linear energy in modes with frequency above initially occupied maximum. Note this is not a fraction of conserved full H. At M=5 final fractions by seed:
- product g=.05 [.00265834,.00214797,.00267658]; .2 [.00176841,.00296568,.00292224]; .8 [.00808821,.00073171,.00861881].
- quadratic .05 [.00004975,.00000912,.00003514]; .2 [.00052417,.00012718,.00037556]; .8 [.01045835,.00215685,.00745669].
- power .8 dispersion .05 [.00079005,.00147974,.00161843]; .2 [.00341277,.00137247,.00661690]; .8 [.00829077,.00100323,.00723816].
- random .05 [.00099806,.00087284,.00089620]; .2 [.00142775,.00164032,.00178594]; .8 [.00750859,.00047482,.00761315].
Linear controls zero. In particular generic power and random controls now transfer energy unlike in AS83's exact-resonance restriction (different initialization also, so not a controlled numerical comparison across notes). At stronger drive quadratic and generic controls can exceed product transfer; no unique arithmetic enhancement. Product log-action moment changes negative in all nine fine runs, but small and variable, range [-.001318,-.000197]. Not a universal flux or equilibrium result.

Golden diagnostic: postprocess change in action-weighted magnitude of sum_i q_i exp(2pi i log(omega_i)/log(r)) from initial to final, compare phi with 127 uniformly spaced ratios 1.2..2.8. Product upper-tail ranks (fraction of 128 scores at least the golden score) at .05 [.28125,.09375,.046875], .2 [.9375,.0390625,.9609375], .8 [.9765625,.0390625,.03125]. Inconsistent across strengths and phases; random control achieves rank .0234375 at .8 seed85. Ranks are descriptive, not calibrated p-values: correlated ratios, one random material, few phases, exploratory statistic, no blind validation. No robust golden hierarchy found. No zeta-mode comparison or claim of a critical exponent. No independent lab or CI replay.

All final programmed assertions passed. Max relative drift [action,Px,Py,H] across 112 = [2.11415796e-9,2.82193025e-9,2.82193025e-9,3.42210797e-9]; fine M5 [5.02301756e-10,6.63816705e-10,6.63817742e-10,8.32582595e-10]. Max final high-energy fraction temporal discrepancy 2.75383051e-10, cutoff discrepancy 9.30113413e-7 (observed, not assertion). Model, coupling normalization, initial action, cutoff, material perturbations and finite observation times chosen by investigator, not parameter-free laws. No asymptotic cascade or physical measurement. No substantial discovery or decisive falsification of broader hypothesis, no notification.

Replay: save as as84.py and run OPENBLAS_NUM_THREADS=1 python as84.py > as84.jsonl. Full per-trajectory metrics emitted.

~~~python
import numpy as np,json
from scipy.integrate import solve_ivp

def run(M,kind,g,seed,tol):
 m,n=np.meshgrid(np.arange(1,M+1),np.arange(1,M+1),indexing='ij');m=m.ravel();n=n.ravel();p=m*n
 w={'product':p.astype(float),'quadratic':(m*m+n*n)/2,'power08':p**.8,'random':p*np.random.default_rng(8400).uniform(.9,1.1,(64,64))[m-1,n-1]}[kind]
 v=np.sqrt(p)/3 # matched coupling to isolate dispersion
 i,j=np.indices((len(m),len(m)));i=i.ravel();j=j.ravel();pair=v[i]*v[j]
 _,group=np.unique(np.stack([m[i]+m[j],n[i]+n[j]],1),axis=0,return_inverse=True);G=group.max()+1
 def bc(k,x,L):return np.bincount(k,weights=x.real,minlength=L)+1j*np.bincount(k,weights=x.imag,minlength=L)
 def sums(a):return bc(group,pair*a[i]*a[j],G)
 def obs(a):
  q=abs(a)**2;return np.array([q.sum(),q@m,q@n,q@w+g*.5*np.sum(abs(sums(a))**2)])
 def rhs(t,a):return -1j*(w*a+g*bc(i,pair*a[j].conj()*sums(a)[group],len(m)))
 mask=(m<=2)&(n<=2);a=np.zeros(len(m),complex);a[mask]=np.exp(1j*np.random.default_rng(seed).uniform(0,2*np.pi,mask.sum()))/np.sqrt(mask.sum());o=obs(a)
 T=1/g if g else 20
 s=solve_ivp(rhs,(0,T),a,t_eval=np.linspace(0,T,101),rtol=tol,atol=tol*.01,method='DOP853');assert s.success
 q=abs(s.y)**2; drift=np.max(abs(np.array([obs(b) for b in s.y.T])-o)/abs(o),axis=0)
 high=w>w[mask].max()+1e-8; frac=w[high]@q[high]/(w@q[:,0]);log=np.log(w); logmean=log@q
 # compare golden log-periodic concentration against predetermined generic ratios (diagnostic only)
 ratios=np.r_[(1+np.sqrt(5))/2,np.linspace(1.2,2.8,127)]; z=np.exp(2j*np.pi*log[None,:]/np.log(ratios[:,None]));change=abs(z@q[:,-1])-abs(z@q[:,0]);rank=(1+np.sum(change[1:]>=change[0]))/len(ratios)
 return dict(M=M,kind=kind,g=g,seed=seed,tol=tol,peak=float(frac.max()),final=float(frac[-1]),logchange=float(logmean[-1]-logmean[0]),golden_change=float(change[0]),golden_rank=float(rank),drift=drift.tolist(),nfev=s.nfev)
if __name__=='__main__':
 rows=[]
 for kind in ['product','quadratic','power08','random']:
  for g in [.05,.2,.8]:
   for seed in [84,85,86]:
    for M,tol in [(4,1e-8),(4,1e-10),(5,1e-10)]:
     r=run(M,kind,g,seed,tol);rows.append(r);print(json.dumps(r),flush=True)
 for kind in ['product','quadratic','power08','random']:
  r=run(5,kind,0,84,1e-10);rows.append(r);print(json.dumps(r),flush=True)
 assert max(max(r['drift']) for r in rows)<1e-5
 assert max(abs(rows[k]['final']-rows[k+1]['final']) for k in range(0,108,3))<1e-5
 assert max(r['peak'] for r in rows[-4:])<1e-12
~~~

RESUME HERE: manager independently audit ordered-pair factor correction and energy ledger first. Avoid repeating phase sweeps. Next investigate physical transition strengths from microscopic geometry beyond the fixed positive-quadrant two-to-two model, e.g. whether a scale-invariant real spatial boundary yields logarithmic phase accumulation and a measurable spectral density without specifying arithmetic modes. Check earlier logarithmic-clock/scale records to avoid overlap before choosing a new model. Keep current schedules and prior notes intact.
