# Covariant moving-contact instrument: exact population attraction without mixing postulate
2026-12-09T11:28:22Z. Conditional open-system construction. Manager replay requested; no gate closure.

## Provenance and scope
Native NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Retrieved from original-action archive and hash verified. Read claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS.md, compute acceleration, engine and strategy reset instructions. All seven requested Dec8 packages materialized and principal reports inspected. Previous 102128Z private checkpoint certificate and report recovered after Library title search missed ZIPs. Sibling energy_exchange 105946Z spectator-recoil report read; hidden_selector 103813Z and manager 101439Z paths located but bundles not unpacked. CI/queue/historical retrieval incomplete; no exhaustive novelty claim. This advances the previous E23 count model, not the sibling Born scattering model. Direct native geometry prefix only, excluding Delta and eta assignments. No measured values or targets used in construction.

## Derivation
The previous 102128Z moving two-bit edge gives a candidate resonant hidden+bath transfer 3+10+10=5+18+0; its scalar population equation assumed intra-sector mixing. Here remove that assumption for the population observable.

Let A,B,C be 64-row integer Walsh character matrices in native Hbits energy bands 10,18,0, dimensions 12,20,2. Their columns divided by 8 are orthonormal and all row squared norms before normalization are 12,20,2. Let a_u,b_t,c_v denote normalized row vectors. For each directed native edge u->t (960) and second word v (64), define R_tuv=|b_t tensor c_v><a_u tensor a_v|. The hidden isometry J53=P5 J P3 was certified in 102128Z; it is odd under inversion, as is this bath transfer. The joint jump K=J53 tensor R is energy conserving and total inversion even. The whole family is A5 covariant by label permutation; each jump need not be invariant. All contacts included, no selected word.

Propose L=mean_tuv(D[K]+D[K^dag]), D[K](rho)=K rho K^dag-{K^dag K,rho}/2. This is a NEW monitored contact instrument hypothesis: discarded contact record, equal inverse and forward weights, Markovian dynamics, arbitrary unit attempt time. Not derived from original NOV7 real-time dynamics; no external feedback gain. It is CPTP, unital, conserves the stated integer energy. The exact frame identities sum R^dag R=40*15 I144/4096 and sum RR^dag=144*15 I40/4096 follow from row norms, Walsh completeness and degree 15. Code explicitly checks integer Gram matrices. Thus L^*(P5)=u P3-d P5, u=5/2097152, d=9/1048576, with no assumption on polarization, entanglement or inter-sector coherence. Local fixed point p5=5/23. No full density matrix uniqueness claim.

For N cells propose mean over all ordered distinct pairs (exchangeable, not derived spatial law). E23 P3 has precisely two E10 cells, others zero; E23 P5 has one E18 cell, others zero. Two forward and N-1 reverse pairs in every configuration; the orthogonal projector identity holds even for coherent superpositions of placements. Global U=2u/[N(N-1)], D=d/N, dp/dt=U(1-p)-Dp, unique population attractor p*=5/[9(N-1)+5]. At N=24 (replication of native clock count not established physical identification), odds=5/207, p*=5/212, sqrt odds=0.1554174680400523. Global unitality gives nondecreasing full von Neumann entropy, not necessarily hidden entropy. This is conditional microcanonical selection, not sustained NESS; arbitrary selected E23 and register dynamics unresolved. No EM charge result. Exact conservation refers to integer native shell only, not the separately tested clock dispersion. Ten random coherent-vector tests and five initial population trajectories agree.

All 61440 contacts form 1024 rotation orbits. Individually twirled jump family has numerical incident support rank 56/144 and outgoing 40/40; complete covariant instrument has full support by exact frame. Uniform coherent sum is identically zero. Do not infer quantum ergodicity from ranks; numerical twirl ranks not exact-certified.

