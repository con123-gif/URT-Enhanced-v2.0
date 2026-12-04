# AS65 — phase-prepared recovery of the bare saddle clock is not autonomous locking (2026-12-04)

Manager handoff: extend AS64 b8395ac5d7de314a068577ef65f3f92301ac85d1, within arithmetic spectrum lane (M60 board d2a59d12). Read AS64 commit, root AGENTS, research state/log and protocol excerpts, continuity protocol, ARITHMETIC_SPECTRUM head/tail and board head/tail. Cathedral CI summary 06:34:41 PASS a7a3990 is not verification of AS65. Historical auxiliary notes not exhaustively recovered. Independent RH physics mandate takes precedence over Cathedral queue; no protected files, schedules or board edits.

Physical hypothesis: a reciprocally coupled mechanical receiver may return energy coherently and restore logarithmic saddle delay without an externally fixed phase. Extend the AS64 pendulum to multiple independently specified oscillator modes. Dimensionless H=p²/2+1-cos x+sum_j(P_j²+omega_j² q_j²)/2+g sin² x sum_j c_j q_j; energy V0, time sqrt(I/V0), mass-normalized receivers; sum c_j²=1. Autonomous reciprocal forces, no zeta or prime data, no dissipative attractor. Initial x=0, p>0 set to match H=2-d in every run. Same modal energies in optimal, opposite and random-phase controls; rest control redistributes initial energy into pendulum. Coupling vanishes at saddle, so for d>0 no saddle crossing possible. At first turn, gap 1+cos x=d+E_receiver+interaction exactly.

Independent weak-coupling prediction on bare outgoing separatrix x_s(t)=pi-4 atan(exp(-t)). Define z_j=P_j+i omega_j q_j, then z_j'=i omega_j z_j-g c_j sin² x. Exact on ANY trajectory: exp(-i omega_j t)z_j(t)=z_j(0)-g c_j integral_0^t sin² x(u) exp(-i omega_j u)du. On prescribed outgoing separatrix define b_j=g c_j integral_0^infinity sin² x_s(u) exp(-i omega_j u)du. Residual receiver energy is exactly E_res=sum |z_j(0)-b_j|²/2 on this prescribed path in the infinite-time rotating frame. Zero residual requires the entire vector preload z(0)=b, not just its energy. This is cancellation of outgoing excitation, not merely no NET energy change. The latter is a different condition. A phase-only matched-energy preparation z_j(0)=b_j exp(i theta_j) gives E_res=2 sum |b_j|² sin²(theta_j/2). At independent uniform random phases, E_res<=d requires every |sin(theta_j/2)|<=sqrt(d/2)/|b_j|, hence its probability is at most product_j [2/pi asin(min(1,sqrt(d/2)/|b_j|))], for all nonzero b_j. This is an exact upper bound for the prescribed-path diagnostic only. At fixed nonzero b_j and d->0 it is O(d^(N/2)). In baseline eight-mode flat coupling at d=1e-7 the bound is 7.868834243e-12 (modal magnitudes .00448935 down to .00252242). No uniform error enclosure transfers this probability to full reciprocal motion. The initial phases are prepared for a diagnostic, never applied during autonomous evolution.

Executed local container Python/SciPy 113 first excursions, including 15 material models (one single mode, four power-law and three random profiles each at N=4 and 8), 60 independent random phase controls, opposite-phase and resting controls, seven phase-angle tests and one tighter repeat. Four trajectories extended 400 time units after first return, yielding 131 subsequent center-to-center intervals. Initial script failed at N=4 due to broadcasting in the energy diagnostic (w*q with matrix q); corrected frequency broadcasting, reran entire script; all final assertions passed. No simulated observation substituted for execution.

