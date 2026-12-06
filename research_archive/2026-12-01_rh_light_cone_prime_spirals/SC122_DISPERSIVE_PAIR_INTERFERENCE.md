# SC122 — 2026-12-06 — reciprocal dispersive pair interference and exact dark receiver

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified finite-band Hamiltonian and its symmetry. P1/G1 OPEN. Manager handoff: scoped advance over SC121, not evidence of RH as fundamental physics; no priority claim or notification. Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, manager M122 board, SC121 file c683f718 (commit 3499b19bbd7e0e8ad4942492de4b10a252905d1c), SPIRAL_COMPUTATION b5cf0ec0 (SC18), CI e4ffedec4 (run 47698091779, 20:50 UTC, predates SC122). Project AGENTS absent (404). SC121 unique-pair phase invariance distinguished; its incomplete control sweep remains incomplete. Full old conversations and auxiliary archive not exhaustively recovered. This is the separately redirected RH project, not a Cathedral gate calculation.

## Model and exact physical prediction
Use a 2D periodic square with coordinate unit R, frequency unit omega0 (e.g. independently calibrated quadratic dispersion coefficient divided by R^2), time unit 1/omega0; complex source and receiver canonical amplitudes in a common action unit. Divide Hamiltonian by action unit times omega0. Finite source band k in [-K,K]^2 integers, receiver q in [-2K,2K]^2. Hamiltonian
H = sum |k|^2 |a_k|^2 + sum (|q|^2/2 + d)|b_q|^2 + g sum_{k<=l} C_kl (a_k a_l conj(b_{k+l}) + c.c.),
where C=1 for distinct pairs, 1/2 for identical pairs, lexicographic ordering. i dot a=partial H/partial conj(a), similarly for b. This is the Galerkin form of local quadratic conversion of two source quanta into one receiver quantum, a chosen reciprocal constitutive model, not derived from URT or a claimed fundamental field theory. Frequency gap d and dimensionless g are physical calibration inputs, not fitted to primes. Conserved H, action Q=sum |a|^2+2sum |b|^2 (global U(1), charges 1,2), translation momentum P=sum k|a|^2+sum q|b|^2; Q positive gives global bounded finite-dimensional trajectories. No arithmetic data in generator.

Interaction variables a=A exp(i omega t), b=B exp(i Omega t), where A,B denote laboratory canonical amplitudes; tau=g*t. Terms acquire exp(-i D tau/g), D=omega_k+omega_l-Omega_{k+l}=|k-l|^2/2-d. At fixed bandwidth and bounded tau, averaging retains D=0; integration by parts in nonzero detuning terms plus Gronwall proves O(g) trajectory error with constants depending on minimal detuning and band, using Q compactness. Not uniform as d approaches resonance.

Choose d=2 as explicit resonance positive control. Resonant pairs differ by two units along one Cartesian axis. Receiver q=0 has two distinct pairs, a_{+x}a_{-x} and a_{+y}a_{-y}. The source cross is an invariant support in averaged dynamics when receiver initially empty: these are the only resonant pairs of occupied cross modes, and each pair associated with q=0 stays on the cross. No claim of unlimited cascade. On this cross F=a_{+x}a_{-x}+a_{+y}a_{-y}; i b'_0=F, so |b_0(tau)|^2=|F(0)|^2 tau^2+O(tau^4) for b(0)=0 (a'=0 at zero, b''=0). The relative pair phase arg(a_+x a_-x conj(a_+y a_-y)) is invariant under global source rephasing and translation and is physically measurable. Equal-magnitude cross preparations have H=Q=1,P=0, yet this leading coefficient ranges from 0 to 1/4. Random phases do not universally improve conversion, golden phases have no protection. If only +x,-x,+y are present, missing a_-y = -(a_+x a_-x conj(a_+y)/2) tau^2+O(tau^4) by the averaged equations. Unlike SC121, initially unoccupied source modes CAN activate at leading averaged order via another resonant pair. But support still stays inside the cross. This is a counterexample to extending SC121's selection to arbitrary dispersions, not to its actual hypotheses.

