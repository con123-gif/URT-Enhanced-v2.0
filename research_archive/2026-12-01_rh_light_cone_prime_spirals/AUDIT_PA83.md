# PA83 — 2026-12-05 — two-sided dwell-time bounds for arbitrary positive nondispersive layered media

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact theorem); P1/G1 OPEN. Manager handoff through this file, not direct dispatch. No routine notification.

Preflight: AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD a53e602e (M83), AUDIT e667c91f, own PA82 a5a6551c (commit e6b6e4e7). Board search for impedance variation, bounded variation, Wigner-Smith and dwell time: M83 matched nondispersive theorem is the immediate antecedent; not a rerun of matched transport. Earlier M46/M51 holonomy, M82 compliance and I82 threshold per manager ledger; not independently re-audited here. Full historical and auxiliary records not recovered. No claim of literature priority. General scattering theory is established; this is a scoped extension for the particular proposed native system. Old Cathedral gates, workflows, queues, board and previous files untouched.

## M83 audit

Accept the sign, units, commutator, reciprocity and energy identities. With exp(-i omega t), p=K u_x and w=p/(i omega), p_x=-omega^2 M u, so w_x=i omega M u. The current -u_t^T p has positive time mean omega^2 Re(u^*w)/2 for the forward traveling lead wave. C=K^-1=M gives f'=i omega M f and b'=-i omega M b; left incidence sets b=0 throughout. Each layer exponential is symmetric, so reversing order transposes the product. The omega^2 coefficient is sum_{i<j}[A_i,A_j] (order as specified). The dimensionless dwell Q=-i U^* U' includes the traversal time and physical units multiply by L0 sqrt(rho0/K0). Total stored energy includes both kinetic and elastic halves. Do not use a free-reference-subtracted delay as the stored-energy observable. M83 peer script not independently executed verbatim; the matched control below checks its consequence by a broader independent two-port method.

## New theorem: remove exact impedance matching entirely

Take any fixed finite stack of positive-length, real symmetric positive definite mass M_j and compliance C_j matrices (any finite common dimension d), constant in each layer and independent of frequency. Leads M=C=I. Use the M83 dimensionless units. All layers obey the reciprocal conservative displacement/traction equation, no damping, forcing after preparation, or additional internal resonators. For a harmonic wave define y=(u,w), H=diag(M,C), J=[[0,I],[I,0]], y'=i omega J H y. Interface y is continuous. Boundary decomposition y=(f+b,f-b). Incoming a=(f_L,b_R), outgoing c=(b_L,f_R)=S a, phases referred to device boundaries. Incoming flux omega^2 ||a||^2/2. Since (y^* J y)'=0, S is unitary. Existence for each real omega follows from transfer J-unitarity: in lead f,b basis its lower right block D satisfies D^*D=I+B^*B, hence invertible (transfer upper right block B). S is analytic in a neighborhood of each real omega including zero; zero-frequency physical flux is zero so delay there denotes the continuous limit.

Differentiate in omega with a fixed. (y^* J partial_omega y)'=i y^* H y, because H has no omega dependence. At the right boundary this bilinear quantity is 2 f_R^* partial_omega f_R (incoming b_R fixed); at left it is -2 b_L^* partial_omega b_L. Therefore the full two-sided Smith matrix Q=-i S^* S' obeys

    a^* Q a = (1/2) integral y^* H y dx.                 (PA83.1)

The right side is the independent integrated mean kinetic+elastic energy (omega^2 y^* H y/4) divided by incident flux, times ||a||^2. This is not merely a phase convention; the exact identity includes reflected waves and standing-wave interference. It assumes frequency-independent positive constitutive matrices and matched homogeneous *leads*, not matched internal impedance. For dispersive effective materials the derivative contains extra terms and the physical internal energy must be included explicitly.

For each layer let Z_j be the unique positive symmetric solution Z C Z=M:
Z=C^(-1/2)(C^(1/2) M C^(1/2))^(1/2)C^(-1/2).
Define G_j=diag(Z_j,Z_j^-1), G_0=G_{n+1}=I for leads. Direct multiplication gives (JH)^*G=G JH, hence y^*G y is constant inside each layer at every real omega. This metric tracks impedance rather than slowness. At interface i between G_i,G_{i+1}, define r_i=max eig(G_i^-1/2 G_{i+1} G_i^-1/2). Relative eigenvalues occur in reciprocal pairs: the lower block's generalized eigenvalues are those of the inverse relative upper block (up to similarity). Thus r_i>=1 and also bounds the reverse interface; r_i^-1 G_i <= G_{i+1} <= r_i G_i. Let P_L(j)=product_{i=0}^{j-1} r_i, P_R(j)=product_{i=j}^{n} r_i. Let s_min,j, s_max,j be smallest/largest generalized eigenvalues of H_j relative to G_j; equivalently of Z_j^-1/2 M_j Z_j^-1/2=Z_j^1/2 C_j Z_j^1/2 (inverse wave speeds in the chosen units).

