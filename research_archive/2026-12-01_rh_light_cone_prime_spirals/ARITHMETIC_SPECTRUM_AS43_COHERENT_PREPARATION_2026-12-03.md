# AS43 — coherent preparation, two-path parity and loss (2026-12-03)

Preflight: AGENTS 8db0201d, continuity 61459cfd, state ea4e4f49, research log 2d220dbe, protocol ca67d897, BOARD M38 b0acfa73, OBLIGATIONS ddeea0ea, AS main record e3034a7c (headings and relevant excerpts), full AS42 commit 93ad77a. M38 retains AS41 dynamic preparation/loss assignment. AS42 establishes a classical activation barrier; this is coherent unitary transport rather than another bath or static spectroscopy sweep. AS15 path interference, AS23 dark escape channels, AS35 fragmentation and AS36 dipole conservation are relevant but do not supply this specific interacting four-site preparation test. Older chats/auxiliary records not exhaustively recovered. Literature: Danieli et al., https://doi.org/10.1103/PhysRevB.104.085132 (2021), establishes local parity and pair transport in interacting flat-band lattices; no novelty claim for Aharonov-Bohm caging.

Hypothesis: coherent two-arm transfer may bypass the classical thermal activation picture but interference can select allowed transfers independently of energy. Four-site diamond, endpoint sites A=1,B=3, arms 0,2. N=12, full fixed-number basis dimension 455. Onsite energy as AS42, e(n)=-u n(n-1)/2+n(n-1)(n-2)/6, u=3. H/W=diagonal onsite energy plus boson hopping -J times four bond amplitudes, B->arm2 phase exp(i Phi), other phases zero. Dimensionless J=t_hop/W and tau=W t_phys/hbar. Initial i=(0,5,0,7), target f=(0,6,0,6), pair-transfer g=(0,7,0,5). Bias v_A-v_B=0 or 2, latter exactly compensates the zero-hopping energy difference -2W; this externally supplied resonance is not dynamically selected and dressed states can be detuned. Phi, symmetric geometry, coupling and bias investigator chosen; no primes or zeta input.

Exact: at Phi=pi, equal arm onsite functions/potentials and matching A-arm and B-arm bonds (magnitudes a,b), Q swaps arms and changes b_B -> -b_B, Q²=I and [Q,H]=0. In empty-arm Fock states Q eigenvalue (-1)^n_B. Thus i->f identically forbidden for all time, including when the onsite energy detuning vanishes. This does not forbid intermediate arm population or all odd transfers if arms are not empty. i->g symmetry-allowed but not guaranteed fast. For any flux, (H²)_{fi}/W²=sqrt(42) J²(g_A0 g_B0+g_A2 g_B2 exp(i Phi)). Therefore for equal arms P_f(tau)=42 J^4 a² b² cos²(Phi/2) tau^4+O(tau^5) in the short-time limit; exactly zero at pi, not merely higher order. At pi, centered h=H/W-E_i/W, (h^k)_{gi}=0 for k<=4. Four pure hops cancel as the one-particle paths cancel; for k=5 the only possibly nonzero term inserts the nonlinear excess U_arm=e(2)-2e(1)+e(0) at the intermediate state with two particles in the same arm. All terms with endpoint-only diagonal factors or additive arm energies cancel by independent arm-choice signs. Two same-arm paths each have boson factor 2 sqrt(7*6*6*7)=84 and sign +. Thus (h^5)_{gi}=168 J^4 a² b² U_arm, giving P_g(tau)=(168 J^4 a² b² U_arm/120)^2 tau^10+O(tau^11). U_arm=-3 in native case; generic power controls have U_arm=-8/3. U_arm=0 removes this leading term without guaranteeing all higher-order pair transfer absent. A perturbation V breaking parity gives amplitude bound |<f|U(H+V,tau)|i>|<=tau ||V/W|| by Duhamel; not a tight asymptotic estimate. No universal arithmetic distinction: parity is modulo two and flux supplied.

Loss: before first three-body loss, unnormalized no-jump state solves dpsi/dtau=(-i h-gamma L/2)psi with L=sum C(n_j,3), gamma=physical loss rate*hbar/W. Survival S=||psi||², -dS/dtau=gamma <psi|L|psi>, exact. Q commutes with L, so same zero target amplitude before loss. This is joint probability of no loss and specified occupation at readout, NOT first passage, NOT unconditional postloss probability. Bath omitted here; energy conserved only for closed unitary model, norm decreases with loss. No assumption of energetically downhill coherent dynamics.