Receipt: g=.01,d=1e-7. Bare analytic time 19.58383177297208. Optimal first-return range 19.58382049691444 to 19.583824141052443; maximum turning receiver energy 1.20145820081026e-15. Random first-return range 11.777729286258872 to 14.279909532334537. Median relative nonoptimal energy prediction error 6.489282237293059e-5. Single mode phase errors theta=0,.01,.03,.1,.3,1,pi produce times 19.58382060,19.52417892,19.14366331,17.61828057,15.56060026,13.24535057,11.77655238. For the single-mode optimal long trajectory 32 subsequent intervals range 11.05226215–14.99423911; eight-mode optimal 34 intervals range 10.54106282–12.26207187. Opposite controls: single 32 intervals 11.77548588–12.47092264; eight-mode 33 intervals 10.97063712–12.22835729. Thus first-pass cancellation works but does not persist over the observed repeated returns. Maximum sampled energy discrepancy 2.979705371330965e-11, turning ledger discrepancy 6.74439425581885e-13, tighter first-return difference 3.112175441799536e-6. No assertion about all initial states or all times.

Reproduction: save following as as65.py, run OPENBLAS_NUM_THREADS=1 python as65.py (creates as65_results.json in working directory).

~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.special import ellipk
import json
rng=np.random.default_rng(651204)
# Coupling sin^2 x, independent oscillator bath; unit total squared coupling.
g=.01; d=1e-7
models=[('single',np.array([1.]),np.array([1.]))]
for n in (4,8):
 w=np.linspace(.5,2,n)
 for p in (-1,0,1,2):
  a=w**p;models.append((f'power{p}_{n}',w,a/np.linalg.norm(a)))
 for k in range(3):
  w=np.sort(rng.uniform(.5,2,n));a=rng.uniform(.3,1.7,n);models.append((f'random{k}_{n}',w,a/np.linalg.norm(a)))
def run(w,c,z,d=d,tol=2e-12,long=False):
 n=len(w);q=z.imag/w;P=z.real;E0=np.sum(abs(z)**2)/2
 y=np.r_[0,np.sqrt(2*(2-d-E0)),q,P]
 def rhs(t,y):
  x,p=y[:2];q=y[2:2+n];P=y[2+n:];return np.r_[p,-np.sin(x)-g*np.dot(c,q)*np.sin(2*x),P,-w*w*q-g*c*np.sin(x)**2]
 def H(Y):
  x,p=Y[:2];q=Y[2:2+n];P=Y[2+n:];return p*p/2+1-np.cos(x)+np.sum(P*P+(w.reshape((-1,)+(1,)*(q.ndim-1))*q)**2,axis=0)/2+g*np.sum(c.reshape((-1,)+(1,)*(q.ndim-1))*q,axis=0)*np.sin(x)**2
 def turn(t,y):return y[1]
 turn.direction=-1
 def center(t,y):return y[0]
 center.direction=-1;center.terminal=True
 s=solve_ivp(rhs,(0,100),y,events=(turn,center),rtol=tol,atol=tol*.01,max_step=.2)
 assert s.success and len(s.t_events[0])==len(s.t_events[1])==1
 v=s.y_events[0][0]; E=np.sum(v[2+n:]**2+(w*v[2:2+n])**2)/2;gap=1+np.cos(v[0]);inter=g*np.dot(c,v[2:2+n])*np.sin(v[0])**2
 err=max(abs(H(s.y)-(2-d)))
 times=[]
 if long:
  def crossing(t,y):return y[0]
  s2=solve_ivp(rhs,(0,400),s.y[:,-1],events=crossing,rtol=tol,atol=tol*.01,max_step=.2)
  assert s2.success
  times=np.diff(s2.t_events[0]).tolist();err=max(err,max(abs(H(s2.y)-(2-d))))
 return dict(T=float(s.t[-1]),E=float(E),gap=float(gap),ledger=float(abs(gap-d-E-inter)),err=float(err),times=times)
def optimal(w,c):
 def f(t):return np.sin(np.pi-4*np.arctan(np.exp(-t)))**2
 return g*c*np.array([quad(lambda t:f(t)*np.cos(a*t),0,40,epsabs=1e-12)[0]-1j*quad(lambda t:f(t)*np.sin(a*t),0,40,epsabs=1e-12)[0] for a in w])
