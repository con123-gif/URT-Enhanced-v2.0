"""
NOV7 stimulated multi-pair coherent collision cell and resonance gap
20261209T075438Z. CONDITIONAL CONSTRUCTION; local execution; manager reproduction requested.
No physical gate promotion, RH work, measured inputs, fitted coefficients or target population.

PROVENANCE: AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE
dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd read. All seven named Dec8 archives
materialized and principal reports checked; Library title search returned no matches.
Prior 145418Z finite-energy collision, 004929Z recoil, 034756Z MB, 045320Z elastic,
055531Z polarization and 065554Z coherent scattering checkpoints inspected.
Manager 011350Z README read (collective sideband pencil); sibling recent commit
subjects inspected but latest individual reports not recovered. Full historical
reconciliation and fresh CI incomplete. Original NOV7:
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 hash verified from original-action
archive. Only geometry prefix executed, target-dependent lines excluded.

CONSTRUCTION
Assume external canonical Lorentzian time, native clock internal, positive charge
RWA and 3D continuum dispersion; replace inserted P5 relative gain by common unit
gain and omit target-dependent entropy term. Not derived original physical kinetics.
Keep two lowest active full vertex eigenspaces (5+3 polarizations), all eight hidden
polarizations. T(a,i,j)=sum_f Q(f,a)(C Plinear U)(f,i)(C Plinear U)(f,j).
Atom clock m minimizes native gradient, m=9; parent k=2m mod24.
A_i=lambda_i+2r²(1-cos(theta-2pi m/N)), M_s²=mu_s+2r²(1-cos(2theta-2pi k/N)),
mu=(18,16). Invariant mixed-daughter phase space momentum q =
sqrt(Kallen(M3²,A_low,A_next))/(2M3). Choose periodic cubic box side 2pi/q;
Galerkin restrict atoms to +/-q along one axis and hidden to 0,+/-2q.
Resonance-prepared diagnostic box, not a naturally selected volume or full
continuum integral. Other momentum/clock/branch channels and antiparticles
omitted. All three retained total pair momenta included.

Canonical complex fields z=sqrt(2)phi, y=sqrt(2)chi yield contact
|P_h(R phi)^2|² and cubic -sqrt(2)(chi† P_h(R phi)^2+h.c.).
With mode normalization 1/sqrt(2 omega V N), define
B_(K,a)=sum_{i,j:p_i+p_j=K} T(a,i,j) a_i a_j/(2 sqrt(omega_i omega_j V N)),
L_(K,a)=b_(K,a)/sqrt(Omega_(K,a)).
Ordered pairs; annihilation amplitude sqrt(n_i(n_j-delta_ij)).
H=H0+sum B†B-sum(L†B+B†L)=H0-sum L†L+sum(B-L)†(B-L).
Positive since all Omega>1. Exact conservation of Q=N_v+2N_h, momentum,
full interacting energy. Charge4 zero total momentum: 1296 four-atom,
1088 two-atom one-parent,100 two-parent states. All 2484 states retained.
Q2 72 states control. Signed coherent rate d<n_s>/dt=-2 Im sum_{a in s,K}<L†B>;
not autonomous population-only rate. All-atom initial curvature 2 sum
||L†B psi||² by sector. Includes bosonic enhancement and same-momentum
pairs. Reservoir energy, contact, coherence and hidden energy tracked;
covariance direct from Fock probabilities. No Markov approximation.

RESULT AND SCOPE
Three unequal initial preparations at Q4, same energy expectation E=2M3
(rest P3 pair, P5 rest/moving superposition, low/high atom superposition).
Orthogonal number configurations with imaginary relative phase equalize
energy expectation, not full spectral energy distributions. Q2 equal-energy
preparation failed because P5 has no high-energy configuration at zero
momentum; retained Q2 as curvature control only. Time evolution and
degenerate-block diagonal ensemble check energy ledger to 1e-9.
Signed current finite difference error 1.46e-11. Rest-P3 preparation gives
time-averaged P5 share 1.48e-5; all ten rest-P3 symmetric polarization basis
states give 1.23e-5--2.45e-5, trace-uniform mixture 1.57e-5. Conditional
resonance suppression survives two simultaneous coherent pairs and contact;
not a predicted stationary probability. Same-mean-energy other preparations
retain different occupations. Maximum entropy at same E and ground state
both P5 majority. No prescribed temperature. Degeneracy grouping 1e-10
numerical, not exact degeneracy classification.

Let P project on any P5-bearing configuration, H55=P H P,
H50=P H(1-P). For eigenvalue z off spec H55,
P psi=(z-H55)^-1 H50(1-P)psi; ||P psi||<=||H50||/dist(z,spec H55).
Finite cell H55 gap .1528090523 from E=2M3, cross-block norm .0044154794.
Ten nearest eigenstates: max P5 norm .0005864492, conservative bound
.0288954. Feshbach residual <5e-15. This supports a selected resonant
band, not autonomous preparation/attraction. No physical time identified,
no physical gate closed, no independent manager validation or fresh CI.
No measured or frozen values compared.

NEXT: enlarge along the resonant shell including other native branches
and transverse/nearby momenta; test gap at fixed density thermodynamic
limit. Derive resonant kinetic limit with spectator recoil, not imposed
polarization or temperature. Complementary gap may close when omitted modes
enter. Need physical kinetic generator, autonomous neutral preparation,
antiparticles. Full phase-space collision integral not performed this run
(prior runs did). Request independent manager reproduction and scope audit.
No original files, RH archives or schedules altered.

REPRODUCE: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py
Python NumPy SciPy git. Exact code below (local code SHA256
54ab25c6baae08b1dbb65bd44609420d02a035773a53e5d29ce35c27bd99cd29).
Captured local stdout:
native clock, momenta, box volume 9 18 1.5203899337716325 70.57886148156913 masses 4.243845982730506 4.001278386358272 resonance residual 0.0
charge dimension energy range 2 72 [4.0012404825 4.3336045264] offdiag nnz 5056
all atom polarization 0 parent curvature [0.0000000451 0.0000008378] P5 share 0.9489354210953445
all atom polarization 7 parent curvature [0.0000008847 0.0000000001] P5 share 0.00016530846443535625
charge dimension energy range 4 2484 [ 8.0024809603 10.4416240822] offdiag nnz 468256
all atom polarization 0 parent curvature [0.000000217  0.0000040182] P5 share 0.9487667786505324
all atom polarization 7 parent curvature [0.000004258  0.0000000007] P5 share 0.000164735137810759
mean energy 8.487691965461012 initial P3 P5 [[2. 0. 0.]
 [0. 2. 0.]]
t 0 n3/n5 [[2. 0. 0.]
 [0. 2. 0.]] reservoir [0.           0.           8.4876825377] cov35 [-0. -0.  0.] cov5R [ 0. -0. -0.] contact [0.           0.           0.0000094278] coherence [-0.  0.  0.]
t 10 n3/n5 [[1.9859229086 0.0000000008 0.0001023266]
 [0.0000000009 1.9992978251 0.000020375 ]] reservoir [0.0597460779 0.0029173234 8.4871545274] cov35 [-0.0000000012 -0.0000000008 -0.0000000021] cov5R [ 0.0000000012 -0.0029169616 -0.0000882854] contact [0.000004221  0.0000000157 0.0000094039] coherence [-0.0000092952 -0.0001027645  0.0000086424]
t 100 n3/n5 [[0.8647279347 0.0000001182 0.0002974079]
 [0.0000064445 1.9986145127 0.000036152 ]] reservoir [4.8179113213 0.0057550557 8.4862357104] cov35 [-0.0000055356 -0.0000001182 -0.0000000107] cov5R [-0.000003291  -0.0057537791 -0.0001566173] contact [0.0003990423 0.0000000308 0.0000092853] coherence [-0.0004188884 -0.0002109169  0.0000395755]
signed current at t=100 [[-0.0173346872  0.0000000019  0.0000053995]
 [ 0.0000001772 -0.0000426624  0.000000239 ]] finite difference max error 1.4537104159328962e-11
t 1000 n3/n5 [[1.3882809759 0.0000001783 0.000239178 ]
 [0.0000007107 1.9989025145 0.0000307807]] reservoir [2.596050784  0.0045586975 8.4865094256] cov35 [-0.0000009447 -0.0000001782 -0.0000000073] cov5R [ 0.0000010495 -0.0045580721 -0.000133356 ] contact [0.000179809  0.0000000244 0.0000104893] coherence [-0.0001927492 -0.0001643992  0.0000315188]
diagonal ensemble n [[0.9118582772 0.0000001111 0.0002138326]
 [0.0000135327 1.9992717049 0.0000201768]] P5 share [0.0000148406 0.9999999444 0.0862221678] cov35 [-0.0000123034 -0.0000001111 -0.0000000043] cov5R [-0.0000040182 -0.0030252933 -0.0000874181]
max entropy beta 1.1875390020618064 n [0.1794330519 0.2368758664] P5 share 0.5689906124827577 ground state n [0.0000000004 1.9995048214]
rest P3 all ten dephased shares range 1.2254511432877639e-05 2.4464616845396327e-05 mixed 1.5742596340450775e-05
P5 block size 618 diagonal gap 0.15282281566055644 interacting block gap 0.15280905228641295 coupling norm 0.004415479382132987
Feshbach residual max 4.522004728410242e-15 norm bound max 0.028895402862825086 P5 norm max 0.0005864491629737856
ALL ASSERTIONS PASSED
"""
import sys, subprocess
from pathlib import Path
from itertools import combinations_with_replacement, combinations
from collections import Counter, defaultdict
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix, diags
from scipy.optimize import brentq
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];w,U=eigh((D@D+ns['Cbridge'])[np.ix_(idx,idx)]);X=ns['C']@ns['Plinear']@U
blocks=[]
for i,x in enumerate(w):
 if not blocks or abs(x-w[blocks[-1][0]])>1e-8:blocks.append([i])
 else:blocks[-1].append(i)
