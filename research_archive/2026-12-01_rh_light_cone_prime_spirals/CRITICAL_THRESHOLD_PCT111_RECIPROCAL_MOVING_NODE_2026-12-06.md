# PCT111 — reciprocal moving contact on a standing-wave ring
2026-12-06 | Critical Threshold lane | manager handoff | scoped analytic identities and local numerical evidence; physical identification pending; P1/G1 OPEN.

Preflight: AGENTS, docs/RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), RESEARCH_PROTOCOL (ca67d897), docs/CONTINUITY_PROTOCOL (61459cfd), BOARD M111, CRITICAL_THRESHOLD main file, PCT110 commit 0f206fd747d6fd6f9ade65d29960352a67c22666 inspected. M102 internal stiffness coordinate recoil is distinct: here actual angular location samples a traveling/standing field with translation invariance. M111 assigns reciprocal moving-contact node tracking to this lane, manager moving detuning is distinct. Full auxiliary archive and CI not inspected. No native Cathedral claim, no protected files or schedules changed.

Hypothesis: a positive contact energy could spontaneously attract a freely moving probe toward wave nodes; test whether reciprocal wave motion changes node stability compared with a frozen prescribed field. Ring angle q, canonical momentum P, mass/inertia M; real mode pairs a_j,b_j with momenta pa_j,pb_j, integer wavenumbers k_j and wave frequencies k_j in calibrated units. Truncated scalar field u(q)=sum(a cos kq+b sin kq). H=P²/(2M)+sum(pa²+pb²+k²(a²+b²))/2+K u(q)²/2. Positive K. Nondimensional time in fundamental inverse angular frequency, angular length in ring radius, modal amplitude in fixed reference displacement, energy in reference modal oscillator energy; M and K dimensionless ratios. Point contact is a conservative local spring, no prescribed motion, forcing, bath or arithmetic inputs. Hamilton equations Pdot=-K u u_q, p_a dot=-k²a-Ku cos(kq), p_b dot=-k²b-Ku sin(kq), qdot=P/M. Rotation symmetry q->q+d, a->a cos(kd)-b sin(kd), b->b cos(kd)+a sin(kd) gives J=P+sum k(a pb-b pa) conserved. Exact probe kinetic work identity d(P²/(2M))/dt=-K u u_q P/M. The positive contact energy does not imply monotonic decrease of either contact or kinetic energy.

Single mode k=1, q=P=a=pa=0, b=B cos t, pb=-B sin t is exact invariant standing-node solution. Transverse linearized Hamiltonian H2=P²/(2M)+(pa²+a²)/2+K(a+B cos(t) q)²/2. q,a obey the 4x4 periodic system in replay. The b perturbation decouples. Freezing a=0 gives a prescribed Mathieu oscillator, not a conservative closed full system; in replay back=False is block diagonal q sector plus unused harmonic oscillator, whose unit-modulus eigenvalues floor reported exponent at zero. Floquet spectral radius >1 establishes linear exponential instability; radius near one does not guarantee boundedness (neutral/Jordan modes possible). Positive instantaneous H2 is not a stability theorem because b(t) exchanges energy. Measurable discriminator: calibrate M,K and standing amplitude, compare growth of a small displacement with mobile field versus actively held standing wave. No RH or 1/2 threshold assumed.

Executed Python NumPy/SciPy local: 30 monodromy integrations (15 reciprocal plus 15 frozen); 8 nonlinear single-mode trajectories (4 configurations x 2 maximum integration steps/output samplings), 12 broadband trajectories including two pairs of identical aligned controls (10 unique). Monodromy spectral growth per time, columns M,K,reciprocal,frozen, rounded; numerical negative ~1e-12 treated as zero:
0.15 .3 .182848538 .243145757
0.15 1 0 0
0.15 3 .089967911 .225508676
0.4 .3 0 0
0.4 1 0 .250090544
0.4 3 .045059808 .067408425
1 .3 0 0
1 1 0 0
1 3 0 .207324292
3 .3 0 0
3 1 0 0
3 3 0 0
10 .3 0 0
10 1 0 0
10 3 0 0
Max reciprocal determinant discrepancy 9.52e-11. Determinant is necessary not sufficient symplectic diagnostic; no independent monodromy refinement. Reciprocal field response suppresses the frozen instability at two chosen points, but retains instability at three others. Not an attracting equilibrium.