Distinct constructive repair: retain normalized uniform neighbor-record mode at fixed u,v, then apply unitary Walsh transform on u,v. Since Adj b=-3b, transformed jumps are -3/(sqrt(15)*64) times products of partial permutations. X_a=B^T Adj diag(W_a) A, Y_b=C^T diag(W_b) A. X/192 and Y/64 are integer partial permutations, with complete frame diagonals 20,12 and 2,12. 30 nonzero first labels weights 2,4; 12 second labels weights 1,5; 360 joint modes. This resolved branch has exactly 1/25 of BOTH local rates; complementary 14 neighbor modes omitted. No directional bias derived. Overall golden phase cancels from D[K]; to achieve interference the clock must distinguish coherent record paths. Independently calculate native charge-one/two dispersion at primitive q: golden charge-one minimum m=9 gives pair winding 18, clock energy detuning +0.005111912387295713; conjugate gives same detuning. This is not phase locking and cannot be folded into E23 conservation without recoil. Historical odds compared only after all predictions: rail squared 6.19606606165215e-6; computed amplitude exceeds historical rail by 62.43696865394711. No fitting or gate closure.

## Reproduction
Extract the Python fenced block into probe.py. Obtain original source via git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Run OPENBLAS_NUM_THREADS=1 python probe.py nov7.py with NumPy/SciPy/mpmath/git. Final local assertions passed; output below; floating diagnostics platform-dependent. No CI or independent review. Directory-only publication, no source/registry edits.

