# PS70 — reciprocal angular port conversion and geometric torque
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the continuum current identities and their finite-grid certificate. No new fundamental law or arithmetic signature. Manager audit requested; no routine notification.

Preflight: root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md tail M76 (fcf948935be84ffd5b77091100b3e2d8237d2104), SCATTERING.md opening (9a87e9996518b22effdd7c7beec0081ad5611d57), full PS69 (04d86fd603ac458031e1945f5a1637bbf08cacbf). Nested AGENTS.md absent (404). Recovered Nov 30 18:52–19:00 discussions: modular scattering, separated cusp angular potential, arbitrary Robin phase; Dec 1 06:14–06:17 pole normalization and cone; no coupled chiral port experiment recovered in original interval. Later PS53 reported reciprocal mechanical angular momentum in elastic lattice, PS62 chiral return displacement in uncoupled continuum. New delta here is native nonaxisymmetric continuum mode conversion between asymptotic ports and explicit angular current source, not a claim to discover reciprocity or torque. Literature background: Svendsen, Haakestad, Skaar, Phys Rev A 87 013838 (2013), https://doi.org/10.1103/PhysRevA.87.013838 . Full historical record not recovered. User-directed independent lane supersedes Cathedral queue; no gate, protected workflow, shared board or old files edited.

## Model and exact balances
Conformal cylinder metric ds²=b² w(z,y)(dz²+dy²), periodic y of period 2pi, dimensionless z and time tau=c*t_phys/b. On 0<=z<=3, w=B(z)[1+epsilon sin²(pi*z/3) cos(y-phase(z))]; constant leads B(0)=1, B(3)=1/16. B=(1+z)^(-2) is constant-negative-curvature cusp background, corrugation changes curvature. Controls B=(1+5z)^(-1) and B=1-15z/48 (called 'flat' in code for convenience, but NOT flat curvature as a conformal metric; it is linear-weight control). Every profile has positive w for |epsilon|<1 and same asymptotic radii. No arithmetic or zeta data. Geometry is fixed externally. This metric is intrinsically 2D; no specific embedding or materials claimed.

From action integral (w psi_tau²-|grad psi|²)/2 dz dy dtau, real scalar wave w psi_tautau=psi_zz+psi_yy. Energy is positive conserved with outgoing flux -psi_tau psi_z. Harmonic exp(-ik tau), mode expansion in exp(i m y)/sqrt(2pi) gives u''=(M²-k² W)u, M diagonal integers, W Hermitian Fourier multiplication. Physical omega=c*k/b. At k=1.7 left lead modes m=-1,0,+1 propagate, right only m=0. Evanescent modes retained internally. Define J=Im u†u', L=Im u†M u'. Differentiating gives J'=0 and
 L'=-k² Im(u† M W u)= (k²/2) integral_0^2pi (partial_y w)|psi|² dy.
Thus reflected angular imbalance is exactly supplied by fixed geometry torque, not a failure of reciprocity or angular momentum conservation for a complete dynamical system. Fixed geometry is an external support; its mechanical recoil is not simulated. In units above J is proportional to time-averaged energy flux divided by k; L is the corresponding angular wave-action current. Physical torque normalization needs actual scalar-field coupling.

For real w, the bilinear Wronskian of any pair of solutions is constant; in the angular basis conjugation exchanges m and -m. Evaluating on flux-normalized incident scattering states gives S=P S^T P, with P reversing angular labels within each lead, while Hermitian current yields S†S=I. Directional conversion at fixed incoming m=0 is allowed despite reciprocity. Mirror geometry phase -> -phase exchanges outgoing +m/-m for radial incidence. For small epsilon, off-diagonal amplitudes are first order by resolvent perturbation (provided no pole at operating frequency); powers are O(epsilon²). In fact transformation y->y+pi reverses epsilon, making powers even and the first correction to quadratic law O(epsilon^4) when analytic. Not evidence of arithmetic criticality. Scalar conformal model also admits a flat graded density wave realization w psi_tautau=Delta psi, so this signature alone cannot identify curvature.

