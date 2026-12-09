"""
Neutral virtual-triplet vacuum correction — conditional manager checkpoint
20261209T090119Z. No RH work. Independent replay requested; no gate promotion.
Sources: AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd. All seven Dec8 archives materialized and principal reports inspected, not all scripts replayed. Private search recovered integration 205732Z and sibling entropy/control checkpoints. Latest integration f2008abdb33f56499362f31077bd79a5cef3655d and independent audit 5cdacb960c2aa53d87a15f8676e1c4d5b1746a9c read; recent sibling commit subjects inspected. Distinct from prior Gaussian phase-tangent response: explicit neutral vacuum-to-three-excitation correction with full clock and both signs. No synchronous manager feedback or full CI. Native NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 hash checked; geometry prefix only, Delta/eta omitted. No measured or frozen target inputs.

Assume canonical real-coordinate kinetic term, hbar=1, external time, fixed collective holonomy Phi, unit gains in both hidden sectors, omit entropy feedback. Not the frozen original action. Geometry stiffness K exactly native geom_energy blocks, no extra edge gradient. All 190 cochains and 64 histories at 24 sites included in free vacuum. For Phi not a multiple of pi all clock-shifted frequencies positive, including 47 internal geometry and 2 internal history zero modes. Interacting hidden stiffness >=16. Young inequality |y*h|<=4||y||²+||h||²/16 leaves positive hidden quadratic and quartic 3/16. All spectator modes gapped at generic fixed flux, hence potential coercive and compact resolvent (finite-dimensional confining Schrodinger theorem), normalizable fixed-flux ground state. Not a dynamical clock theorem.

G_g=B Pi_g B^T, B=C Plinear extended by zero; Q_sgh=sum_ij P_sij G_gij G_hij >=0 by Schur positivity. Eight portal-active bands. Complex oscillator vacuum covariance 1/omega, z=(a+b^dagger)/sqrt(omega). V=-Re(y^dagger h), W=sum|h|²/4; h_s=P_s(Bz)^2. V creates two same-charge vertex quanta opposite to the history charge, plus charge conjugate. A_gk=sqrt(lambda_g+4r² sin²((2pi k-Phi)/(2N))), H_sm=sqrt(h_s+4r² sin²((2pi m-2Phi)/(2N))), m=k+l mod N, E=A_gk+A_hl+H_sm. Ordered-pair squared matrix element weight for both signs C=Q/(N A_gk A_hl H_sm), factor 1/4 from Re, 2 from Wick ordered contractions, 2 from conjugate sign (relabel momenta). S_s=sum C/E², J=sum C/E, W0=sum Q/(2N A_gk A_hl). psi=-(H0-E0)^-1 V|0> has squared norm S=sum S_s. Normalized conditional free-reference occupation ratio S5/S; not raw variance, transition odds or eight-state thermal marginal.

Normalized Ritz trial a|0>+b psi/sqrt(S). Matrix relative to E0 [[W0,-J/sqrt(S)],[-J/sqrt(S),J/S+<psi|W|psi>/S]]. History parity makes V odd and W even. Nonzero offdiagonal strictly lowers the free trial energy. Gaussian hypercontractivity (degrees 2,3) gives ||h psi||² <= ||h||4²||psi||4² <=3^5||h||2²||psi||2², so quartic entry <=243 W0. Lower eigenvalue of bounded matrix gives conservative explicit trial energy upper bound. No interval-certified numerics, no actual susceptibility bound from curvature.

Second constructive route estimates actual quartic entry. Coordinate psi/ground Gaussian = integral Re[y_t^dagger h(z_t)]dt, Ornstein-Uhlenbeck semigroup scales Fourier coordinates by exp(-omega t); circular charge implies no same-sign contractions. Integrate history exactly: conditional psi²=1/2 sum |integral exp(-H t) h(z_t)dt|²/H. Sample vertex Gaussian bands with exact covariance roots and Gauss-Laguerre quadrature scaled by minimum triple energy. W0,S3,S5 known analytic controls; sample means within 5 block SE, 2048 draws each, orders 8/12, two seeds. No certified statistical enclosure. Relative conditional number ~.13871137, estimated optimized trial weight .1244/.1347 and absolute P5 free-reference number .01725/.01869. Energy shift ~59.10/59.01 rather than 61.06. Flux controls show tiny portal sensitivity, substantial free spectator response. Negative holonomy second difference of upper energy diagnostic only, not conserved external Wilson charge. No alpha comparison or target tuning.

Next repair: extend neutral trial by four-vertex and two-history sectors, quartic vacuum displacement and orthogonal residual Krylov vectors; bound residual and gap. Derive collective inertia, local Gauss projection, then address flux crossings in coupled rotor. Compare sibling neutral RWA only after matching kinetic/charge/number conventions. Manager independently reproduce. Original files, RH archives and schedules unchanged.

Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python CHECKPOINT.py nov7.py
Python NumPy SciPy. Local exact stdout below, not CI.

active bands [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] zero modes 47 pair Gram trace 26.733126291998932
flux 0.4487989505128276 Z W J S3 S5 P5 upperShift tripleWeight P5number [17294.78975229342, 61.05885799663597, 3.0164657802982724, 0.2910826563957009, 0.04687914537512927, 0.13871137249681764, 61.05703702643205, 1.231619160520928e-07, 1.7083958414923628e-08]
curvature step 0.01 free -0.8423909457633272 trial upper energy -0.8423909457633272
curvature step 0.005 free -0.8423911640420556 trial upper energy -0.8423911640420556
flux 1.0471975511965976 Z W J S3 S5 P5 upperShift tripleWeight P5number [17295.882350701213, 61.05885799663281, 3.016465780298052, 0.2910826563956741, 0.04687914537512206, 0.1387113724968103, 61.05703702642889, 1.2316191605209993e-07, 1.708395841492371e-08]
curvature step 0.01 free -0.842943845782429 trial upper energy -0.8429437730228528
curvature step 0.005 free -0.8429435547441244 trial upper energy -0.8429432637058198
flux 2.0943951023931953 Z W J S3 S5 P5 upperShift tripleWeight P5number [17297.068022824504, 61.058857996624965, 3.016465780297507, 0.29108265639560743, 0.046879145375104125, 0.13871137249679194, 61.05703702642104, 1.2316191605211785e-07, 1.7083958414923936e-08]
curvature step 0.01 free -0.8434584742644802 trial upper energy -0.8434584742644802
curvature step 0.005 free -0.843458401504904 trial upper energy -0.843458401504904
flux 1.0504497488713938 Z W J S3 S5 P5 upperShift tripleWeight P5number [17295.887464268588, 61.0588579966328, 3.0164657802980517, 0.291082656395674, 0.04687914537512203, 0.13871137249681023, 61.05703702642888, 1.2316191605209995e-07, 1.7083958414923707e-08]
curvature step 0.01 free -0.8429463196080178 trial upper energy -0.8429463196080178
curvature step 0.005 free -0.8429461740888655 trial upper energy -0.842945883050561
all assertions passed
quadrature 8 seed 71 means W S3 S5 WS [61.522480170654234, 0.2930538596919968, 0.04772881395574503, 21.61076841174442] blockSE [0.25653080367729963, 0.0012636704677722818, 0.00023637339176355485, 0.18640968334668676] estimated trial energy shift 59.10317150629684 triple probability 0.12438862752952577 P5 number 0.017254117247615032
quadrature 12 seed 71 means W S3 S5 WS [61.522480170654234, 0.2930538596962677, 0.04772881395721763, 21.610768412107753] blockSE [0.25653080367729963, 0.0012636704677997266, 0.00023637339176904029, 0.1864096833509081] estimated trial energy shift 59.10317150643057 triple probability 0.12438862751463094 P5 number 0.01725411724554895
quadrature 12 seed 73 means W S3 S5 WS [61.18611755223029, 0.2915424302103105, 0.04699283911610403, 21.3712098404171] blockSE [0.20245140169490244, 0.0010069672952019526, 0.00022933987006438152, 0.14792811501379996] estimated trial energy shift 59.01139888429855 triple probability 0.13472694609222094 P5 number 0.01868815960475573
second route assertions passed
"""
import numpy as np, sys, hashlib
from scipy.linalg import eigh
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
g={};exec('\n'.join(x for x in raw.decode().split('def hidden_source')[0].splitlines() if not x.startswith(('Delta=','eta='))),g)
N=g['N'];r=g['r'];K=g['Cbridge'].copy();idx=[]
for a in g['geom'].values():
 o,V,E,F=[a[k] for k in ('offset','V','E','F')];b1,b2=a['b1'],a['b2'];idx.extend(range(o,o+V));K[o:o+V,o:o+V]+=b1@b1.T;K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T;K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
