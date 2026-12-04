# PSI57 — 2026-12-04 — mobile acoustic recoil changes the order of signed protection

Preflight: root AGENTS.md, openings of docs/RESEARCH_STATE.md (91e1c96f), Cathedral research log (4fccb595), protocol (ca67d897), continuity (61459cfd), BOARD.md M67 tail (f7429cea), SPIRAL_INTERACTIONS.md tail (63cdcb79), and full PSI56 source/commit a632888e2cbd6a9d8d767fad5dfa087336310896 (blob 1305f560). PSI56 static strain dressing established cancellation of the logarithmic infrared divergence by zero total weight; this run adds an actual mobile degree of freedom with reciprocal transfer. M67's many-channel escape instruction is addressed only partially by the many phonon channels below; not a spatial escape detector. Historical full transcripts and complete peer auxiliary notes not retrieved. Prior art on mobile acoustic polarons: https://doi.org/10.1103/PhysRevB.19.1225 and https://doi.org/10.1103/PhysRevB.14.3346 ; these establish this is an existing physical problem, not a novelty claim. No changes to old projects, gates, registry, workflows or schedules.

## Autonomous model and exact weak-coupling result

One mobile distinguishable particle on an N-site periodic lattice with nearest-neighbor hopping J, bare dispersion epsilon(P)=-2J cos(P). Acoustic phonons as in PSI56 with omega(q)=2|sin(q/2)|, q in (-pi,pi], q=0 omitted. Real local interaction D sum_x |x><x| sum_j w_j (u_(x+j+1)-u_(x+j))/a. Choose units a=m=K=hbar=1, so velocity of sound is 1, hopping and D in units hbar sqrt(K/m), momentum in units hbar/a. Total crystal momentum is conserved modulo 2pi by simultaneous translation; total Hamiltonian autonomous, bounded below by elastic square completion and bounded hopping. In fixed total momentum P sector the exact number-state diagonal (subtract bare epsilon(P)) is epsilon(P-sum_q q n_q)-epsilon(P)+sum_q omega(q)n_q. Off-diagonals add/remove a phonon with amplitude g_q sqrt(n_q+1), where up to phase |g_q|^2=D^2 omega(q)|F(q)|^2/(2N), F=sum_j w_j exp(iqj). The omitted phase can be removed independently by rephasing each phonon mode and has no effect on number/energy/vacuum observables. Thus no external moving force or independently propagated probe.

The bare one-phonon gap is d(q)=omega(q)[1-2J sign(q) sin(P-q/2)] for signed q. For 2J<1 it is strictly positive and the vacuum is a nondegenerate lowest free state (triangle inequality for the chord length gives sum omega >= omega(sum q); for nonempty configurations with total momentum zero phonon energy >0). At the special bare sonic point J=1/2,P=pi/2 the positive-q gap is omega(q)*2 sin²(q/4) ~ q³/8; negative-q gap is omega(q)*2 cos²(q/4) ~2|q|. The same argument gives strict finite-ring positivity there. For fixed N the coefficient of D² in 1-Z, where Z is squared overlap of the perturbed lowest state with bare vacuum, is Q_N=sum |g_q/D|²/d(q)². This follows from nondegenerate first-order eigenvector perturbation and normalization. No claim about fixed-D limit or exact dressed sonic velocity; the expansion is not uniform in N.