Executed local Python NumPy/SciPy /tmp/as43.py, OPENBLAS_NUM_THREADS=1. 41 full 455-state Hamiltonian eigensolves (including reference repeat), 241 time samples each, 3 independent sparse endpoint propagations, 4 loss cases each sampled on 241 and 481 time grids. 18 uniform flux/J/bias cases, 6 power-law controls, 12 random symmetric/broken controls, one U_arm=0 control, one reference and 3 flux-offset cases. Max two-hop moment residual 2.22e-16, Q commutator entry 5.68e-14, norm drift 9.10e-15, directly evaluated energy drift 5.97e-13 W, forbidden probability 1.47e-28, pair moment residual 8.60e-15, independent endpoint discrepancy 3.34e-13. Initial exploratory script used t=.001 for short-time diagnostic with residual .00892; refined to t=.00001, residual 8.92e-5, not interval-certified. Final execution exit 0. Survival quadrature discrepancy <=6.35e-9; grid endpoint/subsample agreement displayed zero (same expm algorithm, not independent solver tolerance check).

At J=.16,bias=2, Phi=0,pi/2,pi maximum sampled target probability .96104526,.92546870,1.47e-28. With bias=0, Phi=0,pi target .01127150,1.14e-29 and pair .00491863,.00282678. With flux offsets .001,.01,.05 from pi and bias=2, target maxima 9.35460e-7,9.35422e-5,.00233624 respectively, consistent with quadratic leakage at finite window (not proof of long-time scaling). Power controls at pi have pair maxima 4.47426e-7,1.41541e-9,3.62245e-14, though identical leading local U_arm; U_arm=0 control has pair maximum 4.33756e-12. Random symmetric arms retain exact target zero; broken arms do not. At gamma=.001 and bias=2, joint target maxima .45990712 (zero flux) and 2.08e-32 (pi); survival at tau=24 .36881950,.34811968. At gamma=.01 target maxima .02154002 and 5.23e-34, survival 6.1171e-5 and 6.2001e-5. Compare time-window maxima only; no exact peak finding. No arithmetic-specific spectrum, independently selected flux, or RH physical law emerged.

Physical protocol: calibrate hopping, flux, onsite two-/three-particle energies and endpoint bias independently, prepare opposite 5/7 clusters, measure number-resolved empty-arm final occupations at controlled intervals and monitor losses. Compare pi with zero flux and deliberately unequal arms, check early single/pair probabilities vs independently calibrated J and U_arm. The idealized single-band Bose-Hubbard model may fail at high occupancy; dephasing, multi-band processes, extra edges, uncertain flux, finite readout resolution and unmonitored loss can destroy the parity prediction. No lab, continuum limit, CI or independent peer audit. This is a scoped application of established interference physics, not evidence of a new law.

## Reproduction (executed final script, comment typo about short time corrected)
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(431203)
N=12
st=np.array([(a,b,c,N-a-b-c) for a in range(N+1) for b in range(N-a+1) for c in range(N-a-b+1)])
idx={tuple(n):i for i,n in enumerate(st)};D=len(st)
i=idx[(0,5,0,7)]; f=idx[(0,6,0,6)]; pair=idx[(0,7,0,5)]
perm=np.array([idx[(c,b,a,d)] for a,b,c,d in st]);sgn=(-1.)**st[:,3]
P=np.zeros((D,D));P[perm,np.arange(D)]=sgn
loss=np.sum(st*(st-1)*(st-2)/6,axis=1)
def make(phi,J=.16,profile=(1,1,1,1),bias=0,p=3.,arms=(0,0),u=3.):
    n=np.arange(N+1,dtype=float)
    e=-u*n*(n-1)/2+(n*(n-1)*(n-2)/6 if p==3 else n*np.maximum(n-1,0)**(p-1)/6)
    E=e[st].sum(1)+st@np.array([arms[0],bias/2,arms[1],-bias/2])
    H=np.diag(E).astype(complex)
    for (a,b),g,phase in zip([(0,1),(2,1),(0,3),(2,3)],profile,[0,0,0,phi]):
        for h,v in enumerate(st):
            if not v[b]:continue
            w=v.copy();w[b]-=1;w[a]+=1;k=idx[tuple(w)]
            z=-J*g*np.exp(1j*phase)*np.sqrt(v[b]*(v[a]+1));H[k,h]+=z;H[h,k]+=z.conjugate()
    return H,E
