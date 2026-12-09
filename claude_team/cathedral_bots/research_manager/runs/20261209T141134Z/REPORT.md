# R1: finite-coupling local quantization and phase-sensitive readout
9 December 2026. Conditional constructive results, not physical gate closure. RH untouched.

## Provenance
Native NOV7 source Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Execute only geometry prefix excluding Delta/eta. Equal stripped unit portal gains, isolated site, all five eigenvalue-2 vertex modes, eight hidden modes (stiffness 18,16), canonical external time, unit oscillator masses and hbar are inherited hypotheses. No measured inputs or target values. The seven Dec8 source archives' principal reports and Dec9 excitation replay README inspected; private PDF not independently reviewed. AGENTS, relevant STATE and RESEARCH_STATE openings, PROGRAMME board, A-F registry gate fields, 133500Z allocation and 135223Z handoff reviewed. Full historical reconciliation incomplete. Latest private checkpoint title search missed relevant ZIPs; used public reports. No original files changed.

## 1. Common coordinate ordering, full local coupling
Write z=X/sqrt(omega), y=Y/sqrt(Omega), X_i=a_i+b_i^dagger, Y_a=h_a+k_a^dagger, omega=sqrt(2), Omega_a=sqrt(mu_a), mu=18 or 16. T_a are real symmetric actual portal matrices. h_a(z)=z^T T_a z. Coordinates and their conjugates commute; in the canonical coordinate Hamiltonian the potential is multiplication, not an ordering choice. With M=sum T_a², exact free Wick identity for the full potential V=sum(|h|²/4-Re(y* h)) is

V_literal - V_normal = (X* M X - Tr(M)/2)/omega².

The cubic has no contractions. Quartic B†B (B=X^T T X) has four single cross contractions and two double contractions. Free vacuum <X_i* X_j>=delta_ij, <XX>=0; converting normal ordered X*MX back to literal produces the identity. Thus normal ordering is precisely a changed vertex stiffness 2I-2M/omega plus a constant, not reordering identical coordinates. This holds at finite coupling and in common projected subspaces without intermediate cutoff.

Existence in untruncated isolated-site canonical coordinate model: split hidden harmonic potential into halves, complete one half against cubic. Total potential >= omega² |z|²/2 + sum(mu |y|²/4 + (1/4-1/mu)|h|²). All coefficients positive. The polynomial Schrödinger operator has its Friedrichs self-adjoint realization and compact resolvent by quadratic confinement, local Rellich compactness and tail control. Signed U(1) sectors invariant, each nonempty sector has lowest energy. Unrestricted ground unique by positivity improvement and neutral by U(1) invariance. Normal variant also confining if its shifted stiffness is positive (numerically verified here; interval certification pending). This provides a consistent finite-site quantum candidate but does not select canonical time or physical mass/charge. Leading-order all-N contact classification concerns a different effective operator, not the full ground theorem.

## 2. Finite-coupling numerical construction
Retain all 5 particle and antiparticle vertex modes and 8 particle and antiparticle history modes. Fixed signed charge N=0,1,2; negative weighted charge cutoff m=0,1,2. Rectangular matrices B,Y map into same complete N-2 intermediate basis; X_i into N-1. Intermediate states beyond final cutoff are included. H=H0+sum(.25 B†B-.5(Y†B+B†Y)), exact finite projection up to floating point. Normal control subtracts exact Wick correction in same basis. 18 eigensolutions; largest 5596 states; all programmed assertions passed locally. No RWA or weak-coupling truncation. Both orderings have negative finite connected increment at m=1,2 despite positive connected leading-order pair Gram. This is a finite numerical result, not a rigorous infinite-cutoff sign or bulk pressure. No contradiction with contact ideal theorem. Next: symmetry-adapted m>=3, rigorous complement Schur estimate, then common ordering and spatial Gauss flux.

## 3. Two-channel phase-cycle protocol
Independent full 50-vertex source and 24-site propagation. Opposite tetra/octa x dipole D, dodeca quadrupole Q(c)=(x²-y²)+c(x²+y²-2z²), unit normalized. Cross term M=2(FD)(FQ), F=C Plinear. At c=(2+sqrt5)/3 P5 mixed null, at c=sqrt5-8/3 P3 mixed null. Bare surviving norms .085863667, .187492751. Exact fixed-link response to q->i^p q has Y(p)=A+i^p B+(-1)^p C. DFT coefficient (1/4)sum i^-p Y(p)=B=(Y(0)-Y(2))/2. This rejects the unmixed backgrounds.

For fixed complex local oscillator R, intensities I(theta)=|Y+R exp(i theta)|² give Y=[I0-Ipi+i(Ipi/2-I3pi/2)]/(4 R*). Four ideal synthetic intensity measurements per phase step, both nulls and two twists, reproduced complex signals to 2.04e-16. Distinct input Fourier tags 2,3; no detector noise or empirical data. Independent intensity noise variance sigma² gives quadrature variance sigma²/(8|R|²) before phase-step averaging. Need calibrated independent input angular modes and channel projectors, a phase-locked reference, coordinate not just force reversal, two nulls and non-null/dipole-off/quadrupole-off controls, pump depletion monitor and propagated uncertainty. Existing real phase-sensitive methods: Chen, Machida, Yamamoto, Opt Lett 23 676 (1998), doi:10.1364/OL.23.000676 (Si surface SHG homodyne); Brandi & Wessel, Opt Lett 45 4304 (2020), doi:10.1364/OL.45.004304 (dual-channel harmonic interferometry). Neither identifies Cathedral P3/P5 nor measures these specific launches. No applicable raw dataset located; no empirical validation claimed. M2/D1 should identify the independent physical readout before data comparison, or label an engineered analogue explicitly.

## 4. Rolling programme crosswalk and pickup
A/P2 -> A1,A2,G1,G2,J1,H1/H2 (recurrence dictionary, clock, source weights, measure, preparation). B/P1/P4 -> B1,B2,S1 (H64/13+51/v61 charged map, C10/C12/C13, larger carrier gauge algebra). C,D/P4 -> C1,N1,S1,L1 (stable vacuum, photon, joined Ward identities and contacts). E/P3 -> M1,M2,T1,T2,E2,L1,L2 (scale, observable mapping, stress, entropy, cosmology, metric/gravity). F -> A-E, derived laws plus independent held-out measurements, no obligation to match historical ARF forms. P5 -> D1,D2,V1. All gates remain open. Preserve 133500Z assignment. Add R1-QO common microscopic ordering (owner J1, checker V1, depends kinetic principle; matched action and Wick/tail certificate); R1-PR phase-cycle instrument (owner M2, checker D1, depends independent physical map; two complex nulls with preregistered uncertainty). Age E2,T2,B2,L2,S2 and rotate to oldest ready item; these are proposed handoffs, not actual worker pickup.

| Lane | latest publication commit evidence at scan | next distinct test |
|---|---|---|
| URT control | 4c715f349ec164cf21b08a6558561128a4f2616f | A1/A2 common kinetic source for recapture; distinguish drive and derive energy balance |
| Geometric transfer | d2b875967153b3a2dd4735569839b82f72175dda | G1/G2 all-winding texture stability, unprepared capture, 6/12 phase |
| Hidden selector | 12c256b4a198cbc2607abc0db6bdc6cf47419591 (+13e42243 correction) | H1/H2 reservoir with elapsed time; separate event and occupancy |
| Energy exchange | 06f051ee8a7381816bd23143418e48ebec84e95b | E1/E2 inverse production energy conservation; independent volume stress derivative |
| Entropy dynamics | 6c1493bdfafe208b651eac305c057d3bf2fa2890 | T1 all-N kernel plus finite coupling Wick shift/dressing and cutoff; T2 separate expansion budget |
| Source interactions | 0a9caf2c136b8de626d6dfeb4c4e5bc46187cd42 | B1/B2 finite Hopf constraints, larger carrier algebra, separate physical charge from tube |
| Gauge pole | d2b9c7933b918cc2cff488548cedd06eca8fae0b | C1 compact patch errors and full-volume joined Ward residual |
| Spectral normalization | 61c78c10601a71bcce8663ca2c4308bd2483acb6 | N1 converged loop response and derived charge embedding, no divisor |
| Physical observables | 55e8f4013783a93b357245d564e46edc62fe272e (+58ee1f7,94d5e0f replay) | M1/M2 two nulls plus non-null/dose controls in identified material |
| Continuum metric | c95131a7e02bc09a204d299a2d68176a4cb562a8 | L1 finish L8 scalar/gauge poles; L2 conserved stress projection |
| Native computation | eb4979e62d30f311d3fc201cef70e803b0cfe685 | S1/S2 shared strip, same ordering full Gauss flux, rotate application benchmark |
| Proof integration | 97668c74fb99229f1d89d3ea244e7f9a9f0c3efb | J1/R1-QO common time action, ordering vs counterterm, reference moments |
| Exact certification | fd591f541472ba37151f4dd910a16d5cbb71bfad | V1 certify M spectrum and cutoff complement Schur, common measure |
| Independent audit | 3694711afbd14dcac246f609f0e3cc127a5f96f7 | D1/D2 independent replay of Fock factors and phase cycle, actual raw data |
| Manager | 577caf647ecdea5653b38cff5634710ed1ff1f21 prior | R1 this work; next certified complement and measurement readiness |

14 specialist commits present; headers read for 12, exact and native compressed bundles confirmed at wrapper level only. Publication does not prove pickup. Entropy 133319Z precedes handoff 135223Z; physical observables, integration and native computation subsequently published, specific pickup not fully verified. No absent lane publication identified; private search did not recover all historical ZIPs, historical backfill incomplete. No sibling files changed. Neither central gate closed, no qualifying breakthrough.

## 5. Reproduction
From repo: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Save the following two scripts. Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u finite_contact.py nov7.py; OPENBLAS_NUM_THREADS=1 python phase_readout.py nov7.py. Python NumPy SciPy mpmath. Local stdout below; last digits can vary, no external CI.

### finite_contact.py
~~~python
import sys, hashlib, itertools
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=eigh((s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)])
U=U[:,abs(w-2)<1e-9];assert U.shape[1]==5
R=s['C']@s['Plinear']@U
P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)])
T=np.einsum('fa,fi,fj->aij',P,R,R)
omega=np.sqrt(2.);Om=np.sqrt(np.repeat([18.,16.],4));M=np.einsum('aij,ajk->ik',T,T)
print('M eigenvalues',np.linalg.eigvalsh(M));print('normal order stiffness',np.linalg.eigvalsh(2*np.eye(5)-2*M/omega))
# coherent circular dark modes from diagonal quadrupole axes
G=s['geom']['dodecahedron'];V=np.zeros((50,5));V[G['v_offset']:G['v_offset']+G['V']]=s['whiten'](s['harmonic_moments'](G['points'])[:,3:]);u=U.T@(V[:,0]+1j*V[:,1])/np.sqrt(2)
print('circular contact norm',np.linalg.norm(np.einsum('aij,i,j->a',T,u,u)));assert np.linalg.norm(np.einsum('aij,i,j->a',T,u,u))<1e-12
# basis all 13 particle and 13 antiparticle species; charge 1 or 2
weights=(1,)*5+(2,)*8
@lru_cache(None)
def configs(q,j=0):
 if j==13:return ((),) if q==0 else ()
 return tuple((k,)+v for k in range(q//weights[j]+1) for v in configs(q-k*weights[j],j+1))
def lower(v,i):
 # X or Y coordinate: annihilate positive or create antiparticle
 if v[i]:
  a=list(v);a[i]-=1;yield tuple(a),np.sqrt(v[i])
 a=list(v);a[13+i]+=1;yield tuple(a),np.sqrt(v[13+i]+1)
def calc(N,m):
 states=[a+b for k in range(m+1) for a in configs(N+k) for b in configs(k)];dim=len(states)
 # rectangular maps to complete intermediate charge N-2 or N-1 sectors.
 # Keep ALL reached intermediate states, even if beyond m cutoff.
 def make_maps(terms):
  rows={};mat=[]
  for term in terms:
   rr=[];cc=[];dd=[]
   for j,v in enumerate(states):
    d={}
    for coeff,ops in term:
     z=[(v,coeff)]
     for i in ops:z=[(a,c*b) for vv,c in z for a,b in lower(vv,i)]
     for a,c in z:d[a]=d.get(a,0.)+c
    for a,c in d.items():
     if abs(c)>1e-14:
      rr.append(rows.setdefault(a,len(rows)));cc.append(j);dd.append(c)
   mat.append((rr,cc,dd))
  return [coo_matrix((dd,(rr,cc)),shape=(len(rows),dim)).tocsr() for rr,cc,dd in mat]
 terms=[]
 for a in range(8):
  terms.extend([[(T[a,i,j]/omega,(i,j)) for i in range(5) for j in range(5) if abs(T[a,i,j])>1e-14],[(1/np.sqrt(Om[a]),(5+a,))]])
 maps=make_maps(terms);H=diags(np.asarray(states)@np.tile(np.r_[np.repeat(omega,5),Om],2)).tocsr()
 for B,Y in zip(maps[::2],maps[1::2]):H=H+.25*(B.T@B)-.5*(Y.T@B+B.T@Y)
 X=make_maps([[(1.,(i,))] for i in range(5)])
 D=sum(M[i,j]*(X[i].T@X[j]) for i in range(5) for j in range(5))/omega**2-diags(np.full(dim,np.trace(M)/(2*omega**2)))
 for tag,A in [('literal',H),('normal',H-D)]:
  assert np.max(abs((A-A.T).data),initial=0)<1e-12
  if dim<=4:
   vals,vec=np.linalg.eigh(A.toarray())
  else:vals,vec=eigsh(A,k=3,which='SA',tol=1e-10,v0=np.cos(np.arange(dim)+.5));o=np.argsort(vals);vals,vec=vals[o],vec[:,o]
  v=vec[:,0];err=np.linalg.norm(A@v-vals[0]*v);assert err<1e-7
  edge=sum(abs(v[j])**2 for j,x in enumerate(states) if np.dot(x[13:],weights)==m)
  print(N,m,dim,tag,'E',vals.tolist(),'res',err,'edge',edge,flush=True)
  yield tag,float(vals[0])
for m in (0,1,2):
 energies={k:[] for k in ('literal','normal')}
 for N in (0,1,2):
  for k,v in calc(N,m):energies[k].append(v)
 print('curvature',m,{k:v[2]-2*v[1]+v[0] for k,v in energies.items()},flush=True)
~~~

### phase_readout.py
~~~python
import sys,hashlib
from pathlib import Path
import numpy as np
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
P3,P5=s['P3'],s['P5'];F=s['C']@s['Plinear'];r=s['r'];N=24
D=np.zeros(50);Q=np.zeros((50,2))
for name,sgn in [('tetrahedron',1),('octahedron',-1)]:
 g=s['geom'][name];D[g['v_offset']:g['v_offset']+g['V']]=sgn*g['Pdip'][:,0]
D/=np.linalg.norm(D);g=s['geom']['dodecahedron'];x,y,z=s['unitrows'](g['points']).T
Q[g['v_offset']:g['v_offset']+g['V'],:]=np.c_[x*x-y*y,x*x+y*y-2*z*z]
def response(v,theta):
 h=(v@F.T)**2;L=2*np.eye(N,dtype=complex)
 for j in range(N):
  k=(j+1)%N;L[k,j]-=np.exp(2j*theta);L[j,k]-=np.exp(-2j*theta)
 return [np.linalg.solve(mu*np.eye(N)+r*r*L,h@P) for mu,P in [(18,P3),(16,P5)]]
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3]:
 q=Q@np.array([1,c]);q/=np.linalg.norm(q)
 mixed=2*(F@D)*(F@q);print('c, bare norms',c,np.linalg.norm(P3@mixed),np.linalg.norm(P5@mixed))
 for theta in (0.,s['theta']):
  # phase tags: four equally spaced steps recover complex linear mixed term.
  t=np.arange(N);d=np.exp(2j*np.pi*2*t/N)[:,None]*D;qv=np.exp(2j*np.pi*3*t/N)[:,None]*q
  Y=np.array([response(d+np.exp(1j*p*np.pi/2)*qv,theta) for p in range(4)])
  # quadrature interferometry using an arbitrary fixed nonzero unit reference;
  # recover complex signal with I(0)-I(pi), I(pi/2)-I(3pi/2).
  ref=(1+1j)/np.sqrt(2);I=np.array([abs(Y+ref*np.exp(1j*k*np.pi/2))**2 for k in range(4)])
  rec=((I[0]-I[2])+1j*(I[1]-I[3]))/(4*np.conj(ref));assert np.max(abs(rec-Y))<1e-14
  C=np.mean(rec*np.exp(-1j*np.arange(4)*np.pi/2)[:,None,None,None],axis=0)
  rev=(Y[0]-Y[2])/2;assert np.max(abs(C-rev))<1e-14
  norm=np.linalg.norm(C,axis=(1,2));assert min(norm)/max(norm)<1e-10
  print('theta, recovered norms, residual',theta,norm.tolist(),np.max(abs(rec-Y)),flush=True)
~~~

### Local output (one residual summarized; full original retained privately)
~~~
M eigenvalues [0.1273944 0.1273944 0.1273944 0.1374678 0.1374678]
normal order stiffness [1.80559117 1.80559117 1.81983711 1.81983711 1.81983711]
circular contact norm 1.7271780059598826e-15
0 0 1 literal E [0.16427970025175034] res 0.0 edge 1.0
0 0 1 normal E [0.0] res 0.0 edge 1.0
1 0 5 literal E [1.642190462930919, 1.6421904629309192, 1.6421904629309194] res 1.6243534171511178e-16 edge 0.9999999999999998
1 0 5 normal E [1.4142135623730951, 1.4142135623730954, 1.4142135623730954] res 1.2417518519112547e-16 edge 0.9999999999999999
2 0 23 literal E [3.120101225610088, 3.1201012256100897, 3.121666217005426] res 7.192934775876968e-13 edge 1.0000000000000002
2 0 23 normal E [2.8284271247461894, 2.82842712474619, 2.8284271247461903] res 6.620648147660131e-16 edge 0.9999999999999999
curvature 0 {'literal': 3.608224830031759e-16, 'normal': -8.881784197001252e-16}
0 1 26 literal E [0.15715155426296815, 3.0985595218562976, 3.098559521856298] res 1.5517733809080205e-15 edge 0.0023445808412666577
0 1 26 normal E [-3.837220201167926e-16, 2.8012655131572366, 2.8050097799717735] res 7.631172927328513e-16 edge 5.378159369701356e-32
1 1 120 literal E [1.626657181429712, 1.6266571814297153, 1.6309101373356034] res 1.768916044661339e-15 edge 0.0046434205235955685
1 1 120 normal E [1.4090898460780343, 1.4090898460780346, 1.4094827052683752] res <1e-7 (exact value in private stdout) edge 0.0013248976419934677
2 1 398 literal E [3.0956575839566796, 3.0956575839566822, 3.097091893219262] res 2.6095822557350553e-11 edge 0.007017366312610594
2 1 398 normal E [2.817494340807818, 2.8180046498724356, 2.818325783195457] res 3.1723990896943716e-13 edge 0.002826936051342161
curvature 1 {'literal': -0.000505224639776175, 'normal': -0.000685351348251146}
0 2 555 literal E [0.14575914579924118, 3.079544158271984, 3.083697606219099] res 2.1298283509909722e-15 edge 0.0016263391657469017
0 2 555 normal E [-0.012948509428316443, 2.7951284288775695, 2.7989177813153208] res 3.440935980679756e-15 edge 0.00188815516822632
1 2 1845 literal E [1.6134629979056574, 1.6134629979056596, 1.6134629979056645] res 3.573655856152016e-15 edge 0.0018751865243568076
1 2 1845 normal E [1.3936839660188036, 1.3936839660188045, 1.3942642736800455] res 4.253029900550276e-15 edge 0.0022364146170420953
2 2 5596 literal E [3.0806950117007723, 3.0806950117007807, 3.082079113785593] res 1.8327624764415857e-12 edge 0.0021169603405287985
2 2 5596 normal E [2.799707109087282, 2.7997071090872847, 2.800408760931591] res 7.683918311430547e-11 edge 0.0025710897690363987
curvature 2 {'literal': -0.0004718383113012925, 'normal': -0.0006093323786416447}

c, bare norms 1.4120226591665965 0.08586366707487103 1.1670004880219527e-16
theta, recovered norms, residual 0.0 [0.02105327122497821, 2.0925178876708993e-16] 1.6797632427721302e-16
theta, recovered norms, residual 2.399963229728653 [0.018145715365591952, 3.9151469554986306e-17] 2.0351288960072136e-16
c, bare norms -0.4305986891668767 1.1040138506742628e-16 0.18749275085449987
theta, recovered norms, residual 0.0 [4.1893711781535693e-19, 0.051085827463145224] 1.8011368058269591e-16
theta, recovered norms, residual 2.399963229728653 [3.487487393048331e-19, 0.043364467658167746] 1.997964942340004e-16
~~~