blocks=[b for b in blocks if np.linalg.norm(X[:,b])>1e-8];sel=blocks[0]+blocks[1]; X=X[:,sel];lam=w[sel];d=len(sel);assert d==8
Q=np.column_stack([eigh(ns['P'+str(s)])[1][:,-4:] for s in [3,5]]);T=np.einsum('fa,fi,fj->aij',Q,X,X)
N=ns['N'];r=ns['r'];theta=ns['theta'];m=int(np.argmin(2*r*r*(1-np.cos(theta-2*np.pi*np.arange(N)/N))));k=2*m%N
A=lam+2*r*r*(1-np.cos(theta-2*np.pi*m/N));M=np.repeat(np.sqrt(np.array([18,16])+2*r*r*(1-np.cos(2*theta-2*np.pi*k/N))),4)
q2=((M[0]**2-A[0]-A[-1])**2-4*A[0]*A[-1])/(4*M[0]**2);assert q2>0
q=np.sqrt(q2); V=(2*np.pi/q)**3
# Finite periodic spatial Galerkin cell: atom momenta +/-q, parent momenta -2q,0,2q.
# Integer momentum labels; clock is already conserved. Charge-two RWA.
pa=np.repeat([-1,1],d);ph=np.repeat([-2,0,2],8);ea=np.tile(np.sqrt(A+q2),2);eh=np.sqrt(np.tile(M*M,3)+(ph*q)**2)
na=len(pa);nh=len(ph);nm=na+nh;ener=np.r_[ea,eh];mom=np.r_[pa,ph]

