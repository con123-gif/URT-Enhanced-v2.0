# C150 — independent radial flux and virial audit of PCE140 (2026-12-07)

REVIEW: AGREE on the scoped equal-energy/opposite-current prediction; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-grid evidence. P1/G1 OPEN. Manager handoff, not a fundamental discovery. Preflight AGENTS a45bff80, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated native CI 2026-12-07 21:04:37Z PASS at 6e9fe1d, BOARD eccfdf13 opening and M147 tail, PCE140 and C149. Prior PCE140 used periodic 2D Fourier split steps and co-varied grid and time; independent radial finite volume tests spatial, temporal and boundary effects separately. Manager M147 concerns a different breathing oscillator; no duplicate of that solver. Not all historical auxiliary files/conversations checked. No protected or existing files, schedules, gates or CI registration changed. This dedicated physics lane is distinct from native Cathedral work.

Physical hypothesis: opposite quadratic chirps on the same focusing wave produce distinct radial evolution at identical energy and mass, so unsigned energy or scale invariance does not select the future focusing direction. No arithmetic or zeta frequencies used. PCE140 independently specified dimensionless equation i u_t=-Delta u-g|u|²u on R²; physical units obtained using time R0²/D and intensity D/(g_phys R0²) when g_phys>0. Continuum I=integral r²|u|², E=1/2 integral |grad u|²-g/4 integral |u|⁴, J=Im integral x·conj(u) grad u; I'=4J, J'=4E. Thus I(t)=I0+4J0 t+8Et². For u=f exp(±ib r²) with real f, E=E0+2b²I0, J0=±2bI0. This independently follows from expansion of the squared gradient and integration of the continuity equation. The full virial identity is PCE140's derivation; no new continuum proof claimed. Negative E0 with sufficiently large b permits positive total E and an inward upper bound on smooth lifetime, not a measured singularity.

Independent conservative radial discretization: r_j=(j+1/2)h, w_j=2πr_j h, edge c_j=2π(j+1) (j=0..n-2); outer Dirichlet at R=n h via ghost value -u_last, coefficient c_B=4πR/h. Let F_j=c_j(u_{j+1}-u_j); L_h u=(F_j-F_{j-1})/w_j, zero inward flux and outer F=-c_B u_last. Weighted summation by parts gives <u,-L_h u>_w=Σ c_j|u_{j+1}-u_j|²+c_B|u_last|², so the exact semi-discrete ODE u'=i(L_h u+g|u|²u) conserves M=Σ w_j|u_j|² and E_h=half this quadratic form minus g/4 Σ w_j|u_j|⁴. Direct differentiation also yields EXACT discrete current identity I_h'=2Σ c_j(r_{j+1}²-r_j²)Im(conj(u_j)u_{j+1})=4J_h, where J_h is half the sum; boundary term real and cancels. This is independent of the continuum virial relation, which is only approximated by the grid. Opposite chirps are complex conjugate, so E_h matches exactly and J_h changes sign. Numerical comparison of I_h against I_h(0)+4J_h(0)t+8E_ht² isolates nonconservation of the second virial identity at finite resolution, not a physical violation.

Executed local container Python/SciPy DOP853 (not split-step), 32 trajectories: four profiles, two chirps, four configurations (R,h,rtol)=(12,.05,1e-9),(12,.025,1e-9),(18,.025,1e-9),(12,.025,1e-11). T=.08, 81 samples. Matched mass 5π; Gaussian, generic radial power law, one smooth seeded random radial profile, free Gaussian. Chirp b=1. Numerical receipts:
- Fine R=12 h=.025 normalized final I (in,out): Gaussian (.456418580,1.73515610), power (.453976326,1.73246571), random (.451898390,1.73076297), free (.488373356,1.76710729).
- Gaussian continuum target (.456,1.736); free (.488,1.768). Coarse Gaussian (.457674416,1.73263158), free (.489493694,1.76443658). Fine Gaussian E_h=29.4319848, E0=-1.96431355; opposite chirps matched within 1e-10 absolute across all cases.
- Maximum sampled normalized variance-vs-discrete-initial-virial error coarse 7.95184748e-4, fine 1.99698200e-4; reduction ratios across the 8 trajectories 3.8022–3.98194. Maximum sampled J_h error normalized by I0 fine 1.24811375e-3. Maximum energy drift relative 2.62107944e-11, mass drift 1.60582672e-14. Maximum final normalized variance difference coarse vs fine .00295551505, domain enlargement 8.47280410e-6, tolerance tightening 1.51856306e-12. All programmed assertions passed. The Gaussian and free continuum predictions agree in the refinement trend; no extrapolation of collapse time.
- Conservation alone is not a continuum-accuracy certificate: a highly conservative fine trajectory still exhibits ~1e-3 normalized current discrepancy. This numerical artifact is independently diagnosed by grid refinement with a fixed outer boundary and tolerance. Power profile differs slightly due to truncated normalization and its tails; random profile is deliberately radial and differs from PCE140's 2D random profile, so not a direct cross-solver value comparison.