Nonlinear diagnostic R=sum late u²/sum late modal amplitude², not probability or energy fraction, can exceed one for multiple modes. Also delta probe kinetic energy and maximum unwrapped angular displacement from start. For node launches q=1e-4,P=0,B=1, T=80, output sampling .05 (max solver step .2), rows M,K,R,deltaKinetic,max displacement:
.15 .3 .141428943 .00549913092 .931286446
.4 1 4.70938746e-8 1.16854360e-9 .000415328843
1 3 8.38695291e-9 1.55783743e-9 .000187299932
3 1 7.51388673e-9 8.38629418e-10 .000109041327
Coarse sampling .1 (max step .4) gives R .141256616,4.70784013e-8,8.39298138e-9,7.52389625e-9 respectively. Distinguish output quadrature from integrator convergence; biggest R difference .000172327. Initial perturbation not exact equal energies across K; not a matched nonlinear frozen trajectory test.

Broadband control k=1..4, initial uncoupled field energy .5, total H=1.5 by setting positive P; random phases, weights either normalized k^-2 or seeded uniform, aligned reference uses k^-2 and zero phases. J and component energies not matched. T=60, .1 sampling. Rows M,kind,seed,R,deltaKinetic,max unwrapped displacement:
.4 power 111 .221647225 -.653853921 13.6960982
.4 power 112 .107102016 -.841694749 29.8184707
.4 random 111 .329141419 -.875081047 67.8894108
.4 random 112 .253516497 -.724564833 47.5947033
.4 aligned 111/112 .271521493 -.587890859 37.7884069
3 power 111 .259030272 -.0215616007 27.1209721
3 power 112 .234376011 -.613375210 35.8254490
3 random 111 .340660218 -.0709818001 46.0902225
3 random 112 .267025218 -.00209524852 49.2336768
3 aligned 111/112 .289897155 -.0755391185 46.1557811
Across all trajectories max sampled relative H error 8.79e-10, abs J error 8.01e-10, abs integrated work vs kinetic difference error 1.09e-10. All solve success assertions passed; conservation magnitudes measured, not preset pass tolerances. Work coordinate integrated alongside equations, not independent experimental sensor. No universal node-selection threshold; broadband lower probe kinetic energy at endpoint is reversible transfer, not irreversible dissipation. No independently selected temporal logarithmic spectrum measured. Ordinary conservative parametric instability/feedback, no novelty or substantial fundamental discovery claim.