## Executed open-port experiment
At k=1.7, epsilon=.25, phase=0, +/-2.5z, or fixed seed smooth randomized phase, run all 3 backgrounds at (240 intervals, |m|<=4) and (480, |m|<=6). Exact discrete outgoing/evanescent lead conditions: theta=arccos(1-h²(k²B-m²)/2) with Im theta>=0; ghost value exp(i theta) u_boundary minus 2i sin(theta) incident amplitude. Normalize incident channels by 1/sqrt(sin theta) and outgoing by sqrt(sin theta). Discrete interior J_j=Im u_j†u_(j+1), angular L_j similarly with M. Independent torque sum -h² sum_j Im u_j† M (k² W_j-M²)u_j matches L_last-L_first. These currents have common discretization factor h relative to derivatives, canceled by normalization. Measure all columns of 4x4 S, not just selected incidence. 24 coarse/fine solves, 6 repeated mirror checks, 5 weak-corrugation solves: 35 on final executed run. Earlier successful run lacked angular-current assertion; final code adds it. No failed final assertions.

Fine-grid powers for reflected m=-1,+1 from incident left m=0:
| B | phase | P- | P+ |
|---|---|---:|---:|
| cusp | 0 | .0029443584 | .0029443584 |
| cusp | +2.5z | .0002750336 | .0013537545 |
| cusp | -2.5z | .0013537545 | .0002750336 |
| cusp | random | .0006632018 | .0005879620 |
| power | 0 | .0010874074 | .0010874074 |
| power | +2.5z | .0000941288 | .0004112271 |
| power | -2.5z | .0004112271 | .0000941288 |
| power | random | .0002303769 | .0001808673 |
| linear-weight | 0 | .0157808871 | .0157808871 |
| linear-weight | +2.5z | .0015846646 | .0276033620 |
| linear-weight | -2.5z | .0276033620 | .0015846646 |
| linear-weight | random | .0149543960 | .0206587741 |

Fine-grid max unitarity error 2.26e-14; reciprocity 1.73e-12; cross-section energy current drift 1.25e-13; angular current budget error 2.46e-14. Max coarse/fine S discrepancy 2.04e-4. Cusp weak total converted power / epsilon² at .0125,.025,.05,.1: .02609001858,.02608979760,.02608891369,.02608537766; at epsilon=0 both powers exactly zero. Weak scaling agreement across this range about .018%. Linear-weight control gives substantially stronger chirality and conversion than the cusp. This is a positive demonstration of ordinary physical angular mode interaction, and negative evidence for identifying arithmetic physics with chiral conversion alone. Not a decisive falsification of the broad user hypothesis.

Physical test: calibrated conformal surface or graded-density scalar waveguide, drive m=0 at omega=1.7c/b, measure reflected angular spectra and total port flux for handedness reversal; measure support torque if physical coupling is independently known. Controls same lead circumference and identical incident power; equal epsilon and envelope, not matched optical length or equal curvature. The twist and numerical operating values are chosen inputs, not emergent frequencies or fits. Random control is a single fixed realization, not a statistical disorder ensemble. Only one frequency and two combined spatial/angular refinements, no time-domain pulse, no lab test, no continuum error enclosure. No CI replay claimed.

