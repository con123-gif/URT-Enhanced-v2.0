"""NOV7 tetrahedral parity and coherent recycling. 20261209T074357Z.
Conditional local result, manager replay requested. No gate closure or RH work.
Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py /tmp/nov7.py
Python NumPy SciPy git. Actual source path:
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py.
Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, STATE
dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and opening RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd. All seven specified Dec8 archives
materialized; principal report openings read, originals unchanged. Prior
own 064343Z and 054029Z private checkpoints read; sibling energy_exchange
065554Z, entropy_dynamics 053434Z and proof_integration 065827Z report
openings read. Private title search missed ZIPs; recursive listing recovered
own checkpoints. Historical queue and CI audit incomplete.

CONSTRUCTION: conditional external canonical Lorentzian time, positive
frequency particle-only RWA, equal stripped cubic and quartic gains, zero
external momentum, full active internal winding at fixed total k. Original
Delta-weighted entropy and relative gains are not executed. Opposite-charge
pair annihilation requires a neutral or multiparticle sector, cannot be
inserted into charge-two one-sign space. Prior neutral rates retained.
K=(D^2+Cbridge)|vertex, R=C Iico whiten(Eraw)^T,
T_aij=sum_f V_fa (RU_i)_fi (RU_j)_fj. Normalized two-boson source coefficient
2T/sqrt(Nab) for distinct states, sqrt(2)T/sqrt(Nab) for identical states.
Ordered pair Gram G_e=sum 2TT^T/(Nab), e=a+b, a,b native free frequencies.
Factor each degenerate energy block G_e=F_e F_e^T; dark vectors decouple.
F concatenated, E free pair diagonal, M hidden masses repeated fourfold.
H=[[M,DF],[F^T D,E+F^T F/4]], D=-1/(2sqrt(M)). Same coupling for creation
and decay. Hermitian and positive by completing ||Fp/2+2Dh||^2, leaving
h*(M-1/M)h+p*E p. Charge, winding, energy and norm conserved by exact H.
Grouping tolerances numerical, not physical parameters.

SYMMETRY PROOF: on four centrally symmetric solids vertex inversion S
commutes with local Laplacian; constants even, dipoles odd. On tetrahedron
define S=+1 on constants and -1 on dipole span (all other dimensions).
Ctop and Cbulk mix only constants or dipoles, hence [K,S]=0. With tetrahedral
Eraw rows zeroed, remaining harmonic columns transform as three odd and
five even; whitening preserves parity. R then intertwines S and face
inversion. Pair tensor parity is the product of incoming parities.
P3 is odd, P5 even. Each G_e cross block is zero, and H preserves the
two parity subspaces: no coherent P3->P5 conversion at any time. This is
a control modification to source only, not native full geometry. Tetra
cross monomials yz,zx,xy coincide with dipoles on its four vertices, so
restoring rows destroys the intertwiner. t=1 is native; t in [0,1] controls
not fitted. More generally Z subset ker of every G53_e and invariant under
all G33_e gives invariant H subspace comprising Z and pair spans F_e^T Z.
Full stacked G53 rank excludes this particular construction, not every
possible dark eigenstate.

NUMERICAL METHOD: QR of F^T; exponentiate interaction exactly on rank<=16
span, symmetric Strang split with free diagonal, steps .1,.05 and sample
every .2 through time 20. All eight hidden initial columns propagated.
First dense diagonalization timed out after two cases; replaced with
unitary split. Final local assertions PASS; no independent CI. Finite-time
probabilities not stationary populations. At native k18, cross probability
1.1071008114884832e-5 is identical in reverse. Posthoc historical Pure odds
6.19606606e-6, not the same observable and not used to select controls.

ALTERNATIVE: three-block CPTP measure/reprepare recycling, randomized
sampled observation times, maximally mixed observed P3, P5 or pair block.
For real symmetric H, U^T=U, so dim(j) K_ij=dim(i) K_ji. Same for symmetric
Strang propagator. Hence reverse pair->hidden rates follow from actual
computed hidden losses, not a freely assigned ratio. Positive K gives
unique stationary dimension weights and strict attraction. Native k18
conditional hidden odds=1; if instead discard pair outcomes, survivor
conditioning strongly favors P5. Observation/reset is an explicit new
hypothesis, can exchange energy, not derived autonomous kinetics. Exact
coherent H remains reversible. Neither route closes selector.

FINAL EXECUTED OUTPUT (columns t,k,bright dimension,energy blocks,
cross Gram fraction,protected dimension,mean3to5,mean3survival,
mean5survival,max3to5; then absolute energy drift coarse/fine,norm drift,
avg matrix refinement,cross rank; then postselected odds/eigenvalues):
0 18 1884 471 1.4985867200881072e-15 4 1.65374902418978e-31 0.22890088600138603 0.628981259427455 2.9679739987647499e-31
4.313321494997524e-05 1.0791470312909723e-05 1.9984014443252818e-14 9.44407170664352e-05 0
2.419232710489909e+30 [0.22890089,0.62898126]
0.0625 18 5032 776 0.0018907802981267263 0 1.0004503812594387e-06 0.22698182219636576 0.629137229868971 1.5808224552302134e-06
4.138481024629215e-05 1.035498935841872e-05 3.4638958368304884e-14 9.235022852427388e-05 4
401974.3659538936 [0.22698182,0.62913723]
0.125 18 5248 776 0.0036162303317049845 0 3.568779181588565e-06 0.22533674442726126 0.6296088388504887 5.649920806121992e-06
3.9791906701225344e-05 9.957323856113476e-06 1.532107773982716e-14 9.049523182905195e-05 4
113280.22101798367 [0.22533674,0.62960884]
0.25 18 5248 776 0.006573193087142806 0 1.1019499032261675e-05 0.22284291661694927 0.6315060488641493 1.7504626651539345e-05
3.710620341923487e-05 9.286837292066252e-06 1.5987211554602254e-14 8.751273932686154e-05 4
37085.454733277766 [0.22284292,0.63150605]
0.5 18 5248 776 0.010620715990075321 0 2.2982755260945782e-05 0.22081044658185559 0.6389607499379768 3.6600218458111744e-05
3.385152170665151e-05 8.474330651431217e-06 3.4861002973229915e-14 8.44555057617491e-05 4
18194.0894323439 [0.22081045,0.63896075]
1.0 18 5248 776 0.013121759032605467 0 1.1071008114884832e-05 0.22652736018692587 0.6649301141729645 1.726815061674432e-05
3.507865240592878e-05 8.780966179955385e-06 4.04121180963557e-14 8.830155589686917e-05 4
39599.17197388637 [0.22652736,0.66493011]
closed reset kernel [[0.22652736018692587,1.1071008114884815e-05,0.0005895286347598776],[1.1071008114884832e-05,0.6649301141729645,0.00025538019422173823],[0.7734615688049593,0.3350588148189205,0.9991550911710184]]
stationary [0.00076103500761035,0.00076103500761035,0.9984779299847792]
eigenvalues [0.22593750944019542,0.6646750560907134,1.0000000000000002]
L1 at 200 from each pure block [1.334273403569286e-14,1.2897994304539306e-14,1.334273403569286e-14]
1 0 5248 776 0.013133697366810953 0 1.0582078807183232e-05 0.2443091418150275 0.6589125347624296 2.033078470588832e-05
3.0690884255335504e-05 7.654480953078746e-06 2.3203661214665772e-14 5.9376563959212536e-05 4
39179.76805616451 [0.24430914,0.65891253]
1 6 5248 776 0.013142874376621039 0 3.03620803542045e-05 0.24491867155183042 0.6801776355321869 5.963748637767987e-05
6.93968089882091e-05 1.734307701894977e-05 4.829470157119431e-14 4.0424275478595506e-05 4
14335.6107691096 [0.24491867,0.68017764]
1 12 5248 776 0.013135462727927386 0 1.0531956625555632e-05 0.25203546399605853 0.65783609463397 2.2137280718004216e-05
3.354387855303287e-05 8.369531457219637e-06 4.873879078104437e-14 5.403343390258941e-05 4
38530.41228128345 [0.25203546,0.65783609]
1 23 5208 768 0.013162440956313328 0 1.0843788139438689e-05 0.23626627240158757 0.6614201265240037 1.8291913197174473e-05
2.5898586713424265e-05 6.455565743301861e-06 1.5432100042289676e-14 6.814259013640522e-05 4
39207.133976798716 [0.23626627,0.66142013]
small tetra attenuation log slopes 0.935504834461172 1.8347810207792596
PASS; no target or fitted data; conditional RWA and control modification.

NEXT: combine parity-resolved pair factors with joint +2/-2 charge sectors,
retain neutral pair annihilation/inverse production and derive parity bias
from actual tetrahedron-mediated reservoir interactions, conserving energy
without resets. No derived nonequilibrium source, absolute rate, spatial
kinetics or time. Manager audit pending; no independent physical closure.
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.linalg import null_space
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];w,U=eigh(K);N=s['N'];n=np.arange(N);shift=lambda q:s['r']**2*(2-2*np.cos(q*s['theta']-2*np.pi*n/N));groups=[]
for i,v in enumerate(w):
 if not groups or abs(v-w[groups[-1][0]])>1e-8:groups.append([i])
 else:groups[-1].append(i)
V=np.column_stack([eigh(s[p])[1][:,-4:] for p in ['P3','P5']]);inv=np.array([next(j for j,f in enumerate(s['faces']) if set(f)=={np.argmin(np.linalg.norm(s['points']+s['points'][a],axis=1)) for a in g}) for g in s['faces']]);assert np.linalg.norm(V[inv]-V*np.repeat([-1,1],4))<1e-10

def run(t,k,detail=False):
 E=s['Eraw'].copy();E[:4]*=t;R=s['C']@s['Iico']@s['whiten'](E).T
 B=[R@U[:,g] for g in groups];active=[i for i,b in enumerate(B) if np.linalg.norm(b)>1e-9];B=[B[i] for i in active];l=np.array([w[groups[i][0]] for i in active]);L=len(B)
 x=np.sqrt(l[:,None]+shift(1));M=np.repeat(np.sqrt(np.array([18,16])+shift(2)[k]),4)
 T=[[np.einsum('fa,fi,fj->aij',V,b,c) for c in B] for b in B];pack=[]
 # Sum ordered pairs. For i != j the two copies each supply half the
 # normalized distinct-pair squared coefficient; identical boson states
 # also have coefficient sqrt(2). Thus ordered Gram factor 2/(N omega_i omega_j).
 for i in range(L):
  for j in range(L):
   tt=T[i][j].reshape(8,-1);gram=tt@tt.T
   if np.linalg.norm(gram)<1e-22:continue
   for m in n:
    h=(k-m)%N;a,b=x[i,m],x[j,h];pack.append((a+b,2*gram/(N*a*b)))
 pack.sort(key=lambda z:z[0]);blocks=[]
 for e,g in pack:
  if not blocks or abs(e-blocks[-1][0])>1e-9:blocks.append((e,g.copy()))
  else:blocks[-1][1][:]+=g
 # Each energy block can be replaced by its bright factor; discarded pair
 # dark vectors have zero hidden/contact coupling and do not enter recycling.
 fs=[];es=[];GS=[]
 for e,g in blocks:
  d,u=eigh(g);assert d[0]>-1e-12;mask=d>1e-13;F=u[:,mask]*np.sqrt(d[mask]);fs.append(F);es.extend([e]*sum(mask));GS.append(F@F.T)
 F=np.column_stack(fs);es=np.array(es);GS=np.array(GS);A=GS[:,:4,4:];cross=np.linalg.norm(A)/np.linalg.norm(GS)
 # Sufficient dark P3 subspace criterion: stable under every G33.
 leak=A.transpose(0,2,1).reshape(-1,4);Z=null_space(leak,rcond=1e-9) if np.linalg.norm(leak)>1e-12 else np.eye(4)
 while Z.shape[1]:
  Y=np.concatenate([(np.eye(4)-Z@Z.T)@g[:4,:4]@Z for g in GS])
  if np.linalg.norm(Y)<1e-11:break
  W=null_space(Y,rcond=1e-9);new=Z@W
  if new.shape[1]==Z.shape[1]:break
  Z=new
 D=-1/(2*np.sqrt(M));D0=np.r_[M,es];dim=len(D0)
 # Exact low-rank interaction via orthonormal span of hidden axes and F.T.
 Q0,R0=np.linalg.qr(F.T,mode='reduced');Q=np.zeros((dim,16));Q[:8,:8]=np.eye(8);Q[8:,8:]=Q0
 J=np.block([[np.zeros((8,8)),D[:,None]*R0.T],[R0*D,R0@R0.T/4]])
 je,ju=eigh(J);Q=Q@ju
 def prop(dt,T):
  z=np.eye(dim,8,dtype=complex);phase=np.exp(-.5j*dt*D0);QH=Q.T.astype(complex);Qz=Q.astype(complex);ph=np.exp(-1j*dt*je)-1
  def energy(z):return np.sum(D0[:,None]*abs(z)**2,axis=0)+np.sum(je[:,None]*abs(QH@z)**2,axis=0)
  e0=energy(z);trans=np.zeros((2,2));mx=0.;err=0.;norm=0.;steps=round(T/dt)
  for a in range(steps):
   z*=phase[:,None];z+=Qz@(ph[:,None]*(QH@z));z*=phase[:,None]
   if (a+1)%round(.2/dt)==0:
    p=np.array([[np.sum(abs(z[4*i:4*i+4,4*j:4*j+4])**2)/4 for j in range(2)] for i in range(2)])
    trans+=p;mx=max(mx,p[1,0]);err=max(err,max(abs(energy(z)-e0)));norm=max(norm,max(abs(np.sum(abs(z)**2,axis=0)-1)))
  trans/=steps//round(.2/dt);assert norm<1e-10 and np.max(abs(trans-trans.T))<1e-10
  return trans,mx,err,norm
 trans,mx,err,norm=prop(.1,20);tr2,mx2,err2,norm2=prop(.05,20)
 print('t,k,brightdim,blocks,cross,protected,avg3to5,avg3survival,avg5survival,max3to5',t,k,len(es),len(blocks),cross,Z.shape[1],tr2[1,0],tr2[0,0],tr2[1,1],mx2,flush=True)
 print('step errors energy coarse/fine',err,err2,'norm',norm2,'avg matrix refinement',np.max(abs(trans-tr2)),'crossblock rank',np.linalg.matrix_rank(leak,tol=1e-10),flush=True)
 # Distinct model: uniform random observation times + hidden-sector reset,
 # retaining explicit absorbing pair outcome. Unselected observer.
 v=np.ones(2)/2
 for _ in range(1000):v=tr2@v;v/=v.sum()
 ev=np.linalg.eigvalsh(tr2);print('postselected Perron odds',v[1]/v[0],'eigenvalues',ev,flush=True)
 # Complete coarse-grained recycling by resetting each observed block to
 # its maximally mixed density. Reciprocity of real-symmetric H gives
 # exact reverse pair->history rates by dimension balance. No loss.
 if t==1 and k==int(np.argmin(shift(2))):
  d=np.array([4.,4.,float(len(es))]);Kc=np.zeros((3,3));Kc[:2,:2]=tr2;Kc[2,:2]=1-tr2.sum(0);Kc[:2,2]=Kc[2,:2]*d[:2]/d[2];Kc[2,2]=1-Kc[:2,2].sum();p=d/d.sum()
  assert np.min(Kc)>0 and np.max(abs(Kc@p-p))<1e-12
  eig=eigh(Kc*np.sqrt(d[None,:]/d[:,None]),eigvals_only=True);errs=[np.linalg.norm(np.linalg.matrix_power(Kc,200)@u-p,1) for u in np.eye(3)];assert max(errs)<1e-8
  print('closed three-block reset kernel',Kc.tolist(),'stationary',p.tolist(),'eigenvalues',eig.tolist(),'L1 at 200 from each pure block',errs,flush=True)
 assert err2<err+1e-10 and np.max(abs(trans-tr2))<.005
 return cross,tr2[1,0],Z.shape[1]
k=int(np.argmin(shift(2)));r0=run(0,k,True);assert r0[0]<1e-11 and r0[2]==4 and r0[1]<1e-15
results=[run(t,k,True) for t in [.0625,.125,.25,.5,1.]];assert results[-1][0]>1e-5
for j in [0,6,12,23]:run(1,j,True)
print('small tetra attenuation log slopes',np.log(results[1][0]/results[0][0])/np.log(2),np.log(results[1][1]/results[0][1])/np.log(2))
print('PASS; no target or fitted data; conditional RWA and control modification')