```python
"""Native covariant moving-contact measurement model; new conditional open dynamics.
Run: OPENBLAS_NUM_THREADS=1 python probe.py /path/to/nov7.py
"""
import sys, subprocess, itertools, math, collections
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
p=Path(sys.argv[1]); sha=subprocess.check_output(['git','hash-object',str(p)],text=True).strip();assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
H=s['Hbits'];N=s['N'];W=np.array([[(-1)**((x&y).bit_count()) for y in range(64)] for x in range(64)],dtype=np.int64);hw=np.diag(W.T@H@W/64).round().astype(int);assert np.max(abs(H@W-W*hw))==0
A=W[:,hw==10];B=W[:,hw==18];C=W[:,hw==0];d=15;den=4096
edges=np.argwhere(H==-1);assert len(edges)==64*d
# All unaveraged local contacts. The rotation-invariant instrument is the entire
# family, not a coherent average of the operators. Rows use integer Walsh numerators.
# Full forward and backward exact Gram: sum over edge and second word.
GI=np.zeros((144,144),dtype=np.int64);GO=np.zeros((40,40),dtype=np.int64)
# Factor sums are identical to direct sum because norm of every row is fixed.
for t,u in edges:
 GI+=40*np.kron(np.outer(A[u],A[u]),A.T@A)
 GO+=144*np.kron(np.outer(B[t],B[t]),C.T@C)
assert np.array_equal(GI,40*d*64**2*np.eye(144,dtype=np.int64))
assert np.array_equal(GO,144*d*64**2*np.eye(40,dtype=np.int64))
# Uniform normalized average over 64*d*64 contacts, and unit dimensionless attempt time.
up=F(int(GI[0,0]),den**2*len(edges)*64);down=F(int(GO[0,0]),den**2*len(edges)*64)
print('native blob',sha,'contacts',len(edges)*64,'Gram diagonals',GI[0,0],GO[0,0]);print('local rates',up,down,'local odds',up/down,'P5',up/(up+down))
# Independently enumerate full A5 orbit twirl support and coherent sum.
pts=s['points'];faces=s['faces'];base=pts[faces[0]].T;pairs=s['pairs'];pairmap={v:(i,b) for i,pa in enumerate(pairs) for b,v in enumerate(pa)};acts=[]
for f in faces:
 for j in range(3):
  R=pts[f[j:]+f[:j]].T@np.linalg.inv(base);assert np.linalg.det(R)>0.999999
  perm=np.argmin(np.linalg.norm((pts@R.T)[:,None,:]-pts[None,:,:],axis=2),axis=1);assert np.max(abs(pts@R.T-pts[perm]))<1e-10
  a=[]
  for w in range(64):
   z=0
   for i,pa in enumerate(pairs):
    k,b=pairmap[perm[pa[(w>>i)&1]]];z|=b<<k
   a.append(z)
  assert np.array_equal(H[np.ix_(a,a)],H);acts.append(a)
acts=np.array(acts);assert len(set(map(tuple,acts)))==60
# enumerate orbits including both edge orientations; compare twirl instrument to full covariant instrument.
seen=set();G1=np.zeros((144,144));G2=np.zeros((40,40));sumT=np.zeros((40,144),dtype=np.int64);hist=collections.Counter();nr=0
for t,u in edges:
 for v in range(64):
  k=(int(t),int(u),v)
  if k in seen:continue
  orb=set(zip(acts[:,t].tolist(),acts[:,u].tolist(),acts[:,v].tolist()));seen.update(orb);nr+=1
  l=np.einsum('ai,aj->aij',B[acts[:,t]],C[acts[:,v]]).reshape(60,40)
  r=np.einsum('ai,aj->aij',A[acts[:,u]],A[acts[:,v]]).reshape(60,144)
  T=l.T@r;sumT+=len(orb)*T;hist[int(np.sum(T*T))]+=len(orb)
  x=T.astype(float)/(60*den);G1+=len(orb)*(x.T@x);G2+=len(orb)*(x@x.T)
assert len(seen)==len(edges)*64;assert np.max(abs(sumT))==0
print('orbit count',nr,'nonzero contacts',sum(n for k,n in hist.items() if k),'coherent sum max',np.max(abs(sumT)))
for g in (G1,G2):
 ev=np.linalg.eigvalsh(g);print('twirl support rank',sum(ev>1e-12),'dimension',len(ev),'range',ev[0],ev[-1])
# Symmetry-covariant Lindblad rate equation closes on the whole E23 shell with arbitrary internal state.
# E23 incident P3: exactly two cells at 10; outgoing P5: one at18, others 0.
# Select ordered pair uniformly. Two incident orientations vs N-1 outgoing orientations.
U=2*up/(N*(N-1));D=down/N
print('shell N',N,'up',U,'down',D,'odds',U/D,'P5',U/(U+D),'amplitude odds',math.sqrt(float(U/D)))
assert U/D==F(5,9*(N-1));pstar=float(U/(U+D));gap=float(U+D)
for p0 in [0,.1,.5,.9,1]:
 print('initial',p0,'P5 after 12 relaxation times',pstar+(p0-pstar)*math.exp(-12))
# Verify local rates on arbitrary coherent states; projected contacts sum to scalar frame.
rng=np.random.default_rng(20261209)
for n,gram,rate in [(144,GI,up),(40,GO,down)]:
 for k in range(5):
  z=rng.normal(size=n)+1j*rng.normal(size=n);z/=np.linalg.norm(z)
  val=np.vdot(z,gram@z).real/(den**2*len(edges)*64);assert abs(val-float(rate))<1e-16
# Distinct coherent repair: resolve outgoing bath energy without measuring individual word contact.
# Coherent uniform sum is zero above. Fourier-character weighting of source word
# is a physical alternative if a separate record carries the six-bit character.
# No selected character: compute every possible transfer under the full edge sum.
# B^T Adj diag(W[:,a]) A =  (15-18) B^T diag(W[:,a]) A; second C^T diag(W[:,b]) A.
Adj=15*np.eye(64,dtype=np.int64)-H.astype(np.int64)
X=[B.T@Adj@(W[:,a,None]*A) for a in range(64)];Y=[C.T@(W[:,b,None]*A) for b in range(64)]
xnorm=[int(np.sum(x*x)) for x in X];ynorm=[int(np.sum(y*y)) for y in Y]
print('Fourier contact first-factor nonzero characters',sum(x>0 for x in xnorm),'second',sum(y>0 for y in ynorm),'joint',sum(x>0 for x in xnorm)*sum(y>0 for y in ynorm))
print('first factor norm by weight',[(k,sorted(set(xnorm[a] for a in range(64) if a.bit_count()==k))) for k in range(7)])
print('second factor norm by weight',[(k,sorted(set(ynorm[a] for a in range(64) if a.bit_count()==k))) for k in range(7)])
# Clock phase inserted only as overall jump phase cannot change population: exact Lindblad identity.
# For a genuinely coherent clock mode comparison, take charge 1+1 -> charge 2,
# conserve winding; native dispersion yields mismatches independent of bath contact.
q=s['r']*np.exp(1j*s['theta']);ks=2*np.pi*np.arange(N)/N
for theta in [np.angle(q),-np.angle(q),0,np.angle(q)/N]:
 e1=2*abs(q)**2*(1-np.cos(theta-ks));e2=2*abs(q)**2*(1-np.cos(2*theta-ks));a=int(np.argmin(e1));b=(2*a)%N
 print('clock',theta,'charge1 min',a,'charge2 winding',b,'detuning',e2[b]-2*e1[a],'holonomy',np.angle(np.exp(2j*N*theta)))
print('PASS exact integer frames and numerical controls; physical record dynamics not derived')
# Coherently erase only the moving-neighbor record in its normalized uniform
# mode, then Fourier-transform the remaining (u,v) record labels unitarily.
# Each retained operator is -3/(sqrt(15)*64) times a partial permutation.
# The complementary 14 modes are not included: this is a resolved branch,
# not the unconditioned full instrument.
SX=np.zeros((12,12),np.int64);TX=np.zeros((20,20),np.int64)
SY=np.zeros((12,12),np.int64);TY=np.zeros((2,2),np.int64)
for x,y in zip(X,Y):
 assert np.all(x%192==0) and np.all(y%64==0)
 x=x//192;y=y//64
 SX+=x.T@x;TX+=x@x.T;SY+=y.T@y;TY+=y@y.T
assert np.array_equal(SX,20*np.eye(12,dtype=np.int64))
assert np.array_equal(TX,12*np.eye(20,dtype=np.int64))
assert np.array_equal(SY,2*np.eye(12,dtype=np.int64))
assert np.array_equal(TY,12*np.eye(2,dtype=np.int64))
cu=F(9,15*64**2)*40/(len(edges)*64);cd=F(9,15*64**2)*144/(len(edges)*64)
assert cu/up==cd/down==F(1,25)
print('coherent neighbor-erased branch local rates',cu,cd,'relative to full',cu/up,'odds',cu/cd)
# Blind comparison, only now load the historical target as a diagnostic.
rail=3/20-80*math.pi/(1053*s['phi']);print('post-computation historical rail odds',rail**2,'candidate amplitude / historical rail',math.sqrt(float(U/D))/rail)
print('FINAL PASS')
```