**Stronger exact full-model result**: take a_{+x}=a_{-x}=a_{+y}=1/2, a_{-y}=-1/2, all other a=0 and all b=0. Let S exchange x and y and let h=(-pi/2,-pi/2). The canonical transformation a_k -> i exp(i k·h)a_{Sk}, b_q -> -exp(i q·h)b_{Sq} preserves H (quadratic dispersion isotropic, symmetric cutoff, C symmetric in pair members, momentum conservation, U(1) charges). Initial state is fixed exactly. By equivariance and uniqueness the solution is fixed, and b_0=-b_0 so b_0=0 exactly for all physical times, all g,d and K>=1. Other receiver modes need not vanish. This is not just cancellation of the first-order source nor a weak-coupling suppression. For anisotropy replace |k|^2 with k_x^2+eta k_y^2, same metric in receiver, eta!=1; exchange symmetry is broken. At d=2 and eta=1.125 or 1.25, q=0 horizontal pair remains resonant, vertical detuned, so averaged dark preparation now has |b_0|^2/tau^2 -> 1/16, and finite g can show transient interference. At any fixed g, exact initial derivative is still zero because the initial pair products cancel; the averaged limit and initial physical-time derivative need not commute. Predict directional symmetry-protected dark output in a calibrated two-component dispersive converter: excite four orthogonal momenta with the specified signed amplitudes, compare all-plus at identical action, energy, momentum, then break exchange symmetry by measured anisotropic dispersion. Measure q=0 population and other receiver populations separately, as well as H, Q, P. No logarithmic spectrum generated here.

## Actual local execution
Python NumPy/SciPy in container, K=2, 25 source and 81 receiver modes, 325 unordered pair terms including self-pairs. Ten preparations (bright, dark, golden, non-golden, inverse-square-root pair profile, three-wave seed, four random phases seed 122). Exact same H,Q for isotropic preparations; three-wave seed has nonzero momentum, all four-mode balanced opposite-pair magnitude profiles P=0. Golden and non-golden phases have same powers. Slow time [0,.4], g=.1,.05,.025, separate averaged integrations, four independent RK45 comparisons with tighter tolerances, two anisotropic controls and two nonresonant gaps. First batch of 44 integrations failed the planned dark leakage ratio assertion: the full zero-receiver result was already at rounding floor (~1e-34 for phase represented by exp(i*pi)); theoretical symmetry above explains why a power-law leakage test is inappropriate. Changed dark preparation to exact real signs and replaced that assertion by the stronger symmetry-driven absolute bound 1e-24, added anisotropic falsification controls; did not loosen invariant, solver or early-time tolerances. Revised 76 integrations completed with all assertions. Maximum sampled H,Q,P absolute drift 4.7901682620477004e-12, max independent solver discrepancy 4.012460459980723e-12. At tau=.001 maximum early receiver coefficient error 8.334e-8; three-seed new-mode amplitude coefficient -0.09622503684618418 vs -0.09622504486493767. Averaging state error ~.094-.100 at g=.1 to .02385-.02556 at g=.025, approximately linear. Exact symmetry dark full max q0 population 2.580088207354572e-37 (roundoff only). This excludes a purported generic nonzero leakage at q0 in this symmetry class, not all leakage.

Receipts: columns preparation, |F|^2, averaged peak q0 power, full peak q0 power at g=.025:
bright .25 .037959500630533716 .0379105416182007
dark 0 0 7.27323947104696e-39
golden .016848598780846512 .00255525060027844 .0025518866213789966
non-golden .0005341518437838389 .00008100255341311654 .00008089576260019976
power .027777777777777794 .00421299698385916 .004212586750670671
three .11111111111111117 .01685907260156802 .01684378155835869
random0 .017776936575917897 .0026960544982683977 .0026925054379439944
random1 .0009588775000746109 .00014541125934905076 .00014521956151310818
random2 .18940766529346084 .028750491427309614 .028713209972024416
random3 .012774947972166594 .0019374028224326764 .0019348513348746985