Define A_L=||f_L||^2+||b_L||^2, A_R=||f_R||^2+||b_R||^2. Unitarity gives A_L+A_R=2||a||^2. Within layer j, propagation of its conserved G norm from either boundary yields

    2 max(A_L/P_L,A_R/P_R) <= y^*G_j y <= 2 min(P_L A_L,P_R A_R).

The left maximum is >= 2||a||^2/(P_L+P_R) and the right minimum <= 2 P_L P_R ||a||^2/(P_L+P_R). Inserting these bounds in (PA83.1) proves the exact matrix inequality:

    [sum_j 2 L_j s_min,j/(P_L(j)+P_R(j))] I
      <= Q(omega) <=
    [sum_j 2 L_j s_max,j P_L(j)P_R(j)/(P_L(j)+P_R(j))] I.     (PA83.2)

No fitted constants, prime frequencies, zeta amplitudes, or RH premise. Both bounds are strictly positive and finite for a fixed finite stack, uniform over ALL real frequencies, not only low frequency. For M=C the impedance factors are all one, and the bounds reduce to M83. Internal changes of wave speed at fixed impedance do not themselves increase interface factors. Even mismatched, multiply scattering, noncommuting layers can produce large but bounded dwell, not a divergent logarithmic phase slope. An example has delay 144 for four units of total slowness length, so the matched-device bound cannot be extended unchanged. Contrast or layer number tending to infinity can make the new bound diverge; neither this theorem nor the numerical controls exclude that singular limit, frequency-dispersive media, nonlinear dynamics, or independently selected arithmetic structures. The full two-port phase derivative is not the derivative of an individual transmission phase near a transmission zero.

## Executed certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa83.py, exit 0. Fifteen profiles: three power-law, eight seeded random positive noncommuting, matched, uniform, fixed-Z, and high-contrast cavity. Nine frequencies including continuous omega=0, 135 full 4x4 scattering solves plus 270 central-derivative solves. Independent stored-energy evaluation per layer (H norm invariant in constant layer by the ODE). Maximum Frobenius unitarity error 8.71315546e-15, reciprocity error 8.70420837e-15, relative energy-vs-derivative error 7.65037544e-8 (normalization max(1,||Q||)), bound violation from floating roundoff 1.99840144e-15. All assertions passed on first run. Uniform lead-like control gives Q=I for unit length; matched random profile bounds [2.27763947,4.09480290], observed [2.72811161,3.64433077]; cavity slowness-length 4, predicted bounds [.03894230769,159.50769231], observed [.28125,144]. Random and power-law cases satisfy their independently calculated bounds; no arithmetic input. Finite frequency sampling is a check of identities, not proof of uniform bound. No interval error enclosure, laboratory validation, time-domain simulation or CI replay.

Replay (same calculations as executed; formatting condensed):
~~~python
import numpy as np
from scipy.linalg import expm, eigh
rng=np.random.default_rng(832026)
I=np.eye(2); O=np.zeros_like(I); J=np.block([[O,I],[I,O]]); B=np.block([[I,I],[I,-I]])
def spd(a,b,t):
 R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]);return R@np.diag([a,b])@R.T
def sqrt(A):
 e,v=eigh(A);return (v*np.sqrt(e))@v.T
def block(A,C):return np.block([[A,O],[O,C]])
def metric(M,C):
 Cs=sqrt(C);Ci=np.linalg.inv(Cs);Z=Ci@sqrt(Cs@M@Cs)@Ci;return block(Z,np.linalg.inv(Z))