## Captured stdout
```text
native blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 contacts 61440 Gram diagonals 2457600 8847360
local rates 5/2097152 9/1048576 local odds 5/18 P5 5/23
orbit count 1024 nonzero contacts 48960 coherent sum max 0
twirl support rank 56 dimension 144 range -3.9815436980986157e-17 0.0052083333333333365
twirl support rank 40 dimension 40 range 0.005208333333333339 0.00781250000000001
shell N 24 up 5/578813952 down 3/8388608 odds 5/207 P5 5/212 amplitude odds 0.1554174680400523
initial 0 P5 after 12 relaxation times 0.02358476074970865
initial 0.1 P5 after 12 relaxation times 0.023585375170943983
initial 0.5 P5 after 12 relaxation times 0.023587832855885314
initial 0.9 P5 after 12 relaxation times 0.023590290540826644
initial 1 P5 after 12 relaxation times 0.023590904962061978
Fourier contact first-factor nonzero characters 30 second 12 joint 360
first factor norm by weight [(0, [0]), (1, [0]), (2, [294912]), (3, [0]), (4, [294912]), (5, [0]), (6, [0])]
second factor norm by weight [(0, [0]), (1, [8192]), (2, [0]), (3, [0]), (4, [0]), (5, [8192]), (6, [0])]
clock 2.399963229728653 charge1 min 9 charge2 winding 18 detuning 0.005111912387295713 holonomy 2.100899497742783
clock -2.399963229728653 charge1 min 15 charge2 winding 6 detuning 0.005111912387296306 holonomy -2.100899497742783
clock 0 charge1 min 0 charge2 winding 0 detuning 0.0 holonomy 0.0
clock 0.09999846790536054 charge1 min 0 charge2 winding 0 detuning 0.026557702642497318 holonomy -1.4832588477222803
PASS exact integer frames and numerical controls; physical record dynamics not derived
coherent neighbor-erased branch local rates 1/10485760 9/26214400 relative to full 1/25 odds 5/18
post-computation historical rail odds 6.19606606165215e-06 candidate amplitude / historical rail 62.43696865394711
FINAL PASS
```

## Manager handoff / RESUME HERE
Build the record extension from native H64/24 degrees of freedom, not external measurement. Derive energy/winding of the X,Y labels and couple partial permutations to quantized clock excitations with actual dispersion. Enforce total energy and charge conservation; derive record reset or prove unnecessary. Test whether autonomously selected shell/steady flux gives unequal rate suppression, with three inequivalent initial preparations, keeping the full instrument as no-preference control. Do not select a Fourier character or bath state to fit the target. Manager independently reproduce the adjoint population law before using it. Not yet a fundamental physical breakthrough. No RH work, original sources, prior archives, or schedules changed.