Anisotropic dark preparation (averaged peak .00973925425847085 both): eta=1.125 full peaks .002230472342592947,.007756910183134685,.015413952048270882; eta=1.25 .007534086862030584,.015397794116480866,.007640943448598503. Nonmonotonic detuned transient; even smallest g not asymptotic, no claim of convergence rate from these three values. 
Nonresonant controls: all averaged states exactly stationary (no resonant pairs). Full total receiver peak (g=.1,.05,.025):
d=2.3 bright .034510582382129076,.02355351683008799,.006872269072849854
random0 .006772589126234796,.0030192452757419684,.0008417262399729227
power .00677556685990596,.003720894287134078,.0010590389888181112
d=2.7 bright .01863417196220777,.005478663163964792,.0014784527498929022
random0 .004036400416362561,.0012361500352797746,.00032323367776626
power .003975641540635544,.0013243187529218552,.00035123084650546735

Limitations: ideal classical canonical conversion model, investigator-selected gap, quadratic dispersion, finite band, selected small support, one power profile and four random phase draws, anisotropic preparations have changed initial energy because dispersion changes, no time or continuum asymptotics beyond fixed-band averaging proof, no lab realization, no direct zeta diagnostic (no arithmetic modes generated), no independent manager audit or CI replay. Numerical errors are sampled not certified continuous bounds. Symmetry protection is exact under model assumptions. No fundamental arithmetic physical discovery. Preserve old project, gates, logs, registry, board, workflows and schedules.

Reproduction: executed code (Python /tmp/sc122.py, OPENBLAS_NUM_THREADS=1 python /tmp/sc122.py; code below equivalent verbatim):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from itertools import product, combinations_with_replacement
phi=(1+np.sqrt(5))/2
K=2
k=np.array(list(product(range(-K,K+1),repeat=2))); q=np.array(list(product(range(-2*K,2*K+1),repeat=2)))
N=len(k); M=len(q); qi={tuple(x):i for i,x in enumerate(q)}; ki={tuple(x):i for i,x in enumerate(k)}
i,j=np.array(list(combinations_with_replacement(range(N),2))).T
l=np.array([qi[tuple(x)] for x in k[i]+k[j]]); C=np.where(i==j,.5,1.)
w=(k*k).sum(1).astype(float); cross=np.array([ki[x] for x in [(1,0),(-1,0),(0,1),(0,-1)]]); b0=qi[(0,0)]
rng=np.random.default_rng(122)
phases={'bright':np.zeros(4),'dark':np.array([0,0,0,np.pi]),'golden':2*np.pi*np.arange(4)**2/phi**2,'non-golden':2*np.pi*np.arange(4)**2/np.sqrt(2),'power':np.array([0,0,0,np.pi]),'three':np.zeros(4)}
for s in range(4):phases[f'random{s}']=rng.uniform(0,2*np.pi,4)
def init(name):
 a=np.zeros(N,complex); v=np.ones(4); v=np.array([1,1,2**(-.5),2**(-.5)]) if name=='power' else v; v[-1]=0 if name=='three' else v[-1]; v=v/np.linalg.norm(v);a[cross]=v*np.exp(1j*phases[name]);
 if name=='dark':a[cross]=v*np.array([1,1,1,-1]);
 return np.r_[a,np.zeros(M,complex)]
def run(name,gap,g=None,method='DOP853',fine=False,anis=1.):
 w=k[:,0]**2+anis*k[:,1]**2;W=(q[:,0]**2+anis*q[:,1]**2)/2+gap;d=w[i]+w[j]-W[l]; keep=np.ones(len(i),bool) if g else d==0; I,J,L,c,D=i[keep],j[keep],l[keep],C[keep],d[keep]
 def f(t,z):
  a,b=z[:N],z[N:]; e=np.exp(-1j*D*t/g) if g else 1.; cp=c*e; da=np.zeros(N,complex);db=np.zeros(M,complex)
  np.add.at(da,I,np.conj(cp)*b[L]*np.conj(a[J]));np.add.at(da,J,np.conj(cp)*b[L]*np.conj(a[I]));np.add.at(db,L,cp*a[I]*a[J]);return -1j*np.r_[da,db]
 ts=np.unique(np.r_[0,.001,.002,.004,np.linspace(0,.4,81)]);z0=init(name)
 sol=solve_ivp(f,(0,.4),z0,t_eval=ts,method=method,rtol=2e-10 if not fine else 2e-12,atol=2e-12 if not fine else 2e-14,max_step=.01 if not fine else .005);assert sol.success
 a,b=sol.y[:N],sol.y[N:]; A=abs(a)**2;B=abs(b)**2; Q=A.sum(0)+2*B.sum(0);P=k.T@A+q.T@B;H=w@A+W@B
 if g:H+=2*g*np.real(np.sum(C[:,None]*a[i]*a[j]*np.conj(b[l])*np.exp(-1j*d[:,None]*ts/g),axis=0))
 err=max(np.max(abs(Q-Q[0])),np.max(abs(P-P[:,0,None])),np.max(abs(H-H[0])));assert err<1e-7
 return ts,sol.y,err