Replay (compact equivalent Python; removes unused local variables, retains same solver, output and seed):
```python
import numpy as np
from scipy.integrate import solve_ivp
from itertools import product

def floquet(M,K,B,back=True):
 T=2*np.pi
 def rhs(t,z):
  b=B*np.cos(t); A=np.array([[0,1/M,0,0],[-K*b*b,0,-K*b if back else 0,0],[0,0,0,1],[-K*b if back else 0,0,-(1+K),0]])
  return (A@z.reshape(4,4)).ravel()
 z=solve_ivp(rhs,(0,T),np.eye(4).ravel(),rtol=2e-11,atol=2e-13).y[:,-1].reshape(4,4)
 return np.log(np.max(np.abs(np.linalg.eigvals(z))))/T, abs(np.linalg.det(z)-1)
for M,K in product([.15,.4,1,3,10],[.3,1,3]):
 r,d=floquet(M,K,1); f,_=floquet(M,K,1,False); print(M,K,r,f,d)

def traj(M,K,k,w,phase,q,P,T,step,match=None):
 k=np.array(k);w=np.array(w);phase=np.array(phase); n=len(k); A=np.sqrt(w)/k; a=A*np.sin(phase);b=A*np.cos(phase);v=np.zeros(n)
 if match is not None:
  U=a@np.cos(k*q)+b@np.sin(k*q);P=np.sqrt(2*M*(match-(w.sum()+K*U**2)/2))
 z=np.r_[q,P,a,b,v,v]
 def obs(z):
  q,P=z[:2];a,b,pa,pb=np.split(z[2:],4);c=np.cos(k*q);s=np.sin(k*q);u=a@c+b@s;ux=(k*(-a*s+b*c)).sum(); H=P*P/(2*M)+.5*np.sum(pa*pa+pb*pb+k*k*(a*a+b*b))+.5*K*u*u;J=P+np.sum(k*(a*pb-b*pa));return H,J,u*u,np.sum(a*a+b*b),P*P/(2*M),-K*u*ux*P/M
 H0,J0,*_=obs(z);last=obs(z);maxH=maxJ=maxW=0;uu=aa=0;end=round(T/step); sample=[]
 def force(z):
  q,P=z[:2];a,b,pa,pb=np.split(z[2:],4);c=np.cos(k*q);s=np.sin(k*q);u=a@c+b@s;ux=(k*(-a*s+b*c)).sum();return np.r_[-K*u*ux,-k*k*a-K*u*c,-k*k*b-K*u*s]
 def rhs(t,z):
  q,P=z[:2];a,b,pa,pb=np.split(z[2:-1],4); f=force(z[:-1]);return np.r_[P/M,f[0],pa,pb,f[1:n+1],f[n+1:],f[0]*P/M]
 ts=np.linspace(0,T,end+1);sol=solve_ivp(rhs,(0,T),np.r_[z,0],method='DOP853',rtol=1e-10,atol=1e-12,t_eval=ts,max_step=step*4);assert sol.success
 for i,y in enumerate(sol.y.T):
  H,J,u,a,E,F=obs(y[:-1]);maxH=max(maxH,abs(H/H0-1));maxJ=max(maxJ,abs(J-J0));maxW=max(maxW,abs(y[-1]-(E-last[4])))
  if i>=end//2:uu+=u;aa+=a
  if i%max(1,end//4)==0:sample.append([round(ts[i],4),round(u,10),round(E,10)])
 return np.array([maxH,maxJ,maxW,uu/aa,obs(sol.y[:-1,-1])[4]-last[4],max(abs(sol.y[0]-q))]),sample
for M,K in [(0.15,.3),(.4,1),(1,3),(3,1)]:
 for h in [.1,.05]:
  r,s=traj(M,K,[1],[1],[0],1e-4,0,80,h);print('node',M,K,h,r,s)
for M in [.4,3]:
 for kind in ['power','random','aligned']:
  for seed in [111,112]:
   rng=np.random.default_rng(seed);k=np.arange(1,5);w=1/k**2 if kind!='random' else rng.uniform(.1,1,4);w=w/w.sum();phase=np.zeros(4) if kind=='aligned' else rng.uniform(-np.pi,np.pi,4)
   r,s=traj(M,1,k,w,phase,0,0,60,.1,match=1.5);print('multi',M,kind,seed,r,s)
```

Limitations: chosen finite-mode truncation, masses, spring constants, wavenumbers (integer by ring boundary condition), phases, times and seeds; no cutoff convergence or continuum point-interaction regularization, no independent solver/CI/lab replay, limited controls, no matched J across broadband launches, no proof of stable bounded neutral Floquet modes, no universal statistical equilibrium. Frozen control nonreciprocal and not energy-matched closed dynamics. No spectral test or novelty claim. Shared board handoff via this new note only. No user notification.

RESUME HERE: test exact J-constrained reduced dynamics with finite contact size and independently calibrated mode-cutoff convergence, measuring signed work versus frozen control; distinguish a moving node from prepared standing nodes and reversible energy transfer from true dissipation. Avoid manager moving-detuning lane and M102 stiffness-junction recoil. P1/G1 OPEN.