Let F(q)=(exp(iq)-1)^r G(exp(iq)), G(1)=S nonzero, integer r>=0. For real weights |F|²=S²|q|^(2r)(1+O(q²)). Thus r=1 corresponds to signed balance, r=2 cancels first moment also, r=3 cancels first two moments also. This is a directly calibrated spatial force pattern, not an emergent law. For subsonic 2J<1 with v=2J sin(P), summand near zero is S² |q|^(2r-1)/(2N(1∓v)²). Hence for r=0, Q_N/log N -> S²[(1-v)^(-2)+(1+v)^(-2)]/(4pi); r>=1 converges to a finite integral. For the bare sonic forward branch the summand instead is 32 S² q^(2r-5)/N times (1+O(q²)). Riemann sums and harmonic sums give:
- r=0: Q_N/N^4 -> 32 S² zeta(5)/(2pi)^5.
- r=1: Q_N/N² -> 4 S² zeta(3)/pi³.
- r=2: Q_N/log N -> 16 S²/pi.
- r>=3: Q_N converges to a finite integral.
For power divergences the coefficient follows by dominated convergence on the positive integer mode index, bounded by a constant times l^(-5) or l^(-3) on a fixed small-q interval; the complement is O(1). For r=2 subtract leading 1/q, leaving an integrable remainder. Negative branch is bounded for r>=1 and at most logarithmic otherwise. Thus ordinary dipole cancellation cannot protect the *weak-coupling susceptibility* at bare sonic recoil, even though it protects static dressing. The appearance of ordinary real zeta values 3 and 5 is due to harmonic lattice sums, not zeta zeros, prime modes or a generated logarithmic spectrum. No arithmetic amplitudes were put into the Hamiltonian.

An independent physical prediction in the same weak-coupling limit: the positive-q one-phonon transition spectral weight density in energy detuning d is proportional to d^((2r-1)/3) at the bare sonic point, from g²~q^(2r+1)/N and dd/dq~3q²/8. Subsonic it scales as d^(2r+1). Measure resolved phonon energy, momentum and transition detuning separately; in a finite ring extract the vacuum fidelity curvature by taking D->0 first. The predicted sonic sequence distinguishes r=1,2,3 by size scaling and detuning density. This is not the interacting quasiparticle residue at fixed D; velocity renormalization, multi-phonon continuum, finite-temperature damping and tuning to a dressed sonic point are open.

## Executed numerical certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 96 finite-size sums (8 form factors, 3 kinematics, 4 sizes N=1024 to 65536) and 48 independent projected autonomous unitary trajectories (N=16,32, J=.3,.5, six form factors, cutoffs 1 and 2 phonons; 17 time samples each from 0 to 16). Seeded random controls are material weights, not native Cathedral matrices. All assertions passed. Max absolute energy drift 1.1515788322924436e-13; probability norm drift 7.116529587847253e-13. Each basis state has the correct total momentum modulo 2pi by construction; not an independent numerical momentum measurement. The cutoff projection preserves hermiticity and momentum but does not reproduce the full infinite bath; no claim of cutoff convergence.

At N=65536, stationary r=0 subsonic P=0 slope .1591450373; moving J=.3,P=pi/2 slope .5284441456. Dipole Q=.994718394 at moving subsonic and 666032253.97 at bare sonic, size-four ratio 16.000000038. Quadrupole sonic log slope 5.0929581754 versus 16/pi; octupole sonic Q=13.58122181, size-four ratio 1.0000000043. Golden, generic power and random dipoles also have sonic size-four ratios near 16; their coefficients vary with S. Single sonic ratio 255.9999966. At N=32, J=.5, D=.15, t=16, dipole one/two-phonon emitted bath energy .18680527/.20593091, vacuum probability .82756104/.81235807. Quadrupole energy .24026498/.29097995. Octupole energy .40926115/.61680226 despite finite susceptibility (unmatched UV weights). Golden and generic power two-phonon bath energies .22355075/.22323260, vacuum .83581087/.83594481. Thus actual transfer occurs in projected Hamiltonian; high-order infrared cancellation does not imply low total energy emission. Form factor amplitudes are deliberately not norm-matched; no claim of better total performance. Numerical time results not a verification of asymptotic density law or full interacting residue. Perturbative coefficient D=1 in code is just normalization, not assertion of validity at that coupling.

Reproduction (executed):
~~~python
import numpy as np
from scipy.special import zeta
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from itertools import combinations_with_replacement
rng=np.random.default_rng(571204);phi=(1+np.sqrt(5))/2
cases=[('single',[1],0),('dipole',[1],1),('quadrupole',[1],2),('octupole',[1],3),('golden',[1,-1/phi],1),('power',[1,-2**(-.7)],1),('random',rng.uniform(-1,1,4),1),('random unbalanced',rng.uniform(-1,1,4),0)]
def modes(N,P,J,w,r,D=1.):
 q=2*np.pi*np.arange(1,N)/N;q=np.where(q>np.pi,q-2*np.pi,q);om=2*abs(np.sin(q/2))
 F=np.polynomial.polynomial.polyval(np.exp(1j*q),w)*np.expm1(1j*q)**r
 d=om*(1-2*J*np.sign(q)*np.sin(P-q/2))
 if J==.5 and P==np.pi/2:d=np.where(q>0,om*2*np.sin(q/4)**2,om*2*np.cos(q/4)**2)
 g=D*np.sqrt(om/(2*N))*F
 return q,om,d,g