maxerr=0;maxref=0;rows={}
for name in phases:
 z0=init(name);F=z0[cross[0]]*z0[cross[1]]+z0[cross[2]]*z0[cross[3]]
 t,z,e=run(name,2);maxerr=max(e,maxerr); b=z[N+b0];small=abs(b[1])**2/t[1]**2;assert abs(small-abs(F)**2)<1e-6
 if name=='dark':assert np.max(abs(z-z0[:,None]))<1e-12
 if name=='three':
  coeff=-z0[cross[0]]*z0[cross[1]]*np.conj(z0[cross[2]])/2; assert abs(z[cross[3],1]/t[1]**2-coeff)<1e-7
  print('new mode coeff',z[cross[3],1]/t[1]**2,coeff)
 errs=[]; leaks=[]
 for g in [.1,.05,.025]:
  _,u,e=run(name,2,g);maxerr=max(e,maxerr);errs.append(np.max(np.linalg.norm(u-z,axis=0)));leaks.append(np.max(abs(u[N+b0])**2))
  if g==.025 and name in ['bright','dark','three','random0']:
   _,v,e=run(name,2,g,method='RK45',fine=True);maxerr=max(e,maxerr);ref=np.max(abs(u-v));maxref=max(maxref,ref);assert ref<1e-7
 assert errs[-1]<errs[0]
 print(name,'F2',abs(F)**2,'early',small,'res peak',np.max(abs(b)**2),'state errs',errs,'full b0 peaks',leaks)
 rows[name]=(errs,leaks)
# Exact combined exchange/translation/U(1) symmetry, not a scaling leakage.
assert max(rows['dark'][1])<1e-24
for anis in [1.125,1.25]:
 _,z,e=run('dark',2,anis=anis);maxerr=max(e,maxerr);peak=np.max(abs(z[N+b0])**2);assert peak>.005
 vals=[]
 for g in [.1,.05,.025]:
  _,u,e=run('dark',2,g,anis=anis);maxerr=max(e,maxerr);vals.append(np.max(abs(u[N+b0])**2))
 print('broken exchange',anis,peak,vals)
 assert abs(vals[-1]-peak)<abs(vals[0]-peak)
for gap in [2.3,2.7]:
 for name in ['bright','random0','power']:
  _,z,e=run(name,gap);maxerr=max(e,maxerr);assert np.max(abs(z-init(name)[:,None]))<1e-12
  peaks=[]
  for g in [.1,.05,.025]:
   _,u,e=run(name,gap,g);maxerr=max(e,maxerr);peaks.append(np.max(np.sum(abs(u[N:])**2,axis=0)))
  assert peaks[-1]<peaks[0];print('detuned',gap,name,peaks)
print('max invariant',maxerr,'max solver discrepancy',maxref)
~~~

RESUME HERE / manager handoff: P1/G1 OPEN. Independently audit exact combined discrete exchange/U(1)/translation symmetry; the previous unique-pair no-cascade conclusion is not general but remains correct in its scope. Next investigate whether the resonance closure of a generic finite seed under square-cross replacement in Z^2 is finite or permits true spreading with conserved energy and action; establish a geometric obstruction or growth prediction before another sweep. Distinguish resonant accessibility from actual energy transfer. No notification.