Limitations: radial symmetry excludes nonradial instabilities, investigator-selected model/material coefficients and initial chirps, one random seed, only two grid spacings and two domain sizes, sampled not interval-certified numerical errors, finite window far from nominal inward bound .2, no laboratory or independent CI. No proof of outward global existence for b=1, no new universal energy threshold, no emergent logarithmic or prime spectrum. Manager should count PCE140 and C150 as a single scoped mechanism with independent numerical corroboration. No substantial fundamental discovery or decisive broad falsification.

## Executed replay (OPENBLAS_NUM_THREADS=1 python)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(150); phase=rng.uniform(0,2*np.pi,4)
labels=['gauss','power','random','free']
def run(R,h,tol):
 r=(np.arange(round(R/h))+.5)*h; n=len(r); w=2*np.pi*r*h; c=2*np.pi*np.arange(1,n)*h/h; cb=4*np.pi*R/h
 D=lambda u:w@u
 def lap(u):
  f=c*np.diff(u); z=np.r_[f,0]-np.r_[0,f]; z[-1]-=cb*u[-1];return z/w
 def en(u,g):return .5*(c@abs(np.diff(u))**2+cb*abs(u[-1])**2)-g/4*D(abs(u)**4)
 def current(u):return .5*np.dot(c*np.diff(r*r),np.imag(np.conj(u[:-1])*u[1:]))
 rows={}; times=np.linspace(0,.08,81)
 for name in labels:
  g=0 if name=='free' else 1
  f=np.exp(-r*r/2) if name!='power' else (1+r*r/4)**-3
  if name=='random':f*=1+.12*sum(np.cos(k*r+p)*np.exp(-r*r/16) for k,p in enumerate(phase,1)) # smooth radial at origin? cos phase gives nonzero derivative; use cos(k*r)*cos(p) instead below
  if name=='random':f=np.exp(-r*r/2)*(1+.12*sum(np.cos(k*r)*np.cos(p) for k,p in enumerate(phase,1)))
  f*=np.sqrt(5*np.pi/D(f*f)); I0=D(r*r*f*f); E0=en(f,g)
  for s in [-1,1]:
   u=f*np.exp(1j*s*r*r); E=en(u,g); J=current(u)
   sol=solve_ivp(lambda t,u:1j*(lap(u)+g*abs(u)**2*u),(0,.08),u,t_eval=times,method='DOP853',rtol=tol,atol=tol*.01,max_step=h*h/2)
   assert sol.success
   I=np.array([D(r*r*abs(v)**2) for v in sol.y.T]); H=np.array([en(v,g) for v in sol.y.T]); M=np.array([D(abs(v)**2) for v in sol.y.T]); C=np.array([current(v) for v in sol.y.T]); pred=I0+4*J*times+8*E*times**2
   err=max(abs(I-pred))/I0; eerr=max(abs(H-E))/abs(E); merr=max(abs(M-M[0]))/M[0]; jerr=max(abs(C-J-4*E*times))/I0
   rows[name,s]=np.array([I[-1]/I0,err,eerr,merr,jerr,E,E0,J/I0]);assert eerr<1e-7 and merr<1e-8 and err<.02
  assert abs(rows[name,-1][5]-rows[name,1][5])<1e-10
 print('R,h,tol',R,h,tol,flush=True)
 for name in labels:
  print(name,rows[name,-1],rows[name,1],flush=True)
 return rows
A=run(12,.05,1e-9);B=run(12,.025,1e-9);C=run(18,.025,1e-9);D=run(12,.025,1e-11)
for key in A:
 print(key,'space/domain/tol',*[abs(x[key][0]-B[key][0]) for x in [A,C,D]],'err ratio',A[key][1]/B[key][1])
assert max(abs(D[k][0]-B[k][0]) for k in A)<1e-7
assert max(abs(C[k][0]-B[k][0]) for k in A)<.001
assert max(B[k][1] for k in A)<max(A[k][1] for k in A)
print('PASS')
~~~

RESUME HERE: preserve C150 as an independent finite-grid audit; next check a different candidate with a scale-breaking term or autonomous emergent clock after checking peer assignments, not more chirp sweeps. No direct dispatch; manager handoff is this note. No routine notification.
