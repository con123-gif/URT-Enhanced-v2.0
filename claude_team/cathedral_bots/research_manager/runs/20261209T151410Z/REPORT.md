# R1 — Autonomous phase-cycle backreaction and full-programme handoff
9 December 2026, 15:14 UTC. Conditional model construction, locally executed; not physical gate closure. No RH work.

## Scope and provenance
Native NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, recovered from excitation replay and J1 private ZIP; hash verified. Only geometry prefix, excluding Delta and eta definitions, executed. Read AGENTS, registry/STATE/RESEARCH_STATE/PROGRAMME openings, 133500Z allocation and full manager reports 135223Z and 141134Z, latest sibling report excerpts (all 14) and private J1, M2, S1 and D2 reports. Earlier manager and worker reports document seven Dec8 archive inspections; not independently reread here. Dec9 replay README read; private PDF not reread. Library title search failed; recent listing recovered named checkpoints, including entropy. No empirical data entered this test. No measured or frozen target constants. Equal stripped unit gains, isolated site, external canonical time, unit masses, and coordinate Hamiltonian inherited conditional premises. This is not the full NOV7 action with native entropy/history feedback or gauge clock.

## 1. A finite-amplitude measurement protocol on an autonomous, reciprocal system
Use all 50 real-geometry vertex coordinates complexified and both four-dimensional hidden sectors. K is the vertex block of D^2+Cbridge; T_a = sum_f P_fa F_fi F_fj, F=C Plinear; h_a(z)=z^T T_a z. The conserved energy is E=(|zdot|²+z* K z+|ydot|²+sum mu_a |y_a|²)/2 + |h|²/4 - Re(y* h). Real-coordinate differentiation gives zddot=-Kz-sum_a T_a conjugate(z)(h_a-2y_a), yddot=h-mu y. Multiplication symmetry z→exp(iθ)z,y→exp(2iθ)y yields conserved Im(z* zdot+2 y* ydot). Completing the square gives positive quartic coefficient 1/4-1/(2mu), so E is bounded below and controls velocities and active coordinates. Flat directions are not confined; on a finite time interval velocities bound the flat coordinates. Smooth ODE global finite-time existence follows; no attracting state claimed.

Prepare z(0)=a(D+i^p Q(c)), p=0,1,2,3, velocities and hidden variables zero. D is the normalized tetra/octa dipole and Q(c) the normalized dodeca diagonal quadrupole from 135223Z. K D=9D, K Q=2Q, numerically independently checked. No external driving after preparation. Define M_a(t)=sum_p i^(-p)y_p(t)/4. Analytic small-a solution z=a z1+O(a³), y=a² y2+O(a⁴) follows by smooth analytic dependence and z→-z symmetry. Leading M/a² = H/2 [R_mu(3+sqrt2,t)+R_mu(3-sqrt2,t)], H=2T(D,Q), R_mu(f,t)=(cos(ft)-cos(sqrt(mu)t))/(mu-f²). Initial conditions are zero and this is the forced oscillator Green function. At the two geometric null settings, the leading suppressed channel is zero; unlike the static linear propagation, full dynamical backreaction introduces a generic O(a⁴) mixed signal. M2's recent result independently shows the native dipole is not purely inversion odd; its all-order inversion theorem has a different premise, so no conflict. The finite-amplitude calculation below tests the actual mixed-parity launch.

At both null settings, the normalized suppressed RMS increases approximately fourfold on doubling small a. This is a quantitative distinction from an exact all-order symmetry null. Use two predeclared amplitudes a and 2a and estimate M_lead=(4 M_a/a²-M_(2a)/(2a)²)/3: analytic O(a²) error cancels, leaving O(a⁴) for fixed observation duration; this is an extrapolation of a well-defined observable, not tuning a coupling. Compare also c=0 non-null control. With a=.125, Richardson decreases both channel errors for all settings. This provides a direct protocol for measuring the perturbative null despite nonlinear backreaction. Physical detector calibration, timescale, actual mode preparation and projected amplitude readout remain missing. No claim of observed data or spontaneous hidden occupation.

Execution count: 3 settings x 5 amplitudes x 4 phase cycles = 60 DOP853 trajectories, plus 3 x 4 RK45 = 12 independent algorithm controls, 72 total. 241 times per trajectory. Maximum relative energy drift 1.32e-9, scaled charge drift below 6e-17; RK45 vs DOP853 max difference 1.29e-10. All assertions passed; exact local stdout appended. The phase and amplitude controls are designed test inputs, not predicted naturally selected values. Shared RHS across integrators means this is an algorithm cross-check, not independent physical validation.