err=np.zeros(8); rows=[]; ts=np.linspace(0,24,241)
def run(label,phi,J=.16,profile=(1,1,1,1),bias=0,p=3.,arms=(0,0),u=3.,dynamics=True):
    H,E=make(phi,J,profile,bias,p,arms,u);h=H-E[i]*np.eye(D);v=np.eye(D)[:,i].astype(complex)
    m=[]
    for k in range(1,7):v=h@v;m.append((v[f],v[pair]))
    pred=np.sqrt(42)*J**2*(profile[0]*profile[2]+profile[1]*profile[3]*np.exp(1j*phi))
    err[0]=max(err[0],abs(m[1][0]-pred));assert abs(m[1][0]-pred)<1e-12
    sym=abs(phi-np.pi)<1e-12 and profile[0]==profile[1] and profile[2]==profile[3] and arms[0]==arms[1]
    if sym:
        Uarm=-u+(0 if p==3 else 1/3)
        pairpred=168*J**4*(profile[0]*profile[2])**2*Uarm
        err[6]=max(err[6],abs(m[4][1]-pairpred));assert abs(m[4][1]-pairpred)<1e-10 and max(abs(x[1]) for x in m[:4])<1e-10
        er=np.max(abs(H[perm,:][:,perm]*sgn[:,None]*sgn[None,:]-H));err[1]=max(err[1],er);assert er<1e-12
    z,U=eigh(h,driver='evd'); a=U[i,:].conj();psi=U@(a[:,None]*np.exp(-1j*z[:,None]*ts));prob=abs(psi)**2
    en=np.sum(psi.conj()*(H@psi),axis=0).real
    err[2]=max(err[2],max(abs(prob.sum(0)-1)));err[3]=max(err[3],max(abs(en-E[i])));assert max(abs(prob.sum(0)-1))<1e-11
    if sym:err[4]=max(err[4],prob[f].max());assert prob[f].max()<1e-20
    t=.00001;short=U@(a*np.expm1(-1j*z*t));short+=np.eye(D)[:,i];err[5]=max(err[5],abs(short[f]/t**2+pred/2))
    assert err[5]<.0002
    if label in ('boundref','free_arm') or (label=='uniform' and J==.16 and bias==2 and phi==0):
        direct=expm_multiply(-1j*csr_matrix(h)*ts[-1],np.eye(D)[:,i]);err[7]=max(err[7],max(abs(direct-psi[:,-1])));assert err[7]<1e-10
    row=dict(label=label,phi=phi,J=J,bias=bias,p=p,one=float(prob[f].max()),pair=float(prob[pair].max()),moment2=float(abs(m[1][0])),pairmom=[float(abs(x[1])) for x in m],onefinal=float(prob[f,-1]));rows.append(row);print(row,flush=True)
    return H,E,prob
for bias in (0,2):
 for J in (.08,.16,.24):
  for phi in (0,np.pi/2,np.pi):run('uniform',phi,J,bias=bias)
for p in (2.5,3.5,4.):
 for phi in (0,np.pi):run('power',phi,p=p)
for j in range(6):
 a,b=rng.uniform(.7,1.3,2);d=rng.uniform(-.5,.5);prof=(a,a,b,b)
 run('symrandom',np.pi,profile=prof,arms=(d,d))
 run('brokenrandom',np.pi,profile=tuple(rng.uniform(.7,1.3,4)),arms=tuple(rng.uniform(-.5,.5,2)))
run('free_arm',np.pi,u=0.)
H0,_,_=run('boundref',np.pi,bias=2)
for eps in (.001,.01,.05):
 H,E,pr=run('fluxerror',np.pi+eps,bias=2)
 dv=np.linalg.norm(H-H0,2);assert np.all(np.sqrt(pr[f])<=ts*dv+1e-12)
for phi in (0,np.pi):
 H,E=make(phi,bias=2);M=-1j*csr_matrix(H-E[i]*np.eye(D));psi0=np.eye(D)[:,i].astype(complex)
 for gamma in (.001,.01):
  A=M-diags(gamma*loss/2); y=expm_multiply(A,psi0,start=0,stop=24,num=241);p=abs(y)**2;s=p.sum(1)
  assert max(np.diff(s))<1e-12 and s.min()>0
  y2=expm_multiply(A,psi0,start=0,stop=24,num=481);p2=abs(y2)**2;s2=p2.sum(1);r=gamma*(p2@loss)
  from scipy.integrate import simpson
  bal=abs(1-s2[-1]-simpson(r,x=np.linspace(0,24,481)));ref=max(abs(s-s2[::2]));assert bal<1e-7 and ref<1e-10
  if phi==np.pi:assert max(p2[:,f])<1e-22
  print('loss',phi,gamma,'survival',s2[-1],'target joint max',max(p2[:,f]),'pair joint max',max(p2[:,pair]),'balance',bal,'ref',ref,flush=True)
print('SUMMARY',len(rows),err,flush=True)
~~~

Manager handoff / RESUME HERE: AS43 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped parity, short-time moments and survival balance. Retire this material selection model as sufficient autonomous arithmetic selector; AS41 static, AS42 kinetic, AS43 coherent preparation complete a narrow family, not broad RH falsification. No further cluster or flux sweeps. Request distinct manager assignment for independent physical mechanism. P1/G1 OPEN. Auxiliary note preserves all existing files; manager audit requested. Schedules/protected files unchanged. No discovery notification warranted.
