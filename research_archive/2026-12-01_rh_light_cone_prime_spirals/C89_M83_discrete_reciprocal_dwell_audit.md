# C89 — discrete reciprocal two-branch M83 continuum limit and unmatched resonant dwell (2026-12-05)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped analytic model and local numerical certificate. P1/G1 remain OPEN. Manager handoff via this note. Prior C88 blob f99a8c13c9a332adf2eee899db3529b351ec9800 and latest BOARD blob a53e602e789107792aab2aa4dd970a1765009083, M83: finite nondispersive impedance-matched continuum has unitary forward transport and frequency-independent dwell bounds. M83 explicitly requests discrete realization, convergence and unmatched control. Read AGENTS and openings of state/log/protocol/continuity; full auxiliary history and native Cathedral CI not checked. No edits to prior files, board, gates, schedules or workflows. No novelty priority claim.

## Physical hypothesis and exact prediction
Can reciprocal polarization rotation alone generate anomalous dwell? Build a genuinely positive two-component spring-mass ladder independently of arithmetic. A cell of dimensionless length h has an elastic bond stiffness C^-1/h and endpoint masses hM/2 each; adjacent endpoint halves add, including the lead interface. M,C real symmetric positive definite. Hamiltonian is the sum of kinetic energies of these masses and positive bond energies. Newton equations conserve energy and both total momenta for finite localized disturbances; flux through a bond is negative traction dotted with average endpoint velocity. Units: length L0, mass density rho0, stiffness K0, time L0 sqrt(rho0/K0). No primes, zeta or logarithmic forcing.

For exp(-i omega t), let w=p/(i omega) with p the bond traction, and sample the state (u,w) just outside the cell's half-mass kick. Exact half-kick A=[[I,0],[i omega h M/2,I]], drift B=[[I,i omega h C],[0,I]], cell S=ABA. Interface displacement continuous and traction changes only by explicitly included endpoint masses. S preserves the Hermitian flux form Re(u* w) since each increment is imaginary times a real symmetric matrix. In lead M=C=I, its eigenvalues exp(+-ik), cos k=1-(omega h)^2/2, and w=+-a u, a=sqrt(1-(omega h/2)^2), for 0<omega h<2. Incident flux for complex unit displacement is omega^2 a/2. Lead dispersion omega=2 sin(k/2)/h. For fixed omega and finitely many fixed layers, ABA is the second-order symmetric splitting of exp(i omega h [[0,C],[M,0]]), with local O(h^3), global O(h^2) at fixed physical length. For C=M the continuum becomes M83 exactly. At finite h, a layer eigenpolarization with M eigenvalue m has w/u=+-sqrt(1-(omega h m/2)^2), so C=M does not imply exact discrete matching; interfaces can reflect. The continuum reflection, transmission and stored energy limits have O(h^2) error for fixed omega and positive fixed profiles; no uniform estimate as omega grows with 1/h. Energy quadrature follows directly from the discrete Hamiltonian: each cell contributes h(u* M u+u_next* M u_next)/4 + h w_bond* C w_bond/2 after normalizing by omega^2/2. Divide by a for incident flux. The continuum trapezoid and midpoint values converge to M83 energy/flux integral. This is stationary scattering, not time-domain wave-packet propagation.

Exact unmatched control: constant scalar matrices M=mI,C=cI, one unit of length, n cells h=1/n. At omega_n=2n sin(pi/(2n))/sqrt(mc), each eigenphase is pi/n, hence S^n=-I exactly for propagating positive-frequency mode; r=0 and t=-I even if c differs from m. Continuum limit omega=pi/sqrt(mc), with u=cos(qx)+i sqrt(c/m) sin(qx), w=cos(qx)+i sqrt(m/c) sin(qx), q=pi. The energy density normalized by incident flux is (m|u|^2+c|w|^2)/2=(m+c)/2 everywhere. Dwell therefore equals (m+c)/2, whereas the matched M83 bound at m=1 equals 1. This does not contradict M83 (which requires C=M); it demonstrates that a perfectly transmitting device at a single frequency can hide large internal energy and cannot be diagnosed by a mass-only dwell bound or a reflection measurement alone. At fixed m=1 and growing c, the resonance moves toward zero as 1/sqrt(c) and the dwell grows ~c/2, but this changes the material, not a low-frequency divergence of one fixed device. No arithmetic scale selection. Distinguish resonant transparency from impedance matching.