def states(charge,P):
 out=[]
 for h in range(charge//2+1):
  for aa in combinations_with_replacement(range(na),charge-2*h):
   for bb in combinations_with_replacement(range(na,nm),h):
    z=aa+bb
    if sum(mom[j] for j in z)==P:out.append(z)
 return out

def operators(basis):
 dim=len(basis);nb=np.array([[z.count(j) for j in range(nm)] for z in basis]);free=nb@ener
 H=diags(free).tocsr();C=H*0;I=H*0;lower=free.copy();pair_ops=[]
 for g,K in enumerate([-2,0,2]):
  dest=states(sum(1 if j<na else 2 for j in basis[0])-2,-K)
  lookup={z:i for i,z in enumerate(dest)}
  rr=[[] for _ in range(8)];cc=[[] for _ in range(8)];vv=[[] for _ in range(8)];dr=[[] for _ in range(8)];dc=[[] for _ in range(8)];dv=[[] for _ in range(8)]
  for c,z in enumerate(basis):
   cnt=Counter(z)
   for i,j in combinations_with_replacement([i for i in cnt if i<na],2):
    if pa[i]+pa[j]!=K or (i==j and cnt[i]<2):continue
    y=list(z);y.remove(i);y.remove(j);row=lookup[tuple(y)]
    f=(1 if i==j else 2)*np.sqrt(cnt[i]*(cnt[j]-(i==j)))/(2*np.sqrt(ea[i]*ea[j]*V*N))
    for a in range(8):rr[a].append(row);cc[a].append(c);vv[a].append(f*T[a,i%d,j%d])
   for a in range(8):
    j=na+8*g+a
    if cnt[j]:
     y=list(z);y.remove(j);dr[a].append(lookup[tuple(y)]);dc[a].append(c);dv[a].append(np.sqrt(cnt[j]/eh[8*g+a]))
  for a in range(8):
   B=coo_matrix((vv[a],(rr[a],cc[a])),shape=(len(dest),dim)).tocsr();L=coo_matrix((dv[a],(dr[a],dc[a])),shape=B.shape).tocsr()
   C+=B.T@B;I-=L.T@B+B.T@L;lower-=nb[:,na+8*g+a]/eh[8*g+a];pair_ops.append((a,B,L))
 H=H+C+I
 P=np.stack([nb[:,na:][:,np.tile(np.arange(8)<4,3)].sum(1),nb[:,na:][:,np.tile(np.arange(8)>=4,3)].sum(1)])
 R=nb[:,:na]@ea;Eh=nb[:,na:]@eh
 assert np.max(abs(nb[:,:na].sum(1)+2*P.sum(0)-sum(1 if j<na else 2 for j in basis[0])))==0
 assert np.max(abs(nb@mom))==0
 # Independent complete-square operator certificate.
 W=diags(lower).tocsr()
 for a,B,L in pair_ops:W+=(B-L).T@(B-L)
 assert np.max(abs((W-H).data),initial=0)<1e-12
 return H,C,I,P,R,Eh

np.set_printoptions(precision=10,suppress=True);print('native clock, momenta, box volume',m,k,q,V,'masses',M[0],M[4],'resonance residual',abs(ea[0]+ea[d-1]-M[0]))
assert abs(ea[0]+ea[d-1]-M[0])<1e-12
for charge in [2,4]:
 b=states(charge,0);H,C,I,P,R,Eh=operators(b);h=H.toarray();ev,Z=eigh(h);assert ev.min()>0
 print('charge dimension energy range',charge,len(b),ev[[0,-1]],'offdiag nnz',H.nnz-len(b))
 # Exact early-time creation/decay curvature. Independent action of H on basis,
 # conditioned on all-atom state; includes Bose-enhanced and interfering pairs.
 def atom_state(j):return tuple(sorted([j]*int(charge/2)+[d+j]*int(charge/2)))
 for j in [0,d-1]:
  c=b.index(atom_state(j));v=H[:,c].toarray().ravel();curv=2*P@(v*v);print('all atom polarization',j,'parent curvature',curv,'P5 share',curv[1]/curv.sum());assert curv.sum()>0
 if charge==2:continue
 E0=charge/2*M[0];diag=H.diagonal();Y=np.zeros((len(b),3),complex)
 for t in range(3):
  # Three initial number families at exactly equal mean energy.
  ok=np.flatnonzero((P[0]==charge/2) if t==0 else ((P[1]==charge/2) if t==1 else (P.sum(0)==0)))
  lo=ok[np.argmin(diag[ok])];hi=ok[np.argmax(diag[ok])];assert diag[lo]<=E0+1e-12 and diag[hi]>=E0-1e-12
  f=np.clip((E0-diag[lo])/(diag[hi]-diag[lo]),0,1) if hi!=lo else 0
  Y[lo,t]=np.sqrt(1-f);Y[hi,t]+=1j*np.sqrt(f)
  assert abs(np.vdot(Y[:,t],H@Y[:,t])-E0)<1e-11
 print('mean energy',E0,'initial P3 P5',P@abs(Y)**2)
 coef=Z.T@Y;assert np.max(abs(np.sum(abs(coef)**2,axis=0)-1))<1e-10
 def measure(y):
  prob=abs(y)**2;n=P@prob;res=R@prob;cont=np.sum(y.conj()*(C@y),axis=0).real;coh=np.sum(y.conj()*(I@y),axis=0).real
  ledger=res+Eh@prob+cont+coh;cov=(P[0]*P[1])@prob-n[0]*n[1];covr=(P[1]*R)@prob-n[1]*res
  return n,res,cov,covr,cont,coh,ledger
 for time in [0,10,100,1000]:
  y=Z@(np.exp(-1j*ev*time)[:,None]*coef);n,res,cov,covr,ct,ci,led=measure(y);assert np.max(abs(led-E0))<1e-9
  print('t',time,'n3/n5',n,'reservoir',res,'cov35',cov,'cov5R',covr,'contact',ct,'coherence',ci)
  if time==100:
   dy=-1j*(H@y);current=2*P@np.real(y.conj()*dy)
   dt=.001;yp=Z@(np.exp(-1j*ev*(time+dt))[:,None]*coef);ym=Z@(np.exp(-1j*ev*(time-dt))[:,None]*coef);fd=P@(abs(yp)**2-abs(ym)**2)/(2*dt)
   print('signed current at t=100',current,'finite difference max error',np.max(abs(fd-current)));assert np.max(abs(fd-current))<1e-8

 # Degenerate-block dephasing: exact in the finite model if eigenspaces exact;
 # numerical grouping tolerance checked for resulting energy/normalization.
 groups=[]
 for j,x in enumerate(ev):
  if not groups or abs(x-ev[groups[-1][0]])>1e-10:groups.append([j])
  else:groups[-1].append(j)
 prob=np.zeros(Y.shape); ct=np.zeros(3);ci=np.zeros(3)
 for g in groups:
  y=Z[:,g]@coef[g];prob+=abs(y)**2;ct+=np.sum(y.conj()*(C@y),axis=0).real;ci+=np.sum(y.conj()*(I@y),axis=0).real
 n=P@prob;res=R@prob;assert np.max(abs(res+Eh@prob+ct+ci-E0))<1e-9;assert np.max(abs(prob.sum(0)-1))<1e-10
 print('diagonal ensemble n',n,'P5 share',n[1]/n.sum(0),'cov35',(P[0]*P[1])@prob-n[0]*n[1],'cov5R',(P[1]*R)@prob-n[1]*res)
 # Independent equal-energy maximum entropy comparison (not a dynamical bath).
 def weights(beta):
  x=-beta*(ev-ev.min());x-=x.max();v=np.exp(x);return v/v.sum()
 beta=brentq(lambda beta:weights(beta)@ev-E0,-100,100);thermal=(Z*Z)@weights(beta);nt=P@thermal
 print('max entropy beta',beta,'n',nt,'P5 share',nt[1]/nt.sum(),'ground state n',P@(Z[:,0]**2))
 # All ten rest-P3 two-parent polarizations (no chosen direction).
 rest=[na+8+j for j in range(4)];starts=[b.index(z) for z in combinations_with_replacement(rest,2)]
 coeff=Z[starts,:].T;pp=np.zeros((len(b),len(starts)))
 for g in groups:pp+=abs(Z[:,g]@coeff[g])**2
 nn=P@pp;share=nn[1]/nn.sum(0);print('rest P3 all ten dephased shares range',share.min(),share.max(),'mixed',nn[1].sum()/nn.sum())
 # Test whether a native resonance actually protects the P3-prepared band
 # from P5 mixing; bare gap and interacting complementary block gap.
 j5=np.flatnonzero(P[1]>0);j0=np.flatnonzero(P[1]==0);bare=diag[j5];e5=eigh(h[np.ix_(j5,j5)],eigvals_only=True);gap=np.min(abs(e5-E0));g0=np.min(abs(bare-E0));coupling=np.linalg.norm(h[np.ix_(j5,j0)],2)
 print('P5 block size',len(j5),'diagonal gap',g0,'interacting block gap',gap,'coupling norm',coupling)
 # Exact finite-dimensional Feshbach identity for the closest eigenstates.
 ix=np.argsort(abs(ev-E0))[:10];err=[];bounds=[];actual=[]
 for j in ix:
  v=Z[:,j];z=ev[j];dist=np.min(abs(e5-z));left=(z*np.eye(len(j5))-h[np.ix_(j5,j5)])@v[j5];right=h[np.ix_(j5,j0)]@v[j0];err.append(np.linalg.norm(left-right));bounds.append(coupling/dist);actual.append(np.linalg.norm(v[j5]));assert actual[-1]<=bounds[-1]+1e-10
 print('Feshbach residual max',max(err),'norm bound max',max(bounds),'P5 norm max',max(actual));assert max(err)<1e-10
print('ALL ASSERTIONS PASSED')