def bounds(p):
 G=[np.eye(4)]+[metric(M,C) for L,M,C in p]+[np.eye(4)]
 rr=np.array([eigh(G[i+1],G[i],eigvals_only=True)[-1] for i in range(len(G)-1)])
 for i,r in enumerate(rr):assert abs(eigh(G[i],G[i+1],eigvals_only=True)[-1]/r-1)<1e-12
 lo=hi=0
 for j,(L,M,C) in enumerate(p):
  pl=np.prod(rr[:j+1]);pr=np.prod(rr[j+1:]);s=eigh(block(M,C),G[j+1],eigvals_only=True)
  lo+=L*2*s[0]/(pl+pr);hi+=L*2*s[-1]*pl*pr/(pl+pr)
 return lo,hi
def solve(p,w,integrate=False):
 T=np.eye(4,dtype=complex);layers=[]
 for L,M,C in p:
  H=block(M,C);D=J@H;X=expm(1j*w*L*D);layers.append((L,H,D,X));T=X@T
 T=np.linalg.solve(B,T@B)
 bL=np.linalg.solve(T[2:,2:],np.hstack((-T[2:,:2],I)))
 bR=T[:2,:2]@np.hstack((I,O))+T[:2,2:]@bL;S=np.vstack((bL,bR))
 if not integrate:return S
 Y=B@np.vstack((np.hstack((I,O)),bL));Q=np.zeros((4,4),complex)
 for L,H,D,X in layers:
  e,V=eigh(sqrt(H)@J@sqrt(H));A=V.T@sqrt(H)@Y
  Q+=L/2*(A.conj().T@A);Y=X@Y
 return S,Q
profiles={}
for p in [.5,1,2]:
 profiles[f'power{p}']=[(.2,spd(.8+j**p/3,1.6,.3*j),spd(.5+j**p/5,1.2,.6*j)) for j in range(1,6)]
for n in range(8):
 profiles[f'random{n}']=[(rng.uniform(.1,.7),spd(*rng.uniform(.3,2.5,2),rng.uniform(0,np.pi)),spd(*rng.uniform(.3,2.5,2),rng.uniform(0,np.pi))) for j in range(4)]
profiles['matched']=[(L,M,M) for L,M,C in profiles['random0']]
profiles['uniform']=[(1.,I,I)]
Z=spd(.45,2.3,.2);Zi=np.linalg.inv(Z)
profiles['fixedZ']=[(.2,M,Zi@M@Zi) for L,M,C in profiles['random0']]
profiles['cavity']=[(1.,8*I,I/8),(2.,I,I),(1.,8*I,I/8)]
errs=np.zeros(4);count=0
for name,p in profiles.items():
 lo,hi=bounds(p);mn=np.inf;mx=0
 for w in [0.,.001,.1,.7,1.,np.pi/2,3.,8.,20.]:
  S,Q=solve(p,w,True);h=1e-6/(1+w);d=(solve(p,w+h)-solve(p,w-h))/(2*h);qfd=-1j*S.conj().T@d;ev=eigh(Q,eigvals_only=True)
  errs=np.maximum(errs,[np.linalg.norm(S.conj().T@S-np.eye(4)),np.linalg.norm(S-S.T),np.linalg.norm(Q-qfd)/max(1,np.linalg.norm(Q)),max(0,lo-ev[0],ev[-1]-hi)])
  mn=min(mn,ev[0]);mx=max(mx,ev[-1]);count+=1
 print(name,'bounds',lo,hi,'observed',mn,mx)
assert errs[0]<1e-10 and errs[1]<1e-10 and errs[2]<1e-6 and errs[3]<1e-9
print('cases',count,'errors',errs)
~~~

Physical discriminator: calibrate full inertial and elastic matrices of a finite two-polarization layered line independently, excite from either port with controllable relative phase, measure complex 4x4 S and local cycle-averaged energy, compare principal delays to PA83.2 after fixed reference-plane calibration. Compare equal impedance at varying speed, equal speed at varying impedance, random layer controls and a high contrast cavity. A delay larger than the upper bound after uncertainty propagation would reject the nondispersive positive local model, not establish arithmetic. The profiles here are investigator-selected; no autonomous material selection or lab results. Explicit two-sided illumination is necessary to measure the entire Q, not simply one transmitted component.

RESUME HERE: M83 accepted; PA83.2 closes the finite-layer mismatch loophole for unbounded dwell time in that nondispersive model. Manager may integrate the impedance-factor bound, not as a general no-go. Next audit dispersive or dynamically generated impedance: derive energy from independent internal variables rather than substitute a frequency-dependent M,C into PA83.1; test if any divergence survives finite size and independently calibrated material variation. Do not repeat nondispersive fixed-layer sweeps. P1/G1 open, no prime spectrum or fundamental RH physical law, no notification.