## Executed local certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/c89.py, exit 0. 8 profiles: two noncommuting layers, same-spectrum commuting control, 3 power-law and 3 seeded random positive profiles; 3 frequencies and 4 refinements = 96 matched-profile cases plus reverse-order runs, 12 exact discrete unmatched resonances and 3 detuned cases. All assertions passed. Last refinement observed convergence order 1.9991690188 to 2.0005286818 across reflection, transmission, energy. Max flux matrix error 5.51792462e-14, independently propagated endpoint error 3.71097132e-14, reciprocity error 4.34443477e-16. At n=128 unmatched c=2,4,9 dwell 1.5001317841854, 2.5002729851596, 5.0006442896333 vs exact continuum 1.5,2.5,5.0. c=9 at frequencies .7,1,1.3: R=.5698441548,.0341668173,.4569388680 and dwell 2.1508790275,4.8297086816,2.7159095070 respectively. Fixed positive parameters, no autonomous evolution. No interval certification, direct time-domain simulation, CI replay or laboratory validation. Discrete energy sum is an independent observable, not derived from scattering derivative. Reverse-order transfer transpose checked numerically. Material choices, mesh sizes and frequencies investigator-selected.

## Exact executed replay
~~~python
import numpy as np
from scipy.linalg import expm
I=np.eye(2); Z=np.zeros((2,2)); rng=np.random.default_rng(891205)
def mat(a,b,t):
 R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]);return R@np.diag([a,b])@R.T
P={'two':[(1,mat(.6,1.7,.2)),(1,mat(.8,1.9,.9))], 'commuting':[(1,mat(.6,1.7,.2)),(1,mat(.8,1.9,.2))]}
for p in [.5,1,2]:P[f'power{p}']=[(1,mat(.5+.15*j**p,1.1+.1*j**p,.33*j)) for j in range(1,4)]
for n in range(3):P[f'random{n}']=[(1,mat(*rng.uniform(.4,2.4,2),rng.uniform(0,np.pi))) for j in range(3)]
def cell(M,C,w,h):
 A=np.block([[I,Z],[1j*w*h*M/2,I]]);B=np.block([[I,1j*w*h*C],[Z,I]]);return A@B@A
def bases(w,h):
 a=np.sqrt(1-(w*h/2)**2);return np.block([[I,I],[a*I,-a*I]]),a
def scatter(layers,w,n):
 h=1/n;V,a=bases(w,h);T=np.eye(4,dtype=complex)
 for M,C in layers:T=np.linalg.matrix_power(cell(M,C,w,h),n)@T
 D=np.linalg.solve(V,T@V);r=-np.linalg.solve(D[2:,2:],D[2:,:2]);t=D[:2,:2]+D[:2,2:]@r
 X=V@np.vstack([I,r]);E=np.zeros((2,2),complex)
 for M,C in layers:
  for _ in range(n):
   u,v=X[:2],X[2:];v=v+1j*w*h*M@u/2;un=u+1j*w*h*C@v
   E+=h*(u.conj().T@M@u+un.conj().T@M@un)/4+h*(v.conj().T@C@v)/2
   X=np.vstack([un,v+1j*w*h*M@un/2])
 return r,t,E/a,np.linalg.norm(X-V@np.vstack([t,Z]))
def continuum(p,w):
 U=I.astype(complex);Q=Z.astype(complex)
 for L,M in p:Q+=L*U.conj().T@M@U;U=expm(1j*w*L*M)@U
 return U,Q
mx=np.zeros(3); rates=[];count=0
for name,p in P.items():
 for w in [.15,.7,1.4]:
  U,Q=continuum(p,w);prev=None
  for n in [16,32,64,128]:
   r,t,E,e=scatter([(M,M) for L,M in p],w,n);count+=1
   err=np.array([np.linalg.norm(r),np.linalg.norm(t-U),np.linalg.norm(E-Q)])
   mx=np.maximum(mx,[np.linalg.norm(r.conj().T@r+t.conj().T@t-I),e,np.linalg.norm(t-scatter([(M,M) for L,M in p[::-1]],w,n)[1].T)])
   if prev is not None and n==128:rates.extend(np.log2(prev/err))
   prev=err
  print(name,w,'fine errors',err)
print('matched cases',count,'min/max order',min(rates),max(rates),'max flux,endpoint,reciprocity',mx)
assert min(rates)>1.85 and max(mx)<1e-10
for c in [2.,4.,9.]:
 m=1.;target=(m+c)/2
 for n in [16,32,64,128]:
  w=2*n*np.sin(np.pi/(2*n))/np.sqrt(m*c);r,t,E,e=scatter([(m*I,c*I)],w,n)
  assert np.linalg.norm(r)<1e-10 and np.linalg.norm(t+I)<1e-10 and E[0,0].real>m
  print('resonant mismatch',c,n,'w',w,'dwell',E[0,0].real,'target',target)
 assert abs(E[0,0].real-target)<.001
for w in [.7,1.,1.3]:
 r,t,E,e=scatter([(I,9*I)],w,128);assert np.linalg.norm(r.conj().T@r+t.conj().T@t-I)<1e-10
 print('detuned',w,'R',abs(r[0,0])**2,'dwell',E[0,0].real)
~~~

RESUME HERE: M83 continuum dwell result is supported by independently constructed conservative discrete lattice; isolated resonant transparency is not broadband matching. No substantial fundamental discovery or decisive broader falsification. Next check manager's genuinely dispersive reciprocal continuum with its independent energy accounting; avoid repeating matched fixed layers. No notification.