## 2. Dependency crosswalk and concrete handoff
Maintain 133500Z open-problem allocation, all gates open. A/P2→A1,A2,G1,G2,H1,H2,J1; B/P1/P4→B1,B2,S1; C,D→C1,N1,S1,L1; E/P3→M1,M2,N2,T1,T2,E2,L1,L2; F/P5→D1,D2,V1 and all upstream. No gate changes. R1-PR dynamic phase-cycle extension: M2 owner, D1 checker, independent next test implement exact physical angular input map and two-amplitude phase cycle with dose/readout uncertainties, isolate leading null versus finite-power leakage; reproduce full trajectory or independent Hamiltonian integrator. C60 intensity literature is not signed readout. R1-QO remains J1 owner, V1 checker: finite local ordering is independently reproduced by D2; actual microscopic quantization and same-action spatial measure are open. Tail bound and finite-cutoff signs must not be promoted to full ground-state or pressure theorem. R1-flat J1 owner, D2 checker, B1/C1 inputs: derive spatial gauge constraint algebra for 45 exact edge gradients; distinguish shift-gauge generators from flat physical radial modes; obtain normalizable physical state without deleting radial degrees of freedom. J1's Haar limit theorem conditional; open-ground vs closed-ring conditional trace differ. R1-PR-C60 remains M2/D1. Oldest ready items B2,L2,E2,T2,S2 continue in parallel; do not make them depend on hidden-shell closure. E2/T2 need same stress/scale action before comparing conformal budget. S2 rotate real benchmark instead of extending strip indefinitely.

| Lane | latest run UTC and commit verified via path history | Pickup / next distinct falsifiable deliverable |
|---|---|---|
| A1/A2 URT control | 142835 0649f2a8bb384531474d2d8a0c9dceac9a7d4831 | Coherent 3D recapture; derive clock/preparation and source-energy balance, not equal reciprocal rates again |
| G1/G2 geometry | 142753 fc2b63af39c69aff85c91ad8b9fbb43a2aa2dd25 | Fixed-charge winding branch; integrate unprepared capture and monitor all orientations/exit labels |
| H1/H2 hidden | 144103 45911e7b6b9acd8c6b70c7b8c6fa295b1b884e35 | Neutral inverse production elapsed-time shell; coordinate E1 on actual reservoir occupation; compare event and residence measures |
| E1/E2 exchange | 145630 ccdbca8ec9cbdbe53dedc1fa8add4d80fe06a926 | A4 recapture + conformal expansion pickup; derive work/stress in common dynamics and time occupancy |
| T1/T2 entropy | 143814 42331d47060519dae1ca66df6286bfc20520548c | Explicit all-N contact and Wick pickup confirmed; m>=3 certified tail and spatial curvature interval; T2 conserved stress ledger with E2 |
| B1/B2 source | 141904 08bc9f808250aa123184e629ee61afd5a6ae63b7 | Q55 kinetic closure and source Ward; charge-one generators and C10/C12/C13 on finite candidates; shared constraint count with J1 |
| C1 gauge | 142424 9c1af6902e7aaab639eaab757bfc810b7dae597d | Toron stability conditional Q161; compact patch weights and all-volume joined Ward residual, not NOV7 normalization |
| N1/N2 spectral | 142732 f06f7864696553808ac296823760e5f4c09da05a | Eighth-order Wick and Wilson convergence failure; directional error budget, independent scale mapping and conserved unit source |
| M1/M2 observables | 145946 94f1a160d8ea9d15aa76da8461fb25671a283bf8 | Explicit channel-null pickup, inversion-pure contrast and C60 projection; phase-sensitive amplitude test with two-dose correction, separate older M1 map |
| L1/L2 continuum | 142616 e71a84b29c5149e69456f4c77cf8321120c5c66e | Matched scalar corrections and vacuum rank-two candidate; actual pole eigenbranch and native Weyl action |
| S1/S2 native | 150621 1374a0adf481a7ccafc9da95cce4bc4f83c5a433 | Shared temporal strip pickup; dressed non-Nyquist response with convergence; independent S2 application rotation |
| J1 integration | 145836 5ded6e0e07d4f693615b33573d31643f2081a52c | Flat-sector factorization, regulated Haar limit; canonical constraint algebra and common state |
| V1 exact | 141459 33208b49bd98469b190a19904373451ba044d764 | Coarse entropy contraction older item pickup; next certified parity/tail bounds and finite energy enclosure |
| D1/D2 audit | 144636 c06f04f3eba842cb2ed8237f5fbe11c346a4bf8e | Independent finite Fock replay and affine drift correction explicitly picked up; verify nonlinear dose correction and real calibration |
| R1 manager | 141134 27c4cc89caec54202d56d2128785539075a5aed6 | This checkpoint; next exact J1 flat gauge quotient and active common-state response |

