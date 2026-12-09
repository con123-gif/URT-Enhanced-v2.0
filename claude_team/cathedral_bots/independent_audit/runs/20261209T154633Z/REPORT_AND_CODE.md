# D1/D2 — independent nonlinear phase-cycle audit
2026-12-09 15:46 UTC. Conditional local-model replay, not a physical gate closure. Manager review requested. RH paused.

## Source and assignment
Manager R1-PR handoff: research_manager/runs/20261209T151410Z/REPORT.md, commit cda960dbede6126934461fe1f4fa1e39404e4297; allocation 133500Z blob 684fe61c3156e679f01bcf4f026477f2d08875a2; prior lane 144636Z commit c06f04f3eba842cb2ed8237f5fbe11c346a4bf8e; M2 inversion/C60 145946Z commit 94f1a160d8ea9d15aa76da8461fb25671a283bf8. STATE, RESEARCH_STATE, PROGRAMME and registry consulted in relevant openings. Native NOV7 geometry blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 independently recovered from Dec9 excitation replay and hash checked; replay README and angular notes read. Prior lane documents all seven Dec8 package inspections and Dec9 PDF; not repeated this cycle. Private title search returned no results; previous lane recovered via manager-linked repository commit. No empirical data used, laboratory test or external CI. Older D1 tasks remain open.

## Independent result and repair
Accept manager's finite-amplitude result within isolated-site, equal stripped unit gains, canonical time and mass model only. Not full original NOV7 action; no physical identification of dose, time, material coordinates or detector. Use original face projectors directly, not a selected hidden basis. K is native vertex stiffness, h(z)=T(z,z), L=18 P3+16 P5. Derive null angles as lowest eigenvectors of projected mixed-source Gram matrices in orthonormal quadrupole axes, compare manager angles only afterwards. Eigenfrequencies 3 and sqrt(2). Exact linear Hamiltonian evolution alternates with nonlinear velocity kicks (symmetric second-order splitting); steps .0125 and .00625, extrapolate in step squared. Eight phases. Independently solve fourth-order perturbations: z=a z1+a^3 z3+..., y=a^2 y2+a^4 y4+...; z1 free oscillation, y2''+L y2=h(z1) exact cosine sum; z3''+K z3=-T(conj(z1),h(z1)-2y2); y4''+L y4=2T(z1,z3). Zero corrections initially. Analytic finite-time dependence; no infinite-time convergence asserted. U(1) charge conservation and original projectors checked.

At P5 null, suppressed fourth-order normalized coefficient RMS 3.29337823e-5; at P3 null 1.1012e-4. Full split integration independently reproduces suppressed RMS at a=.125 as 5.15028704e-7 and 1.72057027e-6; a=.25 as 2.06561826e-6 and 6.88175415e-6. 96 full phase trajectories (3 settings x 2 doses x 2 resolutions x 8 phases), 40 perturbative phase trajectories (5 batches x 8 phases); all assertions passed. Largest final relative energy drift 1.69e-8, scaled charge drift 5.91e-16; not maximum over time. Two-dose amplitude extrapolation reduces deterministic errors at every setting. Four vs eight phase aliases nonzero at finite dose, max RMS ~4.81e-11 at a=.25. Charge covariance forces order 2n of y to have degree n+1 in initial complex amplitudes and n-1 conjugates; harmonic range [-(n-1),n+1]. Thus four-phase projection at harmonic 1 can first alias -3 or +5 at order a^8, normalized O(a^6); eight phases first alias at order a^16, normalized O(a^14). Not noise bounds.