rows=[]
for name,w,c in models:
 z=optimal(w,c)
 for label,phase in [('optimal',np.zeros(len(w))),('opposite',np.full(len(w),np.pi))]+[(f'random{i}',rng.uniform(-np.pi,np.pi,len(w))) for i in range(4)]:
  zz=z*np.exp(1j*phase); pred=np.sum(abs(zz-z)**2)/2
  rows.append(dict(model=name,n=len(w),case=label,pred=float(pred),**run(w,c,zz,long=(name in ['single','power0_8'] and label in ['optimal','opposite']))))
 # rest control same total energy but no preload
 rows.append(dict(model=name,n=len(w),case='rest',pred=float(np.sum(abs(z)**2)/2),**run(w,c,0*z)))
# phase-angle law and detuning refinement for one model; all initial energies matched
w,c=models[0][1:];z=optimal(w,c)
phase_rows=[]
for theta in [0,.01,.03,.1,.3,1,np.pi]:
 zz=z*np.exp(1j*theta);phase_rows.append(dict(theta=theta,pred=float(np.sum(abs(zz-z)**2)/2),**run(w,c,zz)))
ref=run(w,c,z,tol=2e-13)
# null uncoupled analytic clock compared to tuned preload
bare=2*ellipk(1-d/2)
opt=[r for r in rows if r['case']=='optimal'];control=[r for r in rows if r['case'].startswith('random')]; nonopt=[r for r in rows if r['case']!='optimal']
base=opt[0]
summary=dict(runs=len(rows)+len(phase_rows)+1,bare=bare,optimal_T_range=[min(r['T'] for r in opt),max(r['T'] for r in opt)],random_T_range=[min(r['T'] for r in control),max(r['T'] for r in control)],optimal_E_max=max(r['E'] for r in opt),max_err=max(r['err'] for r in rows+phase_rows+[ref]),max_ledger=max(r['ledger'] for r in rows+phase_rows+[ref]),median_nonoptimal_relative_prediction_error=float(np.median([abs(r['E']/r['pred']-1) for r in nonopt])),ref_T_diff=abs(ref['T']-base['T']),phase_rows=phase_rows,long=[r for r in rows if r['times']])
print(json.dumps(summary,indent=2))
assert summary['max_err']<1e-8 and summary['max_ledger']<1e-8 and summary['ref_T_diff']<.001
assert summary['median_nonoptimal_relative_prediction_error']<.01 and summary['optimal_E_max']<d*.01
with open('as65_results.json','w') as f:json.dump(dict(summary=summary,rows=rows),f,indent=2)
~~~

Additional executed bound calculation: z=optimal(*next((w,c) for name,w,c in models if name=='power0_8')); print(np.prod(2/np.pi*np.arcsin(np.minimum(1,np.sqrt(d/2)/abs(z)))) (same result to displayed precision).

Falsifiable physical prediction: with calibrated conservative pendulum and independently measured receiver frequencies and couplings, precompute outgoing pulse transforms. Prepare matched total energy and matched per-mode energy with varied phases; measure turning angle, receiver energies, and subsequent intervals. Delays near bare logarithmic clock should require small residual vector, not just total energy or frequency match. Test persistence without phase resets; finite noise and damping must be measured. Exact rotating-frame equation and prescribed-path probability bound CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; full reciprocal evidence finite simulation only. Investigator-selected potential, coupling, bath frequencies and finite horizon; no continuous bath limit, no laboratory validation, no spectral arithmetic statistic or CI replay. No proof that self-locking is impossible in other architectures, no novelty claim. No substantial fundamental discovery or decisive broad RH-as-physics falsification.

RESUME HERE: retire repeated finite oscillator preload sweeps; test genuinely propagating local elastic receiver driven by conservative collision, derive its radiation impedance and outgoing energy from independent lattice dispersion, compare with random and power-law material controls at equal input energy. Coordinate with manager before overlapping other lanes. Distinguish coherent phase return from spatially escaping energy; no tuning toward zeta modes. P1/G1 remain OPEN. No user notification, schedules unchanged.