All 15 roles had recent public runs; no current absent publication found. Historical backfill not completed; no sibling writes. Private latest filenames recovered for 14 roles including entropy; only selected bundles fully inspected, not every archive. Latest reports with compressed bundles reviewed at header level only except selected materialized reports. No claim of missed schedules based on publication alone. The reports are candidates, not promoted results. Independent audit reproduced earlier finite quantization within its conditional scope, not physical identification. None qualifies for user notification. No original source or RH change; schedules unchanged.

## Reproduce
Use Python NumPy/SciPy. `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`; extract the script below as phase_backreaction.py; `OPENBLAS_NUM_THREADS=1 python -u phase_backreaction.py nov7.py`. Local stdout follows; final digits platform dependent. No CI or laboratory validation.

```python
"""Autonomous finite-amplitude phase cycle in equal-gain native portal model.
Run OPENBLAS_NUM_THREADS=1 python phase_backreaction.py nov7.py.
Canonical time, isolated site, unit masses, stripped gains are assumptions.
"""
import sys, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)]
P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)])
F=s['C']@s['Plinear'];T=np.einsum('fa,fi,fj->aij',P,F,F);mu=np.repeat([18.,16.],4)
D=np.zeros(50);Q=np.zeros((50,2))
for name,sgn in [('tetrahedron',1),('octahedron',-1)]:
 g=s['geom'][name];D[g['v_offset']:g['v_offset']+g['V']]=sgn*g['Pdip'][:,0]
D/=np.linalg.norm(D);g=s['geom']['dodecahedron'];x,y,z=s['unitrows'](g['points']).T
Q[g['v_offset']:g['v_offset']+g['V'],:]=np.c_[x*x-y*y,x*x+y*y-2*z*z]
def h(z):return np.einsum('aij,i,j->a',T,z,z)
def rhs(t,w):
 z,v,y,u=np.split(w,[50,100,108]);H=h(z);J=np.einsum('aij,j->ai',T,z.conj())
 return np.r_[v,-K@z-J.T@(H-2*y),u,H-mu*y]
def ledger(w):
 z,v,y,u=np.split(w,[50,100,108]);H=h(z)
 E=(np.vdot(v,v)+np.vdot(z,K@z)+np.vdot(u,u)+np.vdot(y,mu*y)).real/2+np.vdot(H,H).real/4-np.vdot(y,H).real
 C=(np.vdot(z,v)+2*np.vdot(y,u)).imag
 return E,C
# Both inputs are native stiffness eigenvectors; analytic response to product of cosines.
t=np.linspace(0,12,241);wd=np.sqrt(D@K@D); assert np.linalg.norm(K@D-wd**2*D)<1e-10
print('dipole frequency',wd)
def run(a,q,method='DOP853',tol=2e-11):
 ys=[];ed=qd=0
 for p in range(4):
  w=np.r_[a*(D+1j**p*q),np.zeros(66)].astype(complex)
  if method=='RK45': tol=1e-10
  sol=solve_ivp(rhs,(0,t[-1]),w,t_eval=t,rtol=tol,atol=tol*.01,method=method);assert sol.success
  E,C=ledger(w);ld=np.array([ledger(v) for v in sol.y.T]);ed=max(ed,np.max(abs(ld[:,0]-E))/E);qd=max(qd,np.max(abs(ld[:,1]-C))/E)
  ys.append(sol.y[100:108].T)
 Y=np.array(ys);mixed=np.mean(Y*np.array([1,-1j,-1,1j])[:,None,None],axis=0)
 assert ed<2e-7 and qd<2e-7
 return mixed/a**2,ed,qd
for c,zero in [((2+np.sqrt(5))/3,1),(np.sqrt(5)-8/3,0),(0.,None)]:
 q=Q@np.array([1,c]);q/=np.linalg.norm(q);wq=np.sqrt(q@K@q);assert np.linalg.norm(K@q-wq**2*q)<1e-10
 H=2*np.einsum('aij,i,j->a',T,D,q)
 def cos_resp(f):
  # none of the frequencies in this test is resonant; use exact resonant limit otherwise
  d=mu-f*f;out=np.empty((len(t),8));ok=abs(d)>1e-10
  out[:,ok]=(np.cos(f*t[:,None])-np.cos(t[:,None]*np.sqrt(mu[ok])))/d[ok]
  out[:,~ok]=t[:,None]*np.sin(f*t[:,None])/(2*f)
  return out
 linear=(cos_resp(wd+wq)+cos_resp(wd-wq))*H/2
 norm=lambda a: np.linalg.norm(a,axis=0) if False else np.sqrt(np.mean(np.sum(abs(a.reshape(len(t),2,4))**2,axis=2),axis=0))
 print('setting',c,'quadrupole frequency',wq,'analytic RMS',norm(linear))
 if zero is not None:assert norm(linear)[zero]<1e-12
 res={}
 for a in [.125,.25,.5,1.,2.]:
  y,ed,qd=run(a,q);res[a]=y;print('amp',a,'RMS',norm(y),'error',norm(y-linear),'ledger',ed,qd,flush=True)
 # remove leading O(a^2) correction to normalized mixed amplitude, using amplitudes fixed before solving
 r=(4*res[.125]-res[.25])/3
 print('Richardson error',norm(r-linear))
 assert np.linalg.norm(r-linear)<np.linalg.norm(res[.125]-linear)
 if zero is not None:
  assert norm(res[.25])[zero]>1e-10
  print('leakage normalized ratios',norm(res[.25])[zero]/norm(res[.125])[zero],norm(res[.5])[zero]/norm(res[.25])[zero])
 y,ed,qd=run(.5,q,'RK45');print('independent RK45 max',np.max(abs(y-res[.5])), 'ledger',ed,qd);assert np.max(abs(y-res[.5]))<1e-8
print('all assertions passed')
```