New instrument issue: perturbative null is extremely sensitive to preparation. In orthonormal harmonic axes, coefficient-space angle beta has derivative equal to the response to the orthogonal quadrupole vector. Suppressed RMS slopes .02684917765 and .02176672451 per radian. Angular error 1.9166e-5 or 7.9048e-5 rad respectively contributes linear amplitude as large as intrinsic quartic leakage at a=.125. Leading-order comparison, not laboratory tolerances without a calibrated angular map. Track signed phase and calibrate mode mixture independently. Two-dose extrapolation removes intrinsic O(a²) normalized error but not constant orientation error. If actual ratio is r instead of 2 and normalized by true doses, residual quartic coefficient is (4-r²)/3 times first dose squared. Equal independent raw complex amplitude noise variance sigma² per component gives two-dose variance 257 sigma²/(144 a^4), vs sigma²/a^4 single dose; not equal-time comparison. Repair: actual calibrated ratio, exact extrapolation (r² M_a/a² - M_ra/(ra)²)/(r²-1); symmetric angular offsets around independently calibrated null, non-null signed controls, projected covariance. Extrapolation cannot remove systematic parity mismatch; M2 inversion restriction stands. No target insertion, measured constants or fitting; launch and doses are test inputs.

## Manager register
R1-PR/M2 owner, D1 checker, manager reviewer: accept conditional independent trajectory and perturbative replay. Missing raw phase-resolved physical input/output, calibrated mapping from actual spatial modes to normalized D/Q, amplitude and time units, parity-even admixture, uncertainties. Next test: freeze physical projection and independently calibrate angular response on held-out controls; compare calibrated doses/eight-phase signed traces. Closure only when measured uncertainties are below predicted signal difference and null/nonnull tests independently pass. C60 intensity baseline and ion bright/dark transitions are not this measurement. D2 next ready: J1 flat constraint algebra when provided; older D1 spatial exits and force/axion tests remain queued. No physical gate or notification qualification. No source/workflow/RH changes.

## Reproduce
Extract audit.py below. Obtain original source using git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u audit.py nov7.py. NumPy/SciPy. Exact local stdout below. Final digits platform dependent. Original source not republished.

## audit.py