## Reproduction (executed local Python; OPENBLAS_NUM_THREADS=1 python ps70.py)
```python
import numpy as np
from scipy.sparse import diags,kron,eye,block_diag,csc_matrix
from scipy.sparse.linalg import splu
L=3.; k=1.7
rng=np.random.default_rng(7001); phases=rng.uniform(0,2*np.pi,4)
def solve(n,M,kind,e,q):
 z=np.linspace(0,L,n+1); h=L/n; m=np.arange(-M,M+1); d=len(m)
 if kind=='cusp': b=(1+z)**-2
 elif kind=='power': b=(1+5*z)**-1
 elif kind=='flat': b=1-15*z/(16*L)
 f=np.sin(np.pi*z/L)**2
 if isinstance(q,str): phase=sum(np.sin(j*np.pi*z/L+p)/j for j,p in enumerate(phases,1))*2
 else: phase=q*z
 coeff=b*e*f/2*np.exp(-1j*phase)
 blocks=[diags([np.full(d-1,a),k*k*bb-m*m,np.full(d-1,a.conjugate())],[-1,0,1],format='csc') for a,bb in zip(k*k*coeff,b)]
 A=kron(diags([np.ones(n),-2*np.ones(n+1),np.ones(n)],[-1,0,1]),eye(d),format='csc')+h*h*block_diag(blocks,format='csc')
 theta=[np.arccos((1-h*h*(k*k*bb-m*m)/2).astype(complex)) for bb in [b[0],b[-1]]]
 theta=[np.where(t.imag<0,-t,t) for t in theta]
 ports=[]; bd=np.zeros((n+1,d),complex)
 for j,t in zip([0,n],theta):
  bd[j]=np.exp(1j*t)
  for a in np.where((abs(t.imag)<1e-12)&(t.real>0))[0]:ports.append((j,a,np.sin(t[a].real)))
 A=A+diags(bd.ravel(),format='csc'); B=np.zeros(((n+1)*d,len(ports)),complex)
 for p,(j,a,v) in enumerate(ports):B[j*d+a,p]=2j*np.sqrt(v)
 U=splu(A).solve(B); S=np.array([np.sqrt(v)*U[j*d+a] for j,a,v in ports])-np.eye(len(ports)); P=[next(i for i,(j2,a2,v2) in enumerate(ports) if j2==j and a2==d-1-a) for j,a,v in ports]
 u=U.reshape(n+1,d,-1); J=np.imag(np.sum(u[:-1].conj()*u[1:],axis=1)); flux=np.max(np.abs(J-J[0])); unit=np.max(abs(S.conj().T@S-np.eye(len(ports)))); rec=np.max(abs(S-S.T[np.ix_(P,P)]))
 JL=np.imag(np.sum(m[None,:,None]*u[:-1].conj()*u[1:],axis=1))
 torque=-h*h*np.array([np.imag(np.sum(m[:,None]*v.conj()*(C@v),axis=0)) for C,v in zip(blocks[1:-1],u[1:-1])])
 terr=np.max(abs(JL[-1]-JL[0]-torque.sum(axis=0)))
 assert max(unit,rec,flux,terr)<1e-8
 pm,pp=abs(S[0,1])**2,abs(S[2,1])**2
 return pm,pp,unit,rec,flux,terr,S
if __name__=='__main__':
 for kind in ['cusp','power','flat']:
  for q in [0,2.5,-2.5,'random']:
   a=solve(240,4,kind,.25,q); b=solve(480,6,kind,.25,q)
   err=np.max(abs(a[-1]-b[-1])); print(kind,q,*b[:6],err,flush=True); assert err<.001
   if q==0:assert abs(b[0]-b[1])<1e-10
  p=solve(480,6,kind,.25,2.5); m=solve(480,6,kind,.25,-2.5); assert abs(p[0]-m[1])+abs(p[1]-m[0])<1e-10
 weak=[]
 for e in [0,.0125,.025,.05,.1]:
  a=solve(480,6,'cusp',e,2.5); print('weak',e,*a[:2],(a[0]+a[1])/e**2 if e else 0)
  if e:weak.append((a[0]+a[1])/e**2)
  else:assert a[0]+a[1]==0
 assert max(weak)/min(weak)-1<.001
```

## RESUME HERE
Manager audit request: check conjugate channel reciprocity and torque sign, and scope of flat graded analogue. Next experiment: use an initially untwisted deformable geometry, give its orientation independent mechanical inertia and reciprocal wave torque, and test whether handedness/twist emerges from a symmetric initial perturbation without prescribing phase(z). Compare identical drive with fixed and freely rotating geometry; distinguish driven instability from spontaneous free motion. This is not a new proof of RH. P1/G1 open. No notification warranted.