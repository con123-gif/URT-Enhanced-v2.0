# Entropy dynamics 20261209T053434Z — exact local Gauss quantum sector and dark-to-bright transport
Conditional construction, not promoted; no physical gate closure, no RH work.

## Provenance, scope and coordination
Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading docs/RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd; seven specified Dec8 packages inspected in previous runs and retained unchanged. Private title search recovered own prior 033203Z, 014027Z, 004121Z, 164314Z; no 04:38 checkpoint located. Previous 033203Z publication verified at c4c5960fde936463fa22095a483cca3a51d2d9f8. Recovered manager 052146Z report (direct guessed public REPORT path 404), control_law 052703Z and geometric_transfer 052451Z reports. Manager requested quantized charge-shell Gauss-reduced phase measure and dark-to-bright conserved dynamics. Prior classical shell coarea and phase volume not simply repeated. Energy_exchange 045320Z package recovered; report not yet read in this run. Native NOV7 source exact Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 at research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, verified and executed its geometry prefix excluding Delta and eta. All actual dimensionless constants in geometry traced to original. New canonical Lorentzian time, particle-only positive-frequency RWA, unit electric inertia, two-site open-edge clock truncation, equal stripped gains, low native vertex band, and neutral mediator are explicitly conditional. These are not derived native v61 kinetics, charge normalization or original frozen relative coupling. Neither measured constants nor target odds enter. No historical full CI/queue reconciliation.

## 1. Exact Gauss-reduced finite quantum charge sector
Use all five polarizations of lowest nonconstant native vertex band lambda=2, both four-dimensional hidden quartets of history stiffness 18,16, actual portal tensor T_aij=sum_f P_fa (C Plinear U)_fi (C Plinear U)_fj. Here U actual K eigenspace. On two adjacent clock sites with open edge, define local canonical complex oscillator frequencies omega=sqrt(2+r²), Omega_a=sqrt(mu_a+r²), r=pi/e, diagonal stiffness from one boundary edge. One-sign RWA z=a/sqrt(omega), y=h/sqrt(Omega) with conjugate sign convention in the negative copy. Charged oscillator hopping from retained −r² Re(z1* exp(i sigma theta) z0) is −r²/(2omega) per oriented term; hidden hopping −r²/(2Omega) with charge 2. Quantization convention corresponds to complex fields with real-component kinetic energy 1/2. Negative copy contains negative charges, not a negative kinetic energy. Opposite species total charges +2,−2, separate conserved particle charge sectors. Each species consists of normalized pair states over ten vertex modes (55 states) or one history excitation in sixteen modes; dimension 71. Use two copies, product 5041. One open compact gauge link has integer electric flux e. In oriented Gauss convention q0−e=0, q1+e=0 with external boundary flux zero, e=n0plus−n0minus for each basis vector. A charged hop changes n0 and e by same signed integer; choose shift operator in that convention, quotient open-link gauge phase. Thus the 5041-dimensional basis is a Gauss-reduced isometric embedding into matter plus electric-link Hilbert space, not merely a net-neutral constraint. No link cutoff needed because allowed e=-2,...,2. Electric energy e²/2 from unit inertia hypothesis. All local conversion/onsite interactions conserve each site charge and commute with e. The phase on a single open edge is pure gauge, hence no claim of golden holonomy selection.

Exact RWA pair annihilation map B_a on normalized Fock pair basis: T_aij/omega times sqrt(2) for i=j or 2 for i≠j (same site), zero for split pairs. Portal cubic −(h† B+B†h)/(2sqrt(Omega_a)); positive charged contact B†B/4. Construct boson number-conserving one-body lift a†_i a_j by exact occupancy square roots even at repeated index. Check Hermiticity and local charge (Vpair+Cubic) block. This is a charge-truncated projection of a hypothetical quantization, not full counterrotating canonical Hamiltonian. Both source-prepared rays v3 and v5 maximize sector B†B on one site; neither is assumed sector-pure; actual B3/B5 norms [.0403007,.1900063] and [.0240656,.3181885]. Dark ray canonical circular d from native dodecahedron obeys T(d,d)=0 and ||d||=1. Uncoupled orientation dark subspace invariant under polarization-blind hops, electric flux and charged conversion; no hidden from exact dark-dark starting state.

## 2. Static neutral mediator repair and quantum dynamics
Geo sibling's conditional real neutral source u_{a,j}=sum_sigma z_sigma,j* T_a z_sigma,j. Introduce real neutral oscillator v with potential u²/4+mu v²/2−vu. Static elimination gives lambda_a u², lambda_a=1/4−1/(2mu_a), no target coefficient. In one-sign particle RWA u=Σ a† T a/omega in each species, sum both. Compare literal operator square and normal-ordered square subtracting one-body a†(T/omega)²a in same-species terms, leaving mixed-species unchanged. Neither ordering is selected by native action. Both yield finite Hermitian models and exact Gauss; the literal square is positive, normal ordered need not be. No artificial reservoir or refresh.

Use exp(-iHt), time 0..40 in 81 samples, 7 initial states: onsite dark-dark, P3-maximizing pair rays, P5-maximizing pair rays, dark/P3-maximizing pair, hidden3 pair, hidden5 pair, separated dark. RWA history numbers measured as mean per species (each copy can have at most one history). Relative fraction among history excitations only if denominator nonzero; not physical exchange odds. The current d<n_s>/dt = i<[H,n_s]> = sum_i 2 n_s(i) Im(conj(psi_i)(Hpsi)_i). Numerically integrate sampled currents and compare actual population changes, error from coarse .5 time quadrature (not unitary integrator). Norm and interacting energy errors <5e−14 and 5e−13 respectively for all static controls. Entropy of electric flux label distribution p_e and reduced species entropy in Gauss-fixed product isometry (not a gauge-invariant local tensor factor entropy) computed. Exact total pure-state entropy 0 and not dissipative. Correlations do grow, but no monotone entropy theorem; initial/final and max shown, many starts nonmonotone. If instead tracing physical electric factor, reduced matter density would additionally dephase differing site-charge sectors; not evaluated here.

Without neutral contact exact dark-dark produces mean populations below 1e−27. Literal neutral square lifts dark protection: max hidden3 ~9.94855e−6, max hidden5 .00871838; late mean 6.82008e−6,.00608356. Normal-order result max ~8.64688e−6,.00822922. Separated dark gives less conversion due contact overlap. These are actual unitary transitions from no hidden initial amplitude, not external damping. In this truncated branch transient production favors P5, not a universal suppressed P5. Both initially hidden populations persist to different degrees (finite windows, no physical decay law). P3-maximizing ray produces large P5 because source directions are mixed. Electric flux entropy and species entropy change from 0 in pure product to final values ~.9051,1.5914 for dark literal contact, vs .7612,.9953 without it. Exact global energy and both charges preserved.

## 3. Invariant quantum microcanonical and dephased ensembles
For an isolated low spectral interval I, rho_I=P_I/rank P_I is stationary by spectral calculus and maximizes entropy among normalized states supported on interval. No Gibbs beta; physical preparation of equal weights not derived. Two independent sparse eigsh runs (36/56 modes), numerical low-spectrum match and subspace agreement, residuals <1e−8. Select diagnostic intervals ending at largest gaps among first 24 roots, one restricted to rank>=5. No interval-certified exact spectrum or lower completeness; numerical agreement only.

Literal square: ground isolated, gap .002756013784622091, per-species hidden weights P3=3.3423321717742987e−6, P5=2.0217168772628757e−7. Normal ordered gap .0028457622063067234, weights 3.1421073643027376e−6,1.0847290696777533e−7. Thus ground has smaller P5 than P3 **in this model**, but both mostly vertex occupancy. Rank24 low shell reverses this order: literal 3.3559831894696235e−6,9.108794499004716e−5; normal 3.2379193568993866e−6,8.808529621270848e−5. Very small energy-width differences already alter relative hidden norm probabilities substantially; no target selection. Quantum microcanonical entropy log24=3.178..., ground 0; all charges/electric constraint exact.

For a coherent preparation projected into selected shell, infinite Cesaro time average is C_H(rho)=sum_distinct_E P_E rho P_E, retaining within-degenerate coherences. Numerical grouping at 1e−8 only, may group near degeneracies unresolved. For pure projected preparation entropy = −sum w_E log w_E, purity Σw_E². Pinching entropy increase equals D(rho||C_H(rho)) for any state, but represents time averaging, not irreversible actual Hamiltonian evolution. The rank24 projected preparations are strikingly nonuniform and not equivalent to microcanonical: literal dark projected shell weight .0001222859, Cesaro P3/P5 3.9513e−6,.0002125312; dark/bright weight .00617064, Cesaro 3.2530e−6,.0001835374. Entropies .25614,.77266 rather than log24. Ground projected weights extremely small for tested starts; ground projection is postselection, not dynamical convergence. Numerically distinct roots may have actual degeneracy unresolved; no unique attractive stationary law. Preparation issue remains.

## 4. Dynamical neutral oscillator repair
Replace static mediator minimizer with actual real oscillator quantum coordinate v=(b+b†)/sqrt(2 sqrt(mu)), retain local neutral gap sqrt(mu) and literal contact u²/4. Hamiltonian on 17 (vacuum plus 16 one-quantum modes) ×5041 product states; omit neutral spatial hopping and higher quanta, hence explicit Galerkin approximation, not induced native neutral mediator. Exact cross coupling -v u and no fitted gain. Neutral excitations do not affect Gauss. This repair retains memory and reciprocal absorption, not instantaneous static elimination. Compare short-time production coefficient from dark pure input: n_s psi0=0 and n_s^1/2 H psi0=0, so leading <n_s(t)>= t^4 ||sqrt(n_s) H² psi0||²/4 + O(t^5); no first-order amplitude. Static literal coefficients [5.209151721439516e−10,7.643058742584718e−8], dynamic [2.1708024727040062e−8,3.1850811235039546e−6]; independent exact expm checks at t=.02,.01 agree within .01 relative. Dynamic coefficient includes uneliminated literal contact and one-quantum channels; larger number not independently normalized physical decay. 

Actual 85697-dimensional sparse dynamic evolution for 3 starting states, 41 t samples over 0..20, conserved norm/energy max 1.49547e−13/2.65210e−12. Dark-dark max P3/P5 2.076427649535835e−6,.0011842066683858522; late means 1.8614490840068373e−6,.000844653268741901, mediator energy .021985345374719387, mediator excitation .005495751783056835. Thus dynamical inverse production exists in this conditional neutral Gauss model and is weaker in the tested time window than static contact result, despite larger exact short-time coefficient; long-time behavior not inferred from initial curvature. Max 1-quantum occupation among these starts .0090712044 (a truncation diagnostic, NOT a convergence bound on omitted >=2 quanta or whole spectrum). History5 prepared state still retained .84343 mean; no irreversible collapse. Species entropy includes mediator trace in Gauss-fixed isometry; pure entire-system entropy remains zero. Detailed output below.

## Handoff and next repair
Manager independently replay exact low-band Gauss Fock construction, both static orderings and dynamic-neutral oscillator short-time transition. Strongest constructive result: adding the charge-neutral source couples previously exact dark subspaces to real finite unitary hidden production without a reset, and a distinct low quantum ground can be P3 dominated while neighboring shell is P5 dominated. These outputs do NOT identify physical transfer amplitudes or prove a native equilibrium. Next replace two-site open link by actual closed 24-clock with cycle electric flux as an additional quantum degree of freedom; derive electric inertia and physical local charge from native transfer/action, retain all active branches and oscillator cutoffs until convergence. For time-dependent hidden spectral loss use energy/control lanes' reciprocal scattering in same signed Gauss Hamiltonian (not identify finite unitary collapse with escape). Derive reduced entropy production only with physically justified record coarse graining and stationary preparation, not stipulated resets or postselecting the lowest state. No Q161 absolute electromagnetic normalization derived. No independent manager validation or CI, no notification candidate. No old files, RH archives or schedule altered.

Reproduce from unchanged repo checkout: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 into fresh scratch nov7.py. Python NumPy SciPy; save following script as entropy_quantum_gauss.py and run OPENBLAS_NUM_THREADS=1 python -u entropy_quantum_gauss.py nov7.py. First static-only run succeeded; final combined run with dynamic extension, two shell controls and short-time coefficient all assertions passed locally. Exact output from final run. Eigenspace orientation and last digits can vary with numerical library; printed basis-preparation observations not basis invariant. No measured input.

```python
"""Native low-band portal, two-site charge-neutral quantum Gauss sector.
Usage OPENBLAS_NUM_THREADS=1 python -u entropy_quantum_gauss.py nov7.py
Conditional canonical/RWA and static neutral contact; no target numbers.
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix,diags,eye,kron
from scipy.sparse.linalg import expm_multiply,eigsh
from itertools import combinations_with_replacement
p=Path(sys.argv[1]);src=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)];w,U=eigh(K);U=U[:,abs(w-2)<1e-9];assert U.shape[1]==5
R=s['C']@s['Plinear']@U;P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)]);T=np.einsum('fa,fi,fj->aij',P,R,R);r=s['r'];d=5;n=2*d
mu=np.repeat([18.,16.],4);omega=np.sqrt(2+r*r);Om=np.sqrt(mu+r*r);tv=r*r/(2*omega);th=r*r/(2*Om)
g=s['geom']['dodecahedron'];V=np.zeros((50,5));V[g['v_offset']:g['v_offset']+g['V']]=s['whiten'](s['harmonic_moments'](g['points'])[:,3:]);dark=U.T@(V[:,0]+1j*V[:,1])/np.sqrt(2);assert abs(np.linalg.norm(dark)-1)<1e-10 and np.linalg.norm(np.einsum('aij,i,j->a',T,dark,dark))<1e-12
pair=list(combinations_with_replacement(range(n),2));npair=len(pair);nb=npair+16;lookup={ij:i for i,ij in enumerate(pair)};occ=np.array([np.bincount(ij,minlength=n) for ij in pair]);q0=np.r_[occ[:,:d].sum(1),np.repeat([2,0],8)];read=np.r_[np.zeros(npair,int),np.tile(np.repeat([1,2],4),2)]
print('low band, omega, hidden frequencies, hopping, species/neutral dimensions',d,omega,Om.tolist(),tv,th.tolist(),nb,nb**2)
def lift(A):
 H=np.zeros((nb,nb))
 for j,num in enumerate(occ):
  for u,v in zip(*np.where(abs(A)>1e-15)):
   if num[v]==0:continue
   dest=num.copy();dest[v]-=1;coef=np.sqrt(num[v]*(dest[u]+1));dest[u]+=1;i=lookup[tuple(np.repeat(np.arange(n),dest))];H[i,j]+=A[u,v]*coef
 return H
# Local complex oscillator z=a/sqrt(omega), y=h/sqrt(Omega) in the
# retained one-sign RWA. Bare hopping from covariant r² stiffness.
hop=np.zeros((n,n));hop[:d,d:]=-tv*np.eye(d);hop[d:,:d]=-tv*np.eye(d)
H0=np.diag(np.r_[np.full(npair,2*omega),np.tile(Om,2)])+lift(hop)
for a in range(8):H0[npair+a,npair+8+a]=H0[npair+8+a,npair+a]=-th[a]
B=np.zeros((16,nb));
for j,num in enumerate(occ):
 i,k=pair[j]
 if i//d==k//d:
  site=i//d;B[8*site:8*(site+1),j]=T[:,i%d,k%d]/omega*(np.sqrt(2) if i==k else 2)
Vpair=B.T@B/4;Cubic=np.zeros_like(H0);Cubic[npair:,:]=-B/(2*np.sqrt(np.tile(Om,2))[:,None]);Cubic=Cubic+Cubic.T
assert np.max(abs(H0-H0.T))<1e-12 and np.max(abs(Cubic-Cubic.T))<1e-12
assert np.max(abs((q0[:,None]-q0[None,:])*(Vpair+Cubic)))<1e-12
one=eye(nb,format='csr');base=kron(csr_matrix(H0+Vpair+Cubic),one)+kron(one,csr_matrix(H0+Vpair+Cubic));flux=(q0[:,None]-q0[None,:]).ravel();El=diags(flux**2/2);Hbase=(base+El).tocsr()
# Every product basis state includes the unique integer electric flux e=q0+
# minus q0- on the open oriented edge, with zero boundary flux. Exact Gauss.
assert np.max(abs(flux-(q0[:,None]-q0[None,:]).ravel()))==0
z=Hbase.tocoo();assert np.max(abs(flux[z.row]-flux[z.col]))<=2
# Add shared static real neutral mediator, eliminating at its minimum.
# V=u²/4+mu v²/2-vu -> lambda u². Compare literal square vs normal order.
contact=csr_matrix(Hbase.shape);contraction=csr_matrix(Hbase.shape);rows=[]
for site in range(2):
 for a in range(8):
  A=np.zeros((n,n));A[site*d:(site+1)*d,site*d:(site+1)*d]=T[a]/omega
  D=csr_matrix(lift(A));W=(kron(D,one)+kron(one,D)).tocsr();lam=.25-1/(2*mu[a]);contact+=lam*(W@W)
  Z=csr_matrix(lift(A@A));contraction+=lam*(kron(Z,one)+kron(one,Z));rows.append(W)
assert np.max(abs((contact-contact.T).data),initial=0)<1e-11
z=contact.tocoo();assert np.max(abs((flux[z.row]-flux[z.col])*z.data),initial=0)<1e-11
print('portal Gram P3/P5 norms',np.linalg.norm(B[:4]),np.linalg.norm(B[4:8]),'neutral contact norm bound row sum',np.max(np.asarray(abs(contact).sum(axis=1))))
def pairvec(u,site=0):
 x=np.zeros(nb,complex)
 for j,(i,k) in enumerate(pair):
  if i//d==site and k//d==site:x[j]=u[i%d]*u[k%d]*(np.sqrt(2) if i!=k else 1)
 assert abs(np.linalg.norm(x)-1)<1e-12;return x
vD=pairvec(dark);assert np.linalg.norm(B@vD)<1e-12
def bright(a):
 _,v=eigh(B[a:a+4].T@B[a:a+4]);x=v[:,-1].astype(complex);assert np.linalg.norm(B@x)>1e-8;return x
v3=bright(0);v5=bright(4);h3=np.eye(nb)[npair];h5=np.eye(nb)[npair+4]
print('source-prepared pair norms B3/B5 for v3,v5',[[float(np.linalg.norm((B@v)[q:q+4])) for q in (0,4)] for v in (v3,v5)])
names=['dark-dark','bright3-bright3','bright5-bright5','dark-bright3','history3','history5','separated dark']
states=np.column_stack([np.kron(a,b) for a,b in [(vD,vD),(v3,v3),(v5,v5),(vD,v3),(h3,h3),(h5,h5),(vD,pairvec(dark,1))]])
assert np.max(abs(np.linalg.norm(states,axis=0)-1))<1e-12
f3=((read[:,None]==1).astype(float)+(read[None,:]==1).astype(float)).ravel()/2;f5=((read[:,None]==2).astype(float)+(read[None,:]==2).astype(float)).ravel()/2
def entropy(p):
 p=p[p>1e-15];return -np.dot(p,np.log(p))
def measure(psi):
 pr=abs(psi)**2;h3=f3@pr;h5=f5@pr;elec=(flux**2/2)@pr
 # Gauge-invariant electric-flux entropy (external representation labels),
 # and entanglement of the two species in this Gauss-fixed isometry.
 pflux=np.bincount(flux+2,weights=pr,minlength=5);sing=np.linalg.svd(psi.reshape(nb,nb),compute_uv=False);S=entropy(sing**2)
 return np.array([h3,h5,elec,entropy(pflux),S])
def evolve(H,label):
 H=H.tocsr();assert np.max(abs((H-H.T).data),initial=0)<1e-11
 energy=np.real(np.sum(states.conj()*(H@states),axis=0));psi=expm_multiply(-1j*H,states,start=0,stop=40,num=81,endpoint=True)
 norm=np.sum(abs(psi)**2,axis=1);err=np.max(abs(norm-1));assert err<1e-9
 en=np.array([np.real(np.sum(v.conj()*(H@v),axis=0)) for v in psi]);er=np.max(abs(en-energy));assert er<1e-8
 # Hidden population currents are exact commutators, all terms audited.
 flow=[];out=[]
 for v in psi:
  cur=2*np.imag(np.conj(v)*(H@v));flow.append(np.stack([f3@cur,f5@cur],axis=0));out.append(np.array([measure(v[:,j]) for j in range(v.shape[1])]))
 out=np.array(out);flow=np.array(flow);print(label,'max norm and energy error',err,er,'state energies',energy.tolist())
 for j,name in enumerate(names):
  v=out[:,j];print(label,name,'max P3/P5',v[:,:2].max(0).tolist(),'late means',v[-21:].mean(0).tolist(),'initial/final entropy',v[0,3:].tolist(),v[-1,3:].tolist(),'max species entropy',v[:,4].max())
  # Time discretization here only for observable integration, not evolution.
  ledger=np.trapezoid(flow[:,:,j],dx=.5,axis=0);print('sampled integrated population current',ledger.tolist(),'actual change',(v[-1,:2]-v[0,:2]).tolist())
 if label=='no neutral':assert np.max(out[:,0,:2])<1e-12 and np.max(out[:,-1,:2])<1e-12
 return H
H0c=evolve(Hbase,'no neutral');H1=evolve(Hbase+contact,'literal neutral square');H2=evolve(Hbase+contact-contraction,'normally ordered neutral square')

# Exact quantum microcanonical projector in a numerically isolated low shell.
# Largest interior gap among first 24 roots defines a diagnostic energy window
# from spectrum alone, not selected occupation. Two independent eigsh checks.
rng=np.random.default_rng(20261209)
def low(H,label):
 def diag(k):
  v,u=eigsh(H,k=k,which='SA',tol=1e-11,v0=rng.normal(size=H.shape[0]),ncv=max(2*k+1,80));i=np.argsort(v);v=v[i];u=u[:,i];assert np.max(np.linalg.norm(H@u-u*v,axis=0))<1e-8;return v,u
 v,u=diag(36);v2,u2=diag(56);assert np.max(abs(v[:24]-v2[:24]))<1e-8
 for idx in sorted(set([int(np.argmax(np.diff(v[:25])))+1,int(np.argmax(np.diff(v[4:25])))+5])):
  gap=v[idx]-v[idx-1];assert gap>1e-8
  U=u[:,:idx];U2=u2[:,:idx];assert np.linalg.norm(U@ (U.T@U2)-U2)<1e-5
  p=np.sum(abs(U)**2,axis=1)/idx;assert abs(p.sum()-1)<1e-10
  print(label,'isolated low energy shell',idx,'energy range/gap',v[0],v[idx-1],gap,'quantum microcanonical H3/H5/Elec',f3@p,f5@p,(flux**2/2)@p,'entropy log rank',np.log(idx))
  # Cesaro projector (numerical groups at 1e-8), retaining degenerate coherences.
  groups=[];start=0
  for j in range(1,idx):
   if v[j]-v[j-1]>1e-8:groups.append(slice(start,j));start=j
  groups.append(slice(start,idx));
  for j,name in enumerate(names):
   a=U.T@states[:,j];weight=np.vdot(a,a).real
   if weight<1e-12:continue
   a/=np.sqrt(weight);ps=np.zeros(nb**2);purity=0
   for sl in groups:
    y=U[:,sl]@a[sl];ps+=abs(y)**2;purity+=np.vdot(a[sl],a[sl]).real**2
   assert abs(ps.sum()-1)<1e-9
   pe=np.array([np.vdot(a[sl],a[sl]).real for sl in groups]);print(label,'projected preparation',name,'weight',weight,'Cesaro P3/P5',f3@ps,f5@ps,'dephased entropy',entropy(pe),'purity',purity)
low(H1,'literal neutral square');low(H2,'normally ordered neutral square')

# Distinct repair: retain a dynamical neutral mediator, not static minimizer.
# Real oscillator v=(b+b†)/sqrt(2 sqrt(mu)), local mass mu, no neutral hopping
# in this first test. Total neutral oscillator quanta truncated to <=1.
# The new neutral contact u²/4 is literal; no normal-order subtraction here.
Mmed=17;Isp=eye(nb**2,format='csr');Hc=Hbase.copy()
for W in rows:Hc+=W@W/4
Eosc=np.r_[0.,np.tile(np.sqrt(mu),2)];HD=kron(eye(Mmed,format='csr'),Hc)+kron(diags(Eosc),Isp)
for a,W in enumerate(rows,1):
 adj=np.zeros((Mmed,Mmed));adj[0,a]=adj[a,0]=-1/np.sqrt(2*Eosc[a]);HD+=kron(csr_matrix(adj),W)
HD=HD.tocsr();assert np.max(abs((HD-HD.T).data),initial=0)<1e-11
init=np.zeros((Mmed*nb**2,3),complex);init[:nb**2]=states[:,[0,1,5]];F3=np.tile(f3,Mmed);F5=np.tile(f5,Mmed)
def short(H,init,f3,f5):
 v=H@init;assert max(np.sqrt(f3)@abs(v),np.sqrt(f5)@abs(v))<1e-10
 vv=H@v;c=np.array([f3@abs(vv)**2,f5@abs(vv)**2])/4
 for t in (.02,.01):
  z=expm_multiply(-1j*t*H,init);m=np.array([f3@abs(z)**2,f5@abs(z)**2])/t**4;assert np.max(abs(m-c)/np.maximum(c,1e-20))<.01
  print('dark t^4 coefficient exact/sample',t,c.tolist(),m.tolist())
short(H1,states[:,0],f3,f5);short(HD,init[:,0],F3,F5)
psi=expm_multiply(-1j*HD,init,start=0,stop=20,num=41,endpoint=True);en0=np.real(np.sum(init.conj()*(HD@init),axis=0));norm=np.sum(abs(psi)**2,axis=1);assert np.max(abs(norm-1))<1e-9
en=np.array([np.real(np.sum(v.conj()*(HD@v),axis=0)) for v in psi]);assert np.max(abs(en-en0))<1e-8
print('dynamical neutral mediator dimension',HD.shape,'nnz',HD.nnz,'norm/energy residual',np.max(abs(norm-1)),np.max(abs(en-en0)))
for j,name in enumerate(['dark-dark','bright3-bright3','history5']):
 vals=[];ents=[]
 for z in psi[:,:,j]:
  rr=z.reshape(Mmed,nb**2);pp=np.sum(abs(rr)**2,axis=0);pmed=np.sum(abs(rr)**2,axis=1);vals.append([f3@pp,f5@pp,Eosc@pmed,(flux**2/2)@pp,1-pmed[0]])
  mat=rr.reshape(Mmed,nb,nb).transpose(1,0,2).reshape(nb,-1);ev=np.linalg.eigvalsh(mat@mat.conj().T);ents.append(entropy(ev))
 vals=np.array(vals);print('dynamic',name,'max H3/H5',vals[:,:2].max(0).tolist(),'late means H3/H5/med energy/electric/med excitation',vals[-11:].mean(0).tolist(),'max excluded-boundary excitation',vals[:,-1].max(),'species entropy start/end/max',ents[0],ents[-1],max(ents))
print('ALL FINAL ASSERTIONS PASSED; conditional Gauss quantum sector, not physical hidden selection')

```