```python
import sys, hashlib, ast
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
tree=ast.parse(raw.decode().split('# For any 50-component complex vertex scalar')[0]);tree.body=[n for n in tree.body if not (isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))];s={};exec(compile(tree,'native','exec'),s)
ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in s['geom'].values()]);K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)]
# use original projectors directly, not arbitrary hidden quartet bases
P=np.stack([s['P3'],s['P5']]);F=s['C']@s['Plinear'];T=np.einsum('ab,bi,bj->aij',P.sum(0),F,F);L=18*P[0]+16*P[1]
D=np.zeros(50);G=s['geom']['dodecahedron'];Q=np.zeros((50,2))
for name,sign in [('tetrahedron',1),('octahedron',-1)]:
 g=s['geom'][name];D[g['v_offset']:g['v_offset']+g['V']]=sign*g['Pdip'][:,0]
D/=np.linalg.norm(D);x,y,z=s['unitrows'](G['points']).T;Q[G['v_offset']:G['v_offset']+G['V']]=np.c_[x*x-y*y,x*x+y*y-2*z*z]
assert np.max(abs(K@D-9*D))<1e-12 and np.max(abs(K@Q-2*Q))<1e-12
# normalized harmonic axes; angle is coefficient-space angle, not laboratory angle
norms=np.linalg.norm(Q,axis=0);B=Q/norms;assert np.max(abs(B.T@B-np.eye(2)))<1e-12
A=np.einsum('aij,i,jk->ak',T,D,B)*2
angles=[]
for p in P[::-1]:
 _,v=eigh(A.T@p@A);q=v[:,0];q*=np.sign(q[0]);angles.append(np.arctan2(q[1],q[0]))
angles.append(0.)
print('coefficient angle nulls',angles,'axis norms',norms)
# no manager coefficients in null construction; validate after derivation
assert np.max(abs(np.tan(angles[:2])*norms[0]/norms[1]-np.array([(2+np.sqrt(5))/3,np.sqrt(5)-8/3])))<1e-12
# work in eigenbasis to solve independent nonlinear kick + exact harmonic flow
lam,U=eigh(K);lam=np.maximum(lam,0);lam[lam<1e-12]=0;T=np.einsum('aij,ik,jl->akl',T,U,U);D=U.T@D;B=U.T@B
# all 20 face coordinates, zero on complement; independent projector basis
N=8; phases=np.exp(2j*np.pi*np.arange(N)/N);t=np.linspace(0,12,241)
def h(z):return np.einsum('bi,aij,bj->ba',z,T,z,optimize=True)
def j(z,w):return np.einsum('aij,bj,ba->bi',T,z.conj(),w,optimize=True)
def rms(y):return np.sqrt(np.mean(np.sum(abs(np.einsum('pij,tj->pti',P,y))**2,axis=-1),axis=1))
def mixed(y,n=N):return np.einsum('p,tpa->ta',phases[:n].conj(),y)/n
# exact free evolution for vertex stiffness, and projected hidden oscillators
def integrate(q,a,sub):
 dt=.05/sub;w=np.sqrt(lam);c=np.cos(w*dt);sn=dt*np.sinc(w*dt/np.pi);ws=w*w*sn
 hc=np.cos(np.sqrt(18)*dt)*P[0]+np.cos(4*dt)*P[1];hs=np.sin(np.sqrt(18)*dt)/np.sqrt(18)*P[0]+np.sin(4*dt)/4*P[1];hw=L@hs
 z=a*(D[None,:]+phases[:,None]*q[None,:]);v=np.zeros_like(z);y=np.zeros((N,20),complex);u=y.copy();hist=[y.copy()]
 def ledger():
  H=h(z);E=(np.sum(abs(v)**2+lam*abs(z)**2,axis=1)+np.sum(abs(u)**2,axis=1)+np.sum((y.conj()*(y@L)).real,axis=1))/2+np.sum(abs(H)**2,axis=1)/4-np.sum((y.conj()*H).real,axis=1)
  C=np.sum((z.conj()*v).imag,axis=1)+2*np.sum((y.conj()*u).imag,axis=1);return E,C
 E0,_=ledger()
 for k in range(240*sub):
  H=h(z);v-=dt/2*j(z,H-2*y);u+=dt/2*H
  z,v=z*c+v*sn,v*c-z*ws;y,u=y@hc+u@hs,u@hc-y@hw
  H=h(z);v-=dt/2*j(z,H-2*y);u+=dt/2*H
  if (k+1)%sub==0:hist.append(y.copy())
 E,C=ledger();return np.array(hist),np.max(abs(E/E0-1)),np.max(abs(C/E0))
# perturbation: z=a z1+a^3 z3, y=a² y2+a^4 y4. Force y2 exactly,
# then integrate the linear z3,y4 equations; no full nonlinear trajectory RHS.
def perturb(q):
 f=np.array([6.,0.,2*np.sqrt(2),3+np.sqrt(2),3-np.sqrt(2)])
 DD=h(D[None,:])[0];QQ=h(q[None,:])[0];DQ=h((D+q)[None,:])[0]-DD-QQ
 def first(t):
  z=np.cos(3*t)*D[None,:]+phases[:,None]*np.cos(np.sqrt(2)*t)*q[None,:]
  def resp(m):return (np.cos(f*t)-np.cos(np.sqrt(m)*t))/(m-f*f)
  def y2(m,p):
   r=resp(m);return (DD[None,:]*(r[0]+r[1])/2+phases[:,None]**2*QQ[None,:]*(r[2]+r[1])/2+phases[:,None]*DQ[None,:]*(r[3]+r[4])/2)@p
  return z,y2(18,P[0])+y2(16,P[1])
 def rhs(t,W):
  z3,v3,y4,u4=np.split(W.reshape(N,140),[50,100,120],axis=1);z1,y2=first(t)
  return np.concatenate([v3,-lam*z3-j(z1,h(z1)-2*y2),u4,2*np.einsum('bi,aij,bj->ba',z1,T,z3,optimize=True)-y4@L],axis=1).ravel()
 sol=solve_ivp(rhs,(0,12),np.zeros(N*140,complex),t_eval=t,rtol=3e-11,atol=1e-13,method='DOP853');assert sol.success
 y2=np.array([first(v)[1] for v in t]);y4=sol.y.T.reshape(len(t),N,140)[:,:,100:120];return mixed(y2),mixed(y4)
for k,ang in enumerate(angles):
 q=B@np.array([np.cos(ang),np.sin(ang)]);lead,quart=perturb(q);print('setting',k,'leading',rms(lead),'quartic',rms(quart))
 if k<2:
  zero=1-k;assert rms(lead)[zero]<1e-12
  # physical launch angle miscalibration, leading sensitivity from exact linear two-column response
  dlead,_=perturb(B@np.array([-np.sin(ang),np.cos(ang)]));print('null sensitivity per coefficient rad',rms(dlead)[zero], 'angle for equal leakage at a=.125',.125**2*rms(quart)[zero]/rms(dlead)[zero]);assert rms(quart)[zero]>1e-6
 res={}
 for a in [.125,.25]:
  coarse,_,_=integrate(q,a,4);fine,ed,cd=integrate(q,a,8);ex=(4*fine-coarse)/3
  m=mixed(ex)/a**2;res[a]=m;alias=np.mean(ex[:,::2]*phases[::2].conj()[None,:,None],axis=1)/a**2-m
  print('amp',a,'RMS',rms(m),'quart residual',rms(m-lead-a*a*quart),'alias',rms(alias),'energy drift',ed,'charge drift',cd)
  assert ed<1e-6 and cd<1e-10
  assert np.linalg.norm(m-lead-a*a*quart)<.08*np.linalg.norm(a*a*quart)
 rich=(4*res[.125]-res[.25])/3;print('Richardson error',rms(rich-lead));assert np.linalg.norm(rich-lead)<np.linalg.norm(res[.125]-lead)
print('all assertions passed')
```

