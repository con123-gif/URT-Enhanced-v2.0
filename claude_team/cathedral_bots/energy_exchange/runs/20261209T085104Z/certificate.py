"""
NOV7 neutral on-shell annihilation, inverse production and polarization relaxation
20261209T085104Z — conditional construction, local execution, manager review requested.

PROVENANCE: AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE
dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd read. All seven requested Dec8
archives materialized; report openings inspected, hidden-exchange and original-action
relevant sections reread. Private title search no matches. Prior energy 135100Z,
065554Z (f986f0d36f5271e162cbdac2814736c8ff56d967), 075438Z
(e284e06e105fa3039bc2e550071ab12a01f4245e), manager 081615Z and
hidden_selector 084201Z (3435f6289871789050f6999b50ddf6df6809b743) read.
Extends the latter neutral off-shell pair calculation to on-shell full-band
continuum scattering; not the earlier positive-charge two-body decay.
Original NOV7 research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py blob
7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Only geometry prefix executed,
excluding Delta and eta. No target comparison, measured inputs, fitted constants,
RH work, source edits or schedule changes. Exhaustive archive/CI reconciliation incomplete.

CONSTRUCTION: Conditional canonical Lorentzian 3+1 kinetics, internal 24-clock,
equal stripped unit portal gains, omit rail-weighted entropy. Not derived native
kinetic identification or relative gain. Canonical complex fields z=sqrt(2)phi,
y=sqrt(2)chi give contact |P_h(R phi)^2|^2 and cubic
-sqrt(2)(chi†P_h(R phi)^2+h.c.). R=C Plinear, T_aij=sum_f Q_fa(RU)_fi(RU)_fj.
Identical-field derivative gives vertex 2sqrt(2)T/sqrt(24). Use all eight
source-active vertex eigenspaces, all clock modes, all hidden polarizations.
A_i(m)=lambda_i+2r²(1-cos(theta-2pi m/24)),
M_s(k)^2=mu_s+2r²(1-cos(2theta-2pi k/24)), mu=(18,16).
Opposite-charge conjugates carry opposite physical winding. Neutral parent pair
(s,t,k,-k) to atom pair (i,l,m,-m) has unique charge-compatible tree exchange
of virtual charged atom winding k-m. No direct parent contact at this order;
higher-order contact rescattering and loops omitted. Distinct outgoing charges.

At common COM E, p_h,p_v incoming/outgoing momentum magnitudes; E_a,E_b,E_i,E_l
constituent energies. t=M_s²+A_i-2E_a E_i+2p_h p_v cos(theta_sc).
Amplitude (common sign irrelevant)=(8/24) sum_{j,b} T_aib T_clb/(t-A_j(k-m)).
Gram of virtual-branch contractions retains interference and sums all polarizations.
All hidden masses exceed all active atom masses. If difference p_a-p_i were
nonzero future causal, p_l=p_b+(p_a-p_i) would be heavier than p_b, contradiction.
Past causal difference similarly conflicts with the lighter outgoing particle.
Zero difference requires equal masses. Hence t<0 at finite energy; no exchange
pole. Numerical tmax tested. Invariant phase space integral p_v/(4pi E);
flux 4 E_a E_b v_rel. For total polarization-summed angular mean C,
sigma v_rel= C p_v/(16pi E E_a E_b g_h), g_h=16. Reverse same amplitude,
interchange h,v, g_v=d_i*d_l. Rate in dilute box is coefficient divided by V;
V not selected here. 16/32-node quadrature and direct amplitude check.

COLLISION CLOSURE: At fixed E, zero total momentum/charge/winding, assume fast
angular and polarization mixing in each macrochannel. Only neutral two-body
conversion retained; Boltzmann shell model, not proven unitary kinetic limit.
h=(s,t,k), v=(i,l,m). F_hv=sigma v_h, R_vh=sigma v_v in unit-volume convention.
dot x_h=-sum_v F_hv x_h+sum_v R_vh x_v,
dot x_v=sum_h F_hv x_h-sum_h R_vh x_v. No reset, temperature or flux.
Each state has exact same E. Microcanonical radial density g p Ea Eb/E
from integrating delta(E-Ea-Eb); common factors cancel. pi_h F_hv=pi_v R_vh
exactly. For connected graph unique stationary pi; Dirichlet identity
d/dt sum pi(x/pi-1)^2=-2 sum_edges pi_h F_hv (x_h/pi_h-x_v/pi_v)^2
strict off equilibrium, exponential convergence with spectral gap.
Reservoir E times atom-pair probability, hidden E times parent probability;
sum E exactly. Neutral pair covariance directly measured. Not many-particle
gas, native autonomous coarse graining, or derived loss of correlations.

Three E chosen using min/max native masses and their difference, no target.
Threshold only P5, intermediate mixed, full all 96 hidden/1536 atom channels.
Three unequal equal-E starts converge in closure. Full P5 share .5285722584;
forward mean P3 pair coefficient 8.70668e-6 vs P5 3.93743e-7. Gap 1.9032e-11
in chosen rate convention; numerical not interval certified. Angular refinement
relative <=1.56e-9; TV at 20 gap-times 1.12e-9. P5 is majority, not depleted.
Intermediate share .628484; threshold share 1. No universal stationary odds.

DISTINCT COHERENT REPAIR: Flux-normalized s-wave amplitude at full E, two
native clock extrema, no chosen incoming polarization. B maps 64 neutral
initial quartet pair polarizations (33/35/53/55) to all atom pair outputs,
entries coherent angular average times sqrt(p_h p_v)/(8pi E). W=B†B is
Born s-wave loss Gram, not full S matrix or exact irreversible generator.
Cross-sector interference retained. Near-dark modes not exact kernels.
At k=18 slowest four P5 shares .50003,.97214,.97160,.97160; fastest four
.00785,.00785,.00785,.02281. k=6 similar; pure P3 minimum exceeds pure P5
maximum at both clocks. Numerical near-degenerate eigenbasis shares can vary.
No demonstrated P3-protected mechanism in these s-wave controls, not a theorem
about other partial waves, density-dependent rescattering or feedback.

NEXT constructive repair: add propagating neutral spectators coupling 1↔2
single-parent conversion to neutral pair blocks at exact energy with no reset.
Three/four-body recoil closure, derive angular/polarization mixing rather than
prescribe it. Use present full-band kernel as detailed-balance control.
Self-consistent drive/escape law must account for energy. Native time and
charge normalization, actual history population measurement, physical gate
closure and independent manager review all outstanding.

REPRODUCE: Python NumPy SciPy git.
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py
Exact local stdout:
masses [4.2438459827 4.0012783864] [4.8303823972 4.6187221288] max atom 3.7868541590406806 degree [5 3 3 8 3 3 3 3]
E 8.245124369088778 hidden/bath states 7 1536 tmax -0.405612705896496 mean rate by hidden type [(1, 1, 8.856028124799493e-07)]
stationary n3,n5 [0.           0.0024875938] P5 share 1.0 bath energy 8.234869109033337
E 8.245124369088778 hidden/bath states 7 1536 tmax -0.405612705896496 mean rate by hidden type [(1, 1, 8.856028124799495e-07)]
stationary n3,n5 [0.           0.0024875938] P5 share 1.0 bath energy 8.234869109033337
angular relative error 3.1345332376762043e-16
E 8.730259561833247 hidden/bath states 40 1536 tmax -0.18186217879568645 mean rate by hidden type [(0, 0, 1.5212589717004098e-05), (0, 1, 1.7981909492264844e-06), (1, 0, 1.7981909492264853e-06), (1, 1, 6.846761597395986e-07)]
stationary n3,n5 [0.0071071969 0.0120230702] P5 share 0.6284841774574033 bath energy 8.646753462976607
E 8.730259561833247 hidden/bath states 40 1536 tmax -0.18186217879568645 mean rate by hidden type [(0, 0, 1.52125897170041e-05), (0, 1, 1.798190949226486e-06), (1, 0, 1.7981909492264865e-06), (1, 1, 6.846761597395914e-07)]
stationary n3,n5 [0.0071071969 0.0120230702] P5 share 0.6284841774574033 bath energy 8.646753462976607
angular relative error 2.3620966966617764e-14
E 9.903332390751846 hidden/bath states 96 1536 tmax -0.07476575875095293 mean rate by hidden type [(0, 0, 8.706682824946624e-06), (0, 1, 1.0374302638832002e-06), (1, 0, 1.0374302638831998e-06), (1, 1, 3.9374263081567953e-07)]
stationary n3,n5 [0.0323358102 0.0362554231] P5 share 0.5285722584315282 bath energy 9.563691499363086
E 9.903332390751846 hidden/bath states 96 1536 tmax -0.07476575875095293 mean rate by hidden type [(0, 0, 8.706682827112137e-06), (0, 1, 1.0374302650129261e-06), (1, 0, 1.0374302650129257e-06), (1, 1, 3.937426346796722e-07)]
stationary n3,n5 [0.0323358102 0.0362554231] P5 share 0.5285722584315282 bath energy 9.563691499363086
angular relative error 1.55134435181906e-09
relaxation gap per volume 1.9032079876803587e-11 max exit / gap 486593.8914334926
gap*time 0 n3 [2.0000000000e+00 6.3882515637e-15 4.7550608085e-16] n5 [-2.8742751155e-16  2.0000000000e+00 -1.2435877606e-15] reservoir E [-8.1896912936e-15  1.0402166891e-12  9.9033323908e+00] cov35 [ 3.1492455170e-16 -1.2822422036e-14  1.9779834386e-16] max TV 0.9996641227216363
gap*time 1 n3 [0.0324799509 0.0324799635 0.0324799675] n5 [0.0364170678 0.0364170819 0.0364170864] reservoir E [9.5621773532 9.5621772209 9.5621771793] cov35 [0.0161162652 0.016116271  0.0161162728] max TV 0.004378681697796928
gap*time 5 n3 [0.0323368262 0.0323368262 0.0323368262] n5 [0.0362565618 0.0362565618 0.0362565619] reservoir E [9.5636808358 9.5636808357 9.563680835 ] cov35 [0.0160505331 0.0160505331 0.0160505331] max TV 3.1522970166224904e-05
gap*time 20 n3 [0.0323358103 0.0323358103 0.0323358103] n5 [0.0362554232 0.0362554232 0.0362554232] reservoir E [9.5636915207 9.5636915207 9.5636915207] cov35 [0.0160500641 0.0160500641 0.0160500641] max TV 1.1143841663525684e-09
ALL ASSERTIONS PASSED
coherent clock 18 s-wave loss min/max [5.5865177850e-14 1.3508451655e-05] slowest 4 P5 shares [0.5000327646 0.9721381655 0.971595006 0.971595006 ] fastest 4 P5 shares [0.0078517278 0.0078517278 0.0078517278 0.0228142503]
pure-sector min/max [(1.2783128578950886e-06, 1.3208693453009385e-05), (3.6590453989121316e-08, 6.691509910139372e-07)] coherent/offblock norm 3.915007416759349e-06
coherent clock 6 s-wave loss min/max [1.6485700808e-14 6.3117668279e-06] slowest 4 P5 shares [0.510012492  0.9584225138 0.9584225138 0.9584225138] fastest 4 P5 shares [0.0118479497 0.0118479497 0.0118479497 0.0348011966]
pure-sector min/max [(5.940311771540371e-07, 6.100835306874555e-06), (2.527637844889635e-08, 4.6166478807866376e-07)] coherent/offblock norm 2.216689286597179e-06
COHERENT ASSERTIONS PASSED
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import bmat, csr_matrix, diags
from scipy.sparse.linalg import expm_multiply, eigsh
from scipy.sparse.csgraph import connected_components
from numpy.polynomial.legendre import leggauss
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
D=ns['D']; idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]; w,U=eigh((D@D+ns['Cbridge'])[np.ix_(idx,idx)]); X=ns['C']@ns['Plinear']@U
blocks=[]
for i,x in enumerate(w):
 if not blocks or abs(x-w[blocks[-1][0]])>1e-8:blocks.append([i])
 else:blocks[-1].append(i)
blocks=[b for b in blocks if np.linalg.norm(X[:,b])>1e-8]; lam=np.array([w[b[0]] for b in blocks]); deg=np.array(list(map(len,blocks))); assert len(blocks)==8
Q=np.column_stack([eigh(ns['P'+str(s)])[1][:,-4:] for s in [3,5]]); T=np.einsum('fa,fi,fj->aij',Q,X,X)
N=ns['N'];r=ns['r'];theta=ns['theta'];n=np.arange(N)
A=lam[:,None]+2*r*r*(1-np.cos(theta-2*np.pi*n/N)); M=np.sqrt(np.array([18,16])[:,None]+2*r*r*(1-np.cos(2*theta-2*np.pi*n/N)))
assert np.min(M)>np.sqrt(A.max())
# Gram of virtual-branch amplitudes, summed over all initial/final polarizations.
G=np.empty((2,2,8,8,8,8))
for s in range(2):
 for t in range(2):
  for i,bi in enumerate(blocks):
   for l,bl in enumerate(blocks):
    V=[]
    for bj in blocks:
     a=T[4*s:4*s+4][:,bi][:,:,bj]; b=T[4*t:4*t+4][:,bl][:,:,bj]
     V.append(np.einsum('aiv,blv->abil',a,b).ravel())
    V=np.array(V);G[s,t,i,l]=V@V.T
assert np.max(abs(G-G.transpose(1,0,3,2,4,5)))<1e-10

def kin(E,a,b):
 e1=(E*E+a*a-b*b)/(2*E);e2=E-e1
 return e1,e2,np.sqrt(np.maximum(0,e1*e1-a*a))

def shell(E,order):
 x,wt=leggauss(order); wt=wt/2
 h=[(s,t,k) for s in range(2) for t in range(2) for k in n if E>M[s,k]+M[t,k]]
 v=[(i,l,m) for i in range(8) for l in range(8) for m in n if E>np.sqrt(A[i,m])+np.sqrt(A[l,m])]
 hv=np.array(h); vv=np.array(v); ss,tt,kk=hv.T; ii,ll,mm=vv.T
 ha,hb=M[ss,kk],M[tt,kk]; va,vb=np.sqrt(A[ii,mm]),np.sqrt(A[ll,mm]); he,hf,hp=kin(E,ha,hb); ve,vf,vp=kin(E,va,vb)
 hd=16*np.ones(len(h)); vd=deg[ii]*deg[ll]; C=np.zeros((len(h),len(v))); tmax=-np.inf
 for j,(s,t,k) in enumerate(h):
  # t-channel virtual charge-one momentum; opposite charge carries opposite winding.
  z=ha[j]**2+va**2-2*he[j]*ve
  slope=2*hp[j]*vp; tmax=max(tmax,np.max(z+slope)); assert np.max(z+slope)<1e-10
  den=z[:,None,None]+slope[:,None,None]*x[None,:,None]-A[:,(k-mm)%N].T[:,None,:]
  f=1/den; gg=G[s,t,ii,ll]
  C[j]=(8/N)**2*np.einsum('vqi,vij,vqj,q->v',f,gg,f,wt,optimize=True)
 assert C.min()>-1e-12; C=np.maximum(C,0)
 # Independently test amplitude sum for an individual polarization-summed channel.
 j=len(h)//2; z0=len(v)//3;s,t,k=h[j];i,l,m=v[z0];a0=ha[j]**2+va[z0]**2-2*he[j]*ve[z0]
 vs=[]
 for bj in blocks:
  a=T[4*s:4*s+4][:,blocks[i]][:,:,bj];b=T[4*t:4*t+4][:,blocks[l]][:,:,bj];vs.append(np.einsum('aiv,blv->abil',a,b))
 test=0
 for xx,ww in zip(x,wt):
  denom=a0+2*hp[j]*vp[z0]*xx-A[:,(k-m)%N]
  amp=sum(z/d for z,d in zip(vs,denom))*8/N;test+=ww*np.linalg.norm(amp)**2
 assert abs(test-C[j,z0])<1e-11
 # Rate per volume in natural units. Rows of F are hidden -> bath; R inverse.
 F=C*vp[None,:]/(16*np.pi*E*(hd*he*hf)[:,None]); R=C.T*hp[None,:]/(16*np.pi*E*(vd*ve*vf)[:,None]);
 ph=hd*hp*he*hf; pv=vd*vp*ve*vf; pi=np.r_[ph,pv];pi/=pi.sum()
 assert np.max(abs(ph[:,None]*F-pv[None,:]*R.T))<1e-10
 L=bmat([[ -diags(F.sum(1)),csr_matrix(R.T)],[csr_matrix(F.T),-diags(R.sum(1))]],format='csr')
 assert np.max(abs(np.asarray(L.sum(0))))<1e-10 and np.linalg.norm(L@pi)<1e-12
 assert connected_components(L,directed=False,return_labels=False)==1
 N3=np.r_[2-ss-tt,np.zeros(len(v))];N5=np.r_[ss+tt,np.zeros(len(v))];Renergy=np.r_[np.zeros(len(h)),np.full(len(v),E)]
 print('E',E,'hidden/bath states',len(h),len(v),'tmax',tmax,'mean rate by hidden type',[(s,t,float(np.mean(F.sum(1)[(ss==s)&(tt==t)]))) for s in range(2) for t in range(2) if np.any((ss==s)&(tt==t))])
 pop=np.array([N3@pi,N5@pi]);print('stationary n3,n5',pop,'P5 share',pop[1]/pop.sum(),'bath energy',Renergy@pi)
 return L,pi,N3,N5,Renergy,h,v,F,R,C

np.set_printoptions(precision=10);print('masses',M.min(axis=1),M.max(axis=1),'max atom',np.sqrt(A.max()),'degree',deg)
gap=M[0].min()-M[1].min(); energies=[2*M[1].min()+gap,2*M[0].min()+gap,2*M[0].max()+gap]
for E in energies:
 out=shell(E,16); fine=shell(E,32); C=out[-1]; CC=fine[-1];err=np.linalg.norm(C-CC)/np.linalg.norm(CC);print('angular relative error',err);assert err<1e-5
 L,pi,N3,N5,Renergy,h,v,F,R,C=fine
 if E==energies[-1]:
  # Reversible Markov closure: similarity to symmetric matrix and relaxation gap.
  H=diags(1/np.sqrt(pi))@L@diags(np.sqrt(pi));assert np.max(abs((H-H.T).data),initial=0)<1e-11
  # Dense symmetric eigensolve is stable for this small shell; two smallest decay rates.
  eig=eigh(H.toarray(),subset_by_index=[H.shape[0]-2,H.shape[0]-1],eigvals_only=True);g=-eig[0];assert g>0 and abs(eig[1])<1e-10
  init=np.zeros((len(pi),3));init[next(j for j,z in enumerate(h) if z[0]==z[1]==0),0]=1;init[next(j for j,z in enumerate(h) if z[0]==z[1]==1),1]=1;init[len(h),2]=1
  print('relaxation gap per volume',g,'max exit / gap',max(-L.diagonal())/g)
  # Use exact symmetric spectral evolution; energy is identical on every state.
  ev,U=eigh(H.toarray()); c=U.T@(init/np.sqrt(pi)[:,None]);
  for tau in [0,1,5,20]:
   y=np.sqrt(pi)[:,None]*(U@(np.exp(ev[:,None]*tau/g)*c));assert np.max(abs(y.sum(0)-1))<1e-8 and y.min()>-1e-9
   p3=N3@y;p5=N5@y;res=Renergy@y;hidden=E*(y[:len(h)].sum(0));cov=(N3*N5)@y-p3*p5
   assert np.max(abs(res+hidden-E))<1e-7
   print('gap*time',tau,'n3',p3,'n5',p5,'reservoir E',res,'cov35',cov,'max TV',np.max(np.abs(y-pi[:,None]).sum(0)/2))
  assert np.max(np.abs(y-pi[:,None]).sum(0)/2)<1e-5
print('ALL ASSERTIONS PASSED')
# Distinct coherent repair: neutral s-wave partial-wave annihilation at common E.
# Retain interference across all 64 initial quartet pairs, including mixed sectors.
# Test at the native minimum clock and a maximum-stiffness clock; no selected polarization.
E=energies[-1]; x,wt=leggauss(32);wt/=2
for k in [int(np.argmin(M[0])),int(np.argmax(M[0]))]:
 W=np.zeros((64,64)); Winc=np.zeros_like(W)
 for m in n:
  for i,bi in enumerate(blocks):
   for l,bl in enumerate(blocks):
    va,vb=np.sqrt(A[i,m]),np.sqrt(A[l,m]);ve,vf,vp=kin(E,va,vb)
    if E<=va+vb:continue
    cols=[]
    for s in range(2):
     for t in range(2):
      ha,hb=M[s,k],M[t,k];he,hf,hp=kin(E,ha,hb)
      den=ha*ha+va*va-2*he*ve+2*hp*vp*x[:,None]-A[:,(k-m)%N][None,:]
      d=wt@(1/den)
      amp=sum(dj*np.einsum('aiv,blv->ilab',T[4*s:4*s+4][:,bi][:,:,bj],T[4*t:4*t+4][:,bl][:,:,bj]) for dj,bj in zip(d,blocks))
      cols.append(amp.reshape(len(bi)*len(bl),16)*(8/N)*np.sqrt(hp*vp)/(8*np.pi*E))
    B=np.column_stack(cols);W+=B.T@B
 for j in range(4):Winc[16*j:16*j+16,16*j:16*j+16]=W[16*j:16*j+16,16*j:16*j+16]
 z,U=eigh(W); assert z.min()>-1e-12
 shares=(np.repeat([0,.5,.5,1],16)@(U*U)); groups=[np.arange(0,16),np.arange(48,64)]
 print('coherent clock',k,'s-wave loss min/max',z[[0,-1]],'slowest 4 P5 shares',shares[:4],'fastest 4 P5 shares',shares[-4:])
 print('pure-sector min/max',[(float(eigh(W[np.ix_(j,j)],eigvals_only=True)[0]),float(eigh(W[np.ix_(j,j)],eigvals_only=True)[-1])) for j in groups],'coherent/offblock norm',np.linalg.norm(W-Winc))
 assert np.linalg.norm(W@U-U*z)<1e-12
print('COHERENT ASSERTIONS PASSED')