```text
low band, omega, hidden frequencies, hopping, species/neutral dimensions 5 1.8263914440926259 [4.397238418263757, 4.397238418263757, 4.397238418263757, 4.397238418263757, 4.1636169020521985, 4.1636169020521985, 4.1636169020521985, 4.1636169020521985] 0.3656679709530568 [0.15188006425884784, 0.15188006425884784, 0.15188006425884784, 0.15188006425884784, 0.16040209011501438, 0.16040209011501438, 0.16040209011501438, 0.16040209011501438] 71 5041
portal Gram P3/P5 norms 0.06716345425243482 0.6240832820540416 neutral contact norm bound row sum 0.22793262635923647
source-prepared pair norms B3/B5 for v3,v5 [[0.040300702487240665, 0.19000633354467336], [0.02406557451511035, 0.31818848596643146]]
no neutral max norm and energy error 3.730349362740526e-14 3.8546943414985435e-13 state energies [7.3055657763705035, 7.324429053074514, 7.356477308609679, 7.3149974147225105, 8.794476836527513, 8.327233804104397, 9.305565776370507]
no neutral dark-dark max P3/P5 [1.258812280548636e-30, 1.674674816867554e-28] late means [1.0094147278550456e-30, 1.3693597815739913e-28, 0.2089840894919909, 0.8909153058605896, 0.7722840573815999] initial/final entropy [-6.661338147750941e-16, -8.881784197001256e-16] [0.7612276667357158, 0.9953055525760499] max species entropy 1.0108814192529427
sampled integrated population current [6.188110756400118e-31, 1.6733053982807658e-28] actual change [6.206086590102816e-31, 1.674674816867554e-28]
no neutral bright3-bright3 max P3/P5 [0.0011579129762503877, 0.10813253786783959] late means [0.0007348344859861062, 0.09500528598137348, 0.23792212541118496, 0.9776790163976963, 1.099309005949596] initial/final entropy [2.2204460492503126e-16, 1.110223024625156e-15] [0.9215375254305451, 1.2005035892823088] max species entropy 1.2206609235566803
sampled integrated population current [0.0006021821652270548, 0.08264149689417527] actual change [0.0006041723170862008, 0.08280796534555106]
no neutral bright5-bright5 max P3/P5 [0.0004536012635032032, 0.2296140679745049] late means [0.0003980670068914077, 0.1453079289999876, 0.22664836120903187, 0.9486012822271402, 1.0420987221963236] initial/final entropy [7.771561172376093e-16, 2.2204460492503126e-16] [0.9355670920530802, 0.9468917165665263] max species entropy 1.2211540164232506
sampled integrated population current [0.0004093044780198612, 0.10878700907547326] actual change [0.00040953584092040486, 0.10913527625699186]
no neutral dark-bright3 max P3/P5 [0.000572514464884619, 0.06450563923293803] late means [0.0002554306003167588, 0.05954621861818105, 0.22987351490786073, 0.9551185028779098, 0.8891310061080294] initial/final entropy [-0.0, 2.2204460492503126e-16] [0.8687084574659386, 1.0345268830262107] max species entropy 1.0345268830262107
sampled integrated population current [8.238876371212002e-05, 0.05351483869400898] actual change [8.292042429960118e-05, 0.05360984311824313]
no neutral history3 max P3/P5 [1.0, 8.894667988552613e-05] late means [0.9826008172332162, 6.619208637772135e-05, 0.054737180524585725, 0.2258753964142135, 0.6586926153448223] initial/final entropy [-0.0, -0.0] [0.2882277757314504, 0.6444466481987534] max species entropy 0.6937539798030735
sampled integrated population current [-0.021519469516527615, 8.898336923005981e-05] actual change [-0.02152328927509839, 8.894667988552613e-05]
no neutral history5 max P3/P5 [6.407224786882066e-05, 1.0] late means [5.1362686368951936e-05, 0.8262490444878694, 0.14869917108918185, 0.696102721442591, 0.8479299390296637] initial/final entropy [-0.0, -0.0] [0.7185861067920999, 0.7731666690117128] max species entropy 0.9886789712155134
sampled integrated population current [6.40444063182204e-05, -0.21372306125328158] actual change [6.407224786882066e-05, -0.21389800737991937]
no neutral separated dark max P3/P5 [1.1672193005890238e-30, 6.331216376622851e-29] late means [7.372848204803383e-31, 4.825089204842852e-29, 1.466764174831222, 1.2238789834847401, 0.608363013720183] initial/final entropy [-6.661338147750941e-16, -4.440892098500627e-16] [1.1457684793998322, 0.6940975286884352] max species entropy 0.8357873799687991
sampled integrated population current [7.238062761949613e-31, 6.306874566243109e-29] actual change [7.294168790820962e-31, 6.331216376622851e-29]
literal neutral square max norm and energy error 4.440892098500626e-14 4.3165471197426086e-13 state energies [7.384376996921366, 7.387750626980468, 7.3956895770411055, 7.3489853077467835, 8.794476836527513, 8.327233804104397, 9.35587758812751]
literal neutral square dark-dark max P3/P5 [9.948552570649356e-06, 0.008718384714717996] late means [6.820084071161571e-06, 0.006083557582144993, 0.2159105944000443, 0.9082427208974474, 1.2226761222887885] initial/final entropy [-6.661338147750941e-16, -8.881784197001256e-16] [0.905118897687744, 1.5913776229898553] max species entropy 1.5913776229898553
sampled integrated population current [9.888183692435473e-06, 0.008708065883703844] actual change [9.895602784792706e-06, 0.008718384714717996]
literal neutral square bright3-bright3 max P3/P5 [0.001406700799021965, 0.13667993861836536] late means [0.0008625686284521093, 0.1303314087241833, 0.26110320659522235, 1.0234007612930724, 1.9737499509992702] initial/final entropy [2.2204460492503126e-16, 1.110223024625156e-15] [1.0451075667942107, 2.109855306382545] max species entropy 2.1526238237350808
sampled integrated population current [0.0008337472460935608, 0.13121480087567058] actual change [0.0008377836121857837, 0.13147599902748539]
literal neutral square bright5-bright5 max P3/P5 [0.0005133326020399778, 0.22705859634510284] late means [0.00041906010901159756, 0.12699093505070227, 0.2347683155664065, 0.9659749037138463, 1.5326151316186678] initial/final entropy [7.771561172376093e-16, 2.2204460492503126e-16] [0.9187601373569912, 1.4591379906818926] max species entropy 1.682346229719988
sampled integrated population current [0.0003812090060739346, 0.1003211046353347] actual change [0.0003814532461479178, 0.1007163458401237]
literal neutral square dark-bright3 max P3/P5 [0.0006160449027848873, 0.07591730871274105] late means [0.0002766698572185759, 0.07317355637636927, 0.2351299794045587, 0.965702149336804, 1.5562988684146728] initial/final entropy [-0.0, 2.2204460492503126e-16] [0.886843115520328, 1.7861756691807416] max species entropy 1.7861756691807416
sampled integrated population current [0.00013876832822249204, 0.07530655667653065] actual change [0.00013975778238602813, 0.0754163667627614]
literal neutral square history3 max P3/P5 [1.0, 8.732482729571322e-05] late means [0.980536823918713, 6.413386488221015e-05, 0.05639210179784981, 0.23852619189161073, 0.6596027401972473] initial/final entropy [-0.0, -0.0] [0.3060546252989692, 0.6452448168548004] max species entropy 0.6946887509310286
sampled integrated population current [-0.024751084275409528, 8.736659432276748e-05] actual change [-0.024755066795653202, 8.732482729571322e-05]
literal neutral square history5 max P3/P5 [7.946804620909779e-05, 1.0] late means [5.8775884708891906e-05, 0.835818804037275, 0.14892676638627028, 0.6933248233184155, 0.8732769898039999] initial/final entropy [-0.0, -0.0] [0.7274467055812366, 0.8044479235107799] max species entropy 0.9693693001779231
sampled integrated population current [7.945785312670571e-05, -0.20809717497472657] actual change [7.946804620909779e-05, -0.20827004559708706]
literal neutral square separated dark max P3/P5 [1.612286335755498e-06, 0.0009419502209530808] late means [1.307330771320537e-06, 0.00068920913127091, 1.4647298126754822, 1.2339326186074175, 0.6867456003083132] initial/final entropy [-6.661338147750941e-16, -4.440892098500627e-16] [1.1279409628339179, 0.768603166021679] max species entropy 0.8427383951794817
sampled integrated population current [1.6120440974781958e-06, 0.0009420563400379012] actual change [1.612286335755498e-06, 0.0009419502209530808]
normally ordered neutral square max norm and energy error 4.529709940470639e-14 4.0323300254385686e-13 state energies [7.348314889561285, 7.354324587677108, 7.360567461023287, 7.314241234415062, 8.794476836527513, 8.327233804104397, 9.319815480767433]
normally ordered neutral square dark-dark max P3/P5 [8.646879014346e-06, 0.008229223390102701] late means [6.060024042175215e-06, 0.0057877396221481985, 0.21562649004091128, 0.9074456627440766, 1.2246873750162934] initial/final entropy [-6.661338147750941e-16, -8.881784197001256e-16] [0.9034718694791033, 1.5951144355487958] max species entropy 1.5951144355487958
sampled integrated population current [8.427907832690432e-06, 0.008219133631192971] actual change [8.43248446822684e-06, 0.008229223390102701]
normally ordered neutral square bright3-bright3 max P3/P5 [0.0012811325871687844, 0.13384156439915426] late means [0.0007771257415330775, 0.12780695504400677, 0.2535761430600069, 1.0092134572805633, 1.9842232088035192] initial/final entropy [2.2204460492503126e-16, 1.110223024625156e-15] [1.0274724058491052, 2.1526728263759156] max species entropy 2.1714406353364293
sampled integrated population current [0.0007218756859434847, 0.12487175662934288] actual change [0.0007249766943496588, 0.12510254915407426]
normally ordered neutral square bright5-bright5 max P3/P5 [0.0004444932549992893, 0.22158278705877457] late means [0.00039132921219641424, 0.13073622926782538, 0.2261775286214282, 0.9492139801424587, 1.5845057403119962] initial/final entropy [7.771561172376093e-16, 2.2204460492503126e-16] [0.9178372113111037, 1.5871376816504639] max species entropy 1.7746678795718867
sampled integrated population current [0.00041805240650690217, 0.09849020933277201] actual change [0.00041830761375191055, 0.09881514651679915]
normally ordered neutral square dark-bright3 max P3/P5 [0.0005540810057894529, 0.06790072829092356] late means [0.00022966070499408914, 0.06481758871057046, 0.22829936236461126, 0.9503243019744833, 1.5613274581119885] initial/final entropy [-0.0, 2.2204460492503126e-16] [0.865513100592246, 1.8017613299938275] max species entropy 1.8017613299938275
sampled integrated population current [9.14933015760637e-05, 0.06153586159612056] actual change [9.21833316859793e-05, 0.06162359858991568]
normally ordered neutral square history3 max P3/P5 [1.0, 8.800775118606139e-05] late means [0.9823454214729308, 6.567495009083989e-05, 0.054910871494784456, 0.22723243105276564, 0.6587767420454329] initial/final entropy [-0.0, -0.0] [0.2899975962253973, 0.6445346197409636] max species entropy 0.6938391794073986
sampled integrated population current [-0.02189680405908322, 8.804326462958293e-05] actual change [-0.021900642782562096, 8.800775118606139e-05]
normally ordered neutral square history5 max P3/P5 [6.588961396522997e-05, 1.0] late means [5.269327695725251e-05, 0.8265313676557543, 0.1490048859333298, 0.6957552937548941, 0.8969617559275618] initial/final entropy [-0.0, -0.0] [0.7150055162228387, 0.8438330913005975] max species entropy 1.0086250934348884
sampled integrated population current [6.585769297287804e-05, -0.2107249820847643] actual change [6.588961396522997e-05, -0.21089770481574222]
normally ordered neutral square separated dark max P3/P5 [1.5030525579962027e-06, 0.0010698295097364312] late means [1.0903788851548621e-06, 0.0007639420672735697, 1.4646807909063515, 1.2339827896762003, 0.6866555537309623] initial/final entropy [-6.661338147750941e-16, -4.440892098500627e-16] [1.127940223686563, 0.7682066666662846] max species entropy 0.842743567561656
sampled integrated population current [1.5029174049122175e-06, 0.0010698623159899063] actual change [1.5030525579962027e-06, 0.0010698295097364312]
literal neutral square isolated low energy shell 1 energy range/gap 6.211192286919095 6.211192286919095 0.002756013784622091 quantum microcanonical H3/H5/Elec 3.3423321717742987e-06 2.0217168772628757e-07 0.25833337995079203 entropy log rank 0.0
literal neutral square projected preparation bright3-bright3 weight 1.97753262301135e-06 Cesaro P3/P5 3.3423321717742987e-06 2.0217168772628757e-07 dephased entropy -0.0 purity 1.0
literal neutral square projected preparation bright5-bright5 weight 6.329495280171431e-07 Cesaro P3/P5 3.3423321717742987e-06 2.0217168772628757e-07 dephased entropy -0.0 purity 1.0
literal neutral square projected preparation history3 weight 7.998388338631479e-12 Cesaro P3/P5 3.3423321717742987e-06 2.0217168772628757e-07 dephased entropy -0.0 purity 1.0
literal neutral square projected preparation history5 weight 3.761897247482992e-11 Cesaro P3/P5 3.3423321717742987e-06 2.0217168772628757e-07 dephased entropy -0.0 purity 1.0
literal neutral square isolated low energy shell 24 energy range/gap 6.211192286919095 6.2166452723286865 0.0010468626173683049 quantum microcanonical H3/H5/Elec 3.3559831894696235e-06 9.108794499004716e-05 0.2585033429971239 entropy log rank 3.1780538303479458
literal neutral square projected preparation dark-dark weight 0.00012228592466931822 Cesaro P3/P5 3.951318111148584e-06 0.0002125312329035784 dephased entropy 0.2561407888226947 purity 0.8681335157251222
literal neutral square projected preparation bright3-bright3 weight 0.00015422418378455773 Cesaro P3/P5 1.3402907424005087e-06 0.00010277957420319496 dephased entropy 0.06860165329448081 purity 0.9746839211274656
literal neutral square projected preparation bright5-bright5 weight 1.8114923754890722e-05 Cesaro P3/P5 1.3851477182199564e-06 0.00010048126408995356 dephased entropy 0.15151800048685934 purity 0.9325601600771707
literal neutral square projected preparation dark-bright3 weight 0.006170636641179734 Cesaro P3/P5 3.253041452780994e-06 0.0001835373569205031 dephased entropy 0.7726574243345503 purity 0.529709825348431
literal neutral square projected preparation history3 weight 2.214259478161872e-11 Cesaro P3/P5 3.571300805320791e-06 0.00010960014563991208 dephased entropy 1.4933517091667068 purity 0.2572220366794174
literal neutral square projected preparation history5 weight 5.708060039542199e-08 Cesaro P3/P5 2.4731848553040362e-06 0.00013210786835387368 dephased entropy 0.8707516617290327 purity 0.4747498067094178
literal neutral square projected preparation separated dark weight 1.547544591609694e-05 Cesaro P3/P5 3.9303816996451065e-06 0.00021184245527592808 dephased entropy 0.27563203221053567 purity 0.8549536427369364
normally ordered neutral square isolated low energy shell 1 energy range/gap 6.176728576498834 6.176728576498834 0.0028457622063067234 quantum microcanonical H3/H5/Elec 3.1421073643027376e-06 1.0847290696777533e-07 0.2583312495260884 entropy log rank 0.0
normally ordered neutral square projected preparation bright3-bright3 weight 1.7423878870151261e-06 Cesaro P3/P5 3.1421073643027376e-06 1.0847290696777533e-07 dephased entropy -0.0 purity 1.0
normally ordered neutral square projected preparation bright5-bright5 weight 6.422669976995767e-07 Cesaro P3/P5 3.1421073643027363e-06 1.084729069677753e-07 dephased entropy 2.2204460492503126e-16 purity 0.9999999999999996
normally ordered neutral square projected preparation history3 weight 7.268526679125793e-12 Cesaro P3/P5 3.1421073643027376e-06 1.0847290696777533e-07 dephased entropy -0.0 purity 1.0
normally ordered neutral square projected preparation history5 weight 3.398076647110443e-11 Cesaro P3/P5 3.1421073643027376e-06 1.0847290696777533e-07 dephased entropy -0.0 purity 1.0
normally ordered neutral square isolated low energy shell 24 energy range/gap 6.176728576498834 6.1820199883849805 0.0013578218564367361 quantum microcanonical H3/H5/Elec 3.2379193568993866e-06 8.808529621270848e-05 0.25850188103420946 entropy log rank 3.1780538303479458
normally ordered neutral square projected preparation dark-dark weight 0.00014268756832844034 Cesaro P3/P5 2.4404910269622057e-06 0.0002220002105992092 dephased entropy 0.08128570948204819 purity 0.968863267915971
normally ordered neutral square projected preparation bright3-bright3 weight 0.00010796678213212078 Cesaro P3/P5 1.2327780139920057e-06 9.683596761114882e-05 dephased entropy 0.08260256052152418 purity 0.9682445123329224
normally ordered neutral square projected preparation bright5-bright5 weight 1.2443845473401365e-05 Cesaro P3/P5 1.3016225758480272e-06 9.334827074457304e-05 dephased entropy 0.2032381662542984 purity 0.9021013997857565
normally ordered neutral square projected preparation dark-bright3 weight 0.00636291524294561 Cesaro P3/P5 2.7912167966716184e-06 0.0001487145883180729 dephased entropy 0.7429945567871793 purity 0.5262657105103596
normally ordered neutral square projected preparation history3 weight 2.0644087354660273e-11 Cesaro P3/P5 3.1958863761360334e-06 9.633293656740425e-05 dephased entropy 1.5483049979457613 purity 0.2402520345032402
normally ordered neutral square projected preparation history5 weight 5.4352757969207e-08 Cesaro P3/P5 3.2534504861683343e-06 0.00011639990401871012 dephased entropy 0.7095412269833317 purity 0.5419915663763223
normally ordered neutral square projected preparation separated dark weight 1.8072410147281317e-05 Cesaro P3/P5 2.4385939903528145e-06 0.00022233788192323333 dephased entropy 0.0679051479672252 purity 0.9749959922046845
dark t^4 coefficient exact/sample 0.02 [5.209151721439516e-10, 7.643058742584718e-08] [5.208039422660338e-10, 7.642591380148862e-08]
dark t^4 coefficient exact/sample 0.01 [5.209151721439516e-10, 7.643058742584718e-08] [5.208684342814826e-10, 7.642943950101307e-08]
dark t^4 coefficient exact/sample 0.02 [2.1708024727040062e-08, 3.1850811235039546e-06] [2.1695639240626654e-08, 3.18368096499797e-06]
dark t^4 coefficient exact/sample 0.01 [2.1708024727040062e-08, 3.1850811235039546e-06] [2.1704344644048633e-08, 3.1847307299357852e-06]
dynamical neutral mediator dimension (85697, 85697) nnz 5420481 norm/energy residual 1.4954704141700859e-13 2.652100761224574e-12
dynamic dark-dark max H3/H5 [2.076427649535835e-06, 0.0011842066683858522] late means H3/H5/med energy/electric/med excitation [1.8614490840068373e-06, 0.000844653268741901, 0.021985345374719387, 0.19336378403590337, 0.005495751783056835] max excluded-boundary excitation 0.009071204403373834 species entropy start/end/max 1.1102230246251564e-16 1.0167944330960768 1.0703991405642288
dynamic bright3-bright3 max H3/H5 [0.0014023072592337937, 0.10740935118231967] late means H3/H5/med energy/electric/med excitation [0.0010947071357376116, 0.09703251603533992, 0.01660724754007105, 0.23413276663146892, 0.004146967494245076] max excluded-boundary excitation 0.007270044113692031 species entropy start/end/max 8.881784197001248e-16 1.4000910052605329 1.4000910052605329
dynamic history5 max H3/H5 [4.113638446381752e-05, 1.0] late means H3/H5/med energy/electric/med excitation [3.527802760716129e-05, 0.8434259368123567, 0.0008356482136479632, 0.14360922585545732, 0.00020875536412066277] max excluded-boundary excitation 0.00021525829795676632 species entropy start/end/max -0.0 0.9281871375552182 0.9281871375552182
ALL FINAL ASSERTIONS PASSED; conditional Gauss quantum sector, not physical hidden selection

```