## Exact local output
```text
dipole frequency 3.0
setting 1.4120226591665965 quadrupole frequency 1.414213562373095 analytic RMS [2.10755404e-02 2.13747698e-17]
amp 0.125 RMS [2.11066895e-02 5.15028704e-07] error [5.68652347e-05 5.15028704e-07] ledger 2.2182344395911591e-10 2.2778226780399892e-17
amp 0.25 RMS [2.12001821e-02 2.06561821e-06] error [2.28231557e-04 2.06561821e-06] ledger 1.8111943858219382e-10 2.0036914344506063e-17
amp 0.5 RMS [2.15746675e-02 8.36450623e-06] error [9.25102029e-04 8.36450623e-06] ledger 5.1354239401477196e-11 3.792434793808316e-17
amp 1.0 RMS [2.30708367e-02 3.58805210e-05] error [3.87837903e-03 3.58805210e-05] ledger 1.8012647052726903e-11 1.419867584318931e-17
amp 2.0 RMS [0.02849043 0.0002246 ] error [0.01745771 0.0002246 ] ledger 1.2511113617546658e-11 5.937791266916069e-17
Richardson error [5.04322942e-07 5.25760055e-09]
leakage normalized ratios 4.010685612953182 4.049396050082896
independent RK45 max 1.2889521047720898e-10 ledger 1.2503251137428276e-09 1.8310840824877093e-18
setting -0.4305986891668767 quadrupole frequency 1.414213562373095 analytic RMS [3.20760794e-17 2.59966045e-02]
amp 0.125 RMS [1.72057026e-06 2.59831667e-02] error [1.72057026e-06 5.06257970e-05] ledger 2.0663045999281782e-10 1.581133803110199e-17
amp 0.25 RMS [6.88175310e-06 2.59429523e-02] error [6.88175310e-06 2.02117769e-04] ledger 1.6832488812517646e-10 1.8477265646362723e-17
amp 0.5 RMS [2.75217877e-05 2.57835202e-02] error [2.75217877e-05 8.02321422e-04] ledger 5.3170925553906705e-11 3.281529379607983e-17
amp 1.0 RMS [0.00011019 0.02516568] error [0.00011019 0.00311152] ledger 1.931197863324764e-11 2.2855630043583475e-17
amp 2.0 RMS [0.00045267 0.02291292] error [0.00045267 0.01091296] ledger 7.821661661863401e-12 1.7807936390878523e-17
Richardson error [1.12113173e-08 2.59720327e-07]
leakage normalized ratios 3.9996931682839483 3.9992407905347114
independent RK45 max 1.1231458818539153e-10 ledger 1.315340623307862e-09 2.1412434833745825e-18
setting 0.0 quadrupole frequency 1.4142135623730951 analytic RMS [0.0130133 0.024852 ]
amp 0.125 RMS [0.01301631 0.02483743] error [2.27635171e-05 4.80783225e-05] ledger 1.8035739408847585e-10 3.3409821087410657e-17
amp 0.25 RMS [0.01302536 0.02479385] error [9.10037233e-05 1.91911970e-04] ledger 1.687835113336074e-10 2.3873131242817283e-17
amp 0.5 RMS [0.01306167 0.02462136] error [0.00036321 0.00076127] ledger 3.365002665600895e-11 1.7889462395444302e-17
amp 1.0 RMS [0.01320786 0.02395748] error [0.00143971 0.00294516] ledger 1.6414731483757464e-11 2.1622312225771378e-17
amp 2.0 RMS [0.01380811 0.0215928 ] error [0.00554413 0.01029664] ledger 9.36817881852438e-12 4.386537292083203e-17
Richardson error [8.66330994e-08 2.48897790e-07]
independent RK45 max 9.208393075832433e-11 ledger 1.1551050844582898e-09 1.741044264734885e-18
all assertions passed
```