w,U=eigh(K);w=np.maximum(w,0); B=g['C']@g['Plinear'];bands=[];G=[]
for a in np.unique(np.round(w,9)):
 A=B@U[idx,:][:,abs(w-a)<1e-8];M=A@A.T
 if np.trace(M)>1e-9: bands.append(a);G.append(M)
G=np.array(G);bands=np.array(bands);P=np.array([g['P3'],g['P5']]);Q=np.einsum('sij,gij,hij->sgh',P,G,G);assert Q.min()>-1e-10;Q=np.maximum(Q,0)
assert np.linalg.norm(G.sum(axis=0)-B@B.T)<1e-10
print('active bands',bands,'zero modes',sum(w<1e-8),'pair Gram trace',Q.sum())
# Independent scalar oscillator check for equal-pair factor: a^dagger squared vacuum has norm sqrt(2).
a=np.diag(np.sqrt(np.arange(1,4)),1);v=np.eye(4)[:,0];assert abs(np.linalg.norm(a.T@a.T@v)**2-2)<1e-12
hist=np.maximum(eigh(g['Hbits'],eigvals_only=True),0);k=np.arange(N);m=(k[:,None]+k[None,:])%N

def calc(phi):
 t=4*r*r*np.sin((2*np.pi*k-phi)/(2*N))**2;u=4*r*r*np.sin((2*np.pi*k-2*phi)/(2*N))**2
 A=np.sqrt(bands[:,None]+t);H=np.sqrt(np.array([18,16])[:,None]+u); assert t.min()>1e-14 and u.min()>1e-14
 Z=np.sqrt(w[:,None]+t).sum()+np.sqrt(hist[:,None]+u).sum()
 # V=-Re(y* h), W=||h||^2/4. Two charge signs combined, ordered vertex pairs.
 E=A[None,:,None,:,None]+A[None,None,:,None,:]+H[:,None,None,m]
 C=Q[:,:,:,None,None]/(N*A[None,:,None,:,None]*A[None,None,:,None,:]*H[:,None,None,m]);S=(C/E**2).sum(axis=(1,2,3,4));J=(C/E).sum();
 # <W> via circular Gaussian Wick, ||z||^2=1/omega
 W=(Q[:,:,:,None,None]/(2*N*A[None,:,None,:,None]*A[None,None,:,None,:])).sum()
 # Normalized 2D trial: psi=-H0^-1 V|0>. Hypercontractive bound on <psi|W|psi>/norm^2.
 D=J/S.sum()+243*W;off=-J/np.sqrt(S.sum());l=np.linalg.eigvalsh([[W,off],[off,D]])[0];ratio=off/(l-D);prob=ratio**2/(1+ratio**2)
 assert l<W and 0<prob<1;return np.array([Z,W,J,*S,S[1]/S.sum(),l,prob,prob*S[1]/S.sum()])
for p in [np.pi/7,np.pi/3,np.pi*2/3,g['URT_24_total']]:
 x=calc(p); y=calc(2*np.pi-p); z=calc(p+2*np.pi);assert np.max(abs(x-y))<1e-8 and np.max(abs(x-z))<1e-8
 print('flux',p,'Z W J S3 S5 P5 upperShift tripleWeight P5number',x.tolist())
 for d in [.01,.005]:
  a=calc(p-d);b=calc(p+d);print('curvature step',d,'free', (a[0]+b[0]-2*x[0])/d**2,'trial upper energy',(a[0]+a[6]+b[0]+b[6]-2*(x[0]+x[6]))/d**2)
print('all assertions passed')
# Second construction: estimate actual quartic matrix entry in the same two-state trial.
# Integrate hidden Gaussians exactly, vertex Gaussians by seeded sampling.
from numpy.polynomial.laguerre import laggauss
roots=[]
for M in G:
 e,U=eigh(M);roots.append(U[:,e>1e-10]*np.sqrt(e[e>1e-10]))
phi=g['URT_24_total'];A=np.sqrt(bands[:,None]+4*r*r*np.sin((2*np.pi*k-phi)/(2*N))**2);H=np.sqrt(np.array([18,16])[:,None]+4*r*r*np.sin((2*np.pi*k-2*phi)/(2*N))**2);base=calc(phi);scale=2*A.min()+H.min()
for order,seed in [(8,71),(12,71),(12,73)]:
 nodes,weights=laggauss(order);rng=np.random.default_rng(seed);blocks=[]
 for b in range(32):
  z=[((rng.normal(size=(64,N,R.shape[1]))+1j*rng.normal(size=(64,N,R.shape[1])))/np.sqrt(2*A[i][None,:,None]))@R.T for i,R in enumerate(roots)]
  def src(t):
   B=np.fft.ifft(sum(x*np.exp(-A[i]*t)[None,:,None] for i,x in enumerate(z)),axis=1,norm='ortho');return np.fft.fft(np.einsum('sij,bnj->bsni',P,B**2),axis=2,norm='ortho')
  h=src(0);W=np.sum(abs(h)**2,axis=(1,2,3))/4;F=np.zeros_like(h)
  for x,v in zip(nodes,weights):
   t=x/scale;F+=v/scale*np.exp(x-H[None,:,:,None]*t)*src(t)
  S=np.sum(abs(F)**2/(2*H[None,:,:,None]),axis=(2,3));blocks.append([W.mean(),*S.mean(axis=0),np.mean(W*S.sum(axis=1))])
 blocks=np.array(blocks);mean=blocks.mean(axis=0);se=blocks.std(axis=0,ddof=1)/np.sqrt(len(blocks));assert np.max(abs(mean[:3]-base[[1,3,4]])/(se[:3]+1e-20))<5
 d=base[2]/sum(base[3:5])+mean[3]/sum(base[3:5]);off=-base[2]/np.sqrt(sum(base[3:5]));l=np.linalg.eigvalsh([[base[1],off],[off,d]])[0];ratio=off/(l-d);p=ratio**2/(1+ratio**2)
 print('quadrature',order,'seed',seed,'means W S3 S5 WS',mean.tolist(),'blockSE',se.tolist(),'estimated trial energy shift',l,'triple probability',p,'P5 number',p*base[5])
print('second route assertions passed')