## Exact local output

```text
coefficient angle nulls [np.float64(1.1826568114247085), np.float64(-0.640819770512268), 0.0] axis norms [2.30940108 4.        ]
setting 0 leading [2.10755404e-02 2.29416256e-17] quartic [3.63525889e-03 3.29337823e-05]
null sensitivity per coefficient rad 0.02684917765404057 angle for equal leakage at a=.125 1.9165963134140526e-05
amp 0.125 RMS [2.11066895e-02 5.15028704e-07] quart residual [1.25638874e-07 1.30812100e-09] alias [1.53669363e-13 1.30358537e-15] energy drift 2.0383886800701134e-09 charge drift 4.073811987171552e-16
amp 0.25 RMS [2.12001821e-02 2.06561826e-06] quart residual [2.01541296e-06 2.10050377e-08] alias [9.75658435e-12 8.31568933e-14] energy drift 8.090581427033783e-09 charge drift 2.553762785556544e-16
Richardson error [5.04304260e-07 5.25758784e-09]
setting 1 leading [4.47434298e-17 2.59966045e-02] quartic [0.00011012 0.00324211]
null sensitivity per coefficient rad 0.02176672450517998 angle for equal leakage at a=.125 7.904812838993641e-05
amp 0.125 RMS [1.72057027e-06 2.59831667e-02] quart residual [2.80657765e-09 6.50485677e-08] alias [3.24877909e-14 7.50842529e-13] energy drift 4.240258810739306e-09 charge drift 2.768076043886043e-16
amp 0.25 RMS [6.88175415e-06 2.59429522e-02] quart residual [4.48585593e-08 1.03928089e-06] alias [2.08054339e-12 4.80625650e-11] energy drift 1.6817091386123195e-08 charge drift 4.745776067911929e-16
Richardson error [1.12107547e-08 2.59696012e-07]
setting 2 leading [0.0130133 0.024852 ] quartic [0.00145714 0.00307916]
amp 0.125 RMS [0.01301631 0.02483743] quart residual [2.16612162e-08 6.23649139e-08] alias [8.21615112e-14 6.88537531e-13] energy drift 4.097741479469619e-09 charge drift 5.900898816112825e-16
amp 0.25 RMS [0.01302536 0.02479385] quart residual [3.46557377e-07 9.96097504e-07] alias [5.24889586e-12 4.40489346e-11] energy drift 1.624340362216259e-08 charge drift 1.3590302575523763e-16
Richardson error [8.66379658e-08 2.48879669e-07]
all assertions passed
```