for name,w,r in cases:
 S=sum(w);assert abs(S)>1e-3
 for J,P in [(.3,0),(.3,np.pi/2),(.5,np.pi/2)]:
  vals=[]
  for N in [1024,4096,16384,65536]:
   q,om,d,g=modes(N,P,J,w,r);assert min(d)>0;vals.append(np.sum(abs(g/d)**2))
  v=2*J*np.sin(P);slope=(vals[-1]-vals[-2])/np.log(4);ratio=vals[-1]/vals[-2]
  if J<.5:
   target=S*S/(4*np.pi)*((1-v)**-2+(1+v)**-2) if r==0 else 0
   assert abs(slope-target)<.001
  elif r==1:
   target=4*S*S*zeta(3)/np.pi**3;assert abs(vals[-1]/65536**2/target-1)<.001
  elif r==2:
   target=16*S*S/np.pi;assert abs(slope-target)<.001
  elif r==3:assert abs(slope)<.001
  else:
   target=16*S*S*zeta(5)/(2*np.pi)**5*2
   assert abs(vals[-1]/65536**4/target-1)<.001
  print(name,J,P,'Q',vals[-1],'slope',slope,'ratio',ratio)
maxE=maxN=0;count=0
for N in [16,32]:
 for J,P in [(.3,np.pi/2),(.5,np.pi/2)]:
  for name,w,r in cases[:6]:
   q,om,d,g=modes(N,P,J,w,r,D=.15)
   for L in [1,2]:
    basis=[()]+[(i,) for i in range(N-1)]
    if L==2:basis+=list(combinations_with_replacement(range(N-1),2))
    ix={b:i for i,b in enumerate(basis)};diag=np.array([2*J*(np.cos(P)-np.cos(P-sum(q[list(b)])))+sum(om[list(b)]) for b in basis]);phon=np.array([sum(om[list(b)]) for b in basis]);rows=list(range(len(basis)));cols=rows.copy();data=list(diag.astype(complex))
    for i,b in enumerate(basis):
     if len(b)==L:continue
     for j in range(N-1):
      k=ix[tuple(sorted(b+(j,)))];z=g[j]*np.sqrt(1+b.count(j));rows.extend([k,i]);cols.extend([i,k]);data.extend([z,z.conjugate()])
    H=coo_matrix((data,(rows,cols)),shape=(len(basis),len(basis))).tocsr();x=np.zeros(len(basis),complex);x[0]=1
    states=expm_multiply(-1j*H,x,start=0,stop=16,num=17,traceA=-1j*sum(diag))
    norm=np.sum(abs(states)**2,axis=1);energy=np.array([np.vdot(y,H@y).real for y in states]);maxE=max(maxE,max(abs(energy)));maxN=max(maxN,max(abs(norm-1)));count+=1
    assert max(abs(energy))<1e-10 and max(abs(norm-1))<1e-10
    print('dynamic',N,J,name,L,'phonon energy',np.dot(abs(states[-1])**2,phon),'vacuum',abs(states[-1,0])**2)
print('count',count,'maxE',maxE,'maxN',maxN)
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-ring perturbative coefficient and its size asymptotic, and projected numerical transfer only. No CI, independent audit or laboratory validation. P1/G1 open. No independently generated prime spectrum or fundamental RH law. Scoped falsification of naive extension of static dipole protection to bare sonic recoil, not a substantial new fundamental discovery. No notification. Manager handoff: signed cancellation order must be compared against the dynamical recoil denominator, not merely the bath density. Next: derive kinematic on-shell emission and energy partition with two independently calibrated acoustic branches, compare common versus distinct channels and weak-coupling detuning; do not extrapolate the bare sonic perturbation to dressed finite coupling. No need to repeat this size sweep.