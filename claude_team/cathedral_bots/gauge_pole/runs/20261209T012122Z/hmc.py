"""Spectral force and preconditioned HMC of unchanged compact determinant."""
import sys,time
from pathlib import Path
from scipy.linalg import eigh
kap=float(sys.argv[3]);eps=float(sys.argv[4]);steps=int(sys.argv[5]);start=time.monotonic()
p=Path(__file__).with_name('volume.py');code=p.read_text().split('allrows=[]')[0]
code=code.replace('compressed(.005)','compressed(kap)').replace('[0 if nt==6 else 1]','[(0 if nt==6 else 1)+(2 if kap==0 else 0)]').replace('f"H{nt}.npy"','f"H{nt}_{kap}.npy"')
exec(compile(code,str(p),'exec'))
def force(a):
 val=0.;grad=np.zeros_like(a)
 for q,c in pairs:
  H=H0.copy();hop=signs[:,:,None,None]*np.exp(1j*q*a)[:,:,None,None]*F
  np.add.at(H,(ix,iy),hop);np.add.at(H,(iy,ix),hop.conj())
  e,U=eigh(H,check_finite=False,overwrite_a=True,driver='evd');den=e[:,None]**2+mm
  if np.min(den)<=0:raise FloatingPointError('singular action')
  val-=c*.5*np.sum(np.log(den)@w)
  W=(U*(e*((1/den)@w)))@U.conj().T
  grad-=2*c*np.real(np.sum(W[iy,ix]*(1j*q*hop),axis=(2,3)))
 return float(val),grad
Pdyn=P.copy();Pdyn[0]=np.eye(11)-D@np.linalg.solve(D.T@D,D.T)
Kd=Pdyn@K@Pdyn+np.eye(11)[None]-Pdyn
Ed,Ud=np.linalg.eigh(Kd);assert Ed.min()>0
massroot=Pdyn@((Ud*Ed[:,None,:]**.5)@Ud.conj().transpose(0,2,1))@Pdyn
massinv=Pdyn@np.linalg.inv(Kd)@Pdyn
assert np.max(abs(massroot@massinv@massroot-Pdyn))<1e-8
assert abs(np.trace(Pdyn[0]).real-7)<1e-12
move=lambda a:apply(Pdyn,a)
kin=lambda p:.5*np.sum(p*apply(massinv,p))
def leap(a,p,grad,step):
 p=p-.5*step*move(grad)
 for j in range(steps):
  a=a+step*apply(massinv,p);s,grad=force(a)
  p=p-step*(.5 if j==steps-1 else 1)*move(grad)
 return a,p,s,grad
rng=np.random.default_rng(81209+nt);a=a0+.01*rng.normal(size=a0.shape);s,g=force(a);assert abs(s-action(a))<1e-6
errs=[]
for i in range(6):
 v=rng.normal(size=a.shape);v/=np.linalg.norm(v);fd=(action(a+1e-5*v)-action(a-1e-5*v))/2e-5;errs.append(abs(fd-np.sum(g*v)))
assert max(errs)<.003;ward=np.linalg.norm(g-project(g))/np.linalg.norm(g);assert ward<1e-10
mom=apply(massroot,rng.normal(size=a.shape));b,p1,s1,g1=leap(a,mom,g,eps);aa,pp,_,_=leap(b,-p1,g1,eps)
rev=max(np.max(abs(a-aa)),np.max(abs(mom+pp)));assert rev<1e-6
print('force fd max',max(errs),'Ward relative',ward,'leapfrog reversal',rev,flush=True)
# Exact compact Stein control: constant tangent v=H^+ dX(0).
# X is periodic and gauge invariant; dX(v)-X*dS(v) has zero Haar-weighted mean.
controls=[]
for ph,weight,_,_ in obs:
 coeff=ph[:,None]*weight[None,:];j=np.zeros(a0.shape,complex)
 ii2=np.broadcast_to(ii,(V,len(ii)));jj2=np.broadcast_to(jj,(V,len(jj)));vv=np.broadcast_to(np.arange(V)[:,None],ii2.shape)
 np.add.at(j,(vv,ii2),coeff);np.add.at(j,(dst[:,ii],jj2),coeff)
 np.add.at(j,(dst[:,jj],ii2),-coeff);np.add.at(j,(vv,jj2),-coeff)
 assert np.linalg.norm(j.real-project(j.real))<1e-10 and np.linalg.norm(j.imag-project(j.imag))<1e-10
 vr=apply(np.linalg.inv(K),j.real);vi=apply(np.linalg.inv(K),j.imag)
 controls.append((coeff,vr,vi,curls(vr),curls(vi)))
 def Xfun(a):return np.sum(coeff*np.sin(curls(a)))
 for v in (vr,vi):
  num=(Xfun(a+1e-5*v)-Xfun(a-1e-5*v))/2e-5
  ana=np.sum(coeff*np.cos(curls(a))*curls(v));assert abs(num-ana)<1e-9
 assert abs(np.sum(j.real*vr)+np.sum(j.imag*vi)-obs[len(controls)-1][2])<1e-10

def controlled(a,g):
 out=[];c=curls(a)
 for coeff,vr,vi,cr,ci in controls:
  X=np.sum(coeff*np.sin(c));dr=np.sum(coeff.real*np.cos(c)*cr);di=np.sum(coeff.imag*np.cos(c)*ci)
  score=X.real*np.sum(vr*g)+X.imag*np.sum(vi*g)
  z=score-dr-di;out.extend([abs(X)**2-z,z,dr+di,score])
 return out
rows=[]
for chain in range(2):
 rng=np.random.default_rng(1901209+chain*100000+nt);center=(-1)**chain*a0;a=center.copy();s,g=force(a);rr=[];calls=1
 for it in range(N):
  if it%5==4:
   d=(it//5)%4;x=chart(a-center);t=coord(x,d);new=(t+(rng.uniform(-Ls[d]/2,Ls[d]/2) if rng.random()<1/16 else rng.normal(scale=sig[d])))%Ls[d];b=chart(x+(new-t)*directions[d])+center
   sb,gb=force(b);calls+=1;delta=sb-s
  else:
   mom=apply(massroot,rng.normal(size=a.shape));b,p1,sb,gb=leap(a,mom,g,eps);calls+=steps;delta=sb-s+kin(p1)-kin(mom)
  ok=np.log(rng.random())<-delta
  if ok:a,s,g=b,sb,gb
  rr.append([it,int(ok),delta,s-S0,*measure(a),*loops(a),*controlled(a,g)])
  np.save(base/f'stein_{nt}_{kap}_{eps}_{chain}.npy',np.array(rr))
  if it%8==7:print('chain',chain,'it',it+1,'calls',calls,'acc',np.mean(np.array(rr)[:,1]),'elapsed',time.monotonic()-start,flush=True)
 rows.append(np.array(rr)[N//4:])
raw=np.array(rows);print('retained',raw.shape,'acceptance',raw[:,:,1].mean(),flush=True)
for i,(_,_,v,k) in enumerate(obs):
 power=raw[:,:,4+6*i];print('power',k.tolist(),power.mean(),'chains',power.mean(axis=1).tolist(),'Gaussian',v,'finite_inverse',4*np.pi/(sum(k[1:]**2)*power.mean()),flush=True)
 for block in (4,8,16):
  if power.shape[1]>=2*block:
   z=power[:,:power.shape[1]//block*block].reshape(2,-1,block).mean(axis=2).ravel();print('block',block,'se',z.std(ddof=1)/np.sqrt(len(z)),flush=True)
nl=len(loops(a0));print('loops',raw[:,:,4+6*len(obs):4+6*len(obs)+nl].mean(axis=(0,1)).tolist(),flush=True)
for i in range(len(obs)):
 offset=4+6*len(obs)+nl+4*i;rawpower=raw[:,:,4+6*i];corrected=raw[:,:,offset];z=raw[:,:,offset+1]
 print('Stein raw/corrected/control',rawpower.mean(),corrected.mean(),z.mean(),'corrected chains',corrected.mean(axis=1).tolist(),'variance_ratio',rawpower.var(ddof=1)/corrected.var(ddof=1),flush=True)
 for block in (4,8,16):
  if rawpower.shape[1]>=2*block:
   def se(x):
    v=x[:,:x.shape[1]//block*block].reshape(2,-1,block).mean(axis=2).ravel();return v.std(ddof=1)/np.sqrt(len(v))
   print('Stein block',block,'raw_se',se(rawpower),'corrected_se',se(corrected),'zero_mean_control_se',se(z),flush=True)

# # Gauge-pole constructive checkpoint 20261209T012122Z
# Conditional numerical result for manager independent reproduction, not promoted. No physical gate closure, no RH work.
# Source: extract preceding bundle at commit e4e3c00424ab64ecfe605f3b7f365ab2c9661002, claude_team/cathedral_bots/gauge_pole/runs/20261208T232053Z/certificate_bundle.py into a new directory; place this file as hmc.py. Same native.npz SHA256 645a2054d05b628f9077c83b7c7ddb558f3a023741f2a379a98f8ea217a69f5a, volume.py, vacuum.py and results.json. Q125 888 modes, numerical degeneracy compression, actual Q96 charge registry, no bare action, no new physical coefficient. History multipliers 0 and .005 are controls, not derived.
# Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd. Read prior two private lane ZIPs and original hidden_exchange/native_charge package; other six named packages were reviewed by the previous run, not all reopened this run. Read sibling physical_observables report e79e010c711f5edd42acb4b4fb4314fd17614ad9 and manager bundle header d712eceedc0e550f352fce9bc063ba7e665ecd92; spectral normalization score correction is prior sibling idea, instantiated here with actual full compact action and exact analytic force. No claim of independent review, CI, full historical retrieval, or novel Stein identity.
# DERIVATION: S(A)=-sum_q c_q/2 sum_m w_m Tr log(h_q(A)^2+m). Derivative -sum_q c_q Tr [h_q (h_q^2+m)^(-1) dh_q] summed over m. Both Hermitian link orientations included; no eigenvector derivative needed by spectral trace calculus. The Ward gradient is transverse since local gauge conjugation preserves spectrum. At fixed positive nonflat Hessian, on transverse subspace (remove four harmonic torons at zero Fourier momentum, retain seven optical uniform directions) use Kd=Pdyn K Pdyn+I-Pdyn, momentum Gaussian covariance Pdyn Kd Pdyn and kinetic inverse Pdyn Kd^-1 Pdyn. Leapfrog has unit Jacobian and momentum-flip inverse on its affine leaves, equivariant under lattice gauge shifts and compact winding shifts. Exact Hamiltonian Metropolis acceptance leaves Haar-weighted determinant measure invariant. Toron shifts are symmetric periodic mixtures on four circles with exact action acceptance. These fixed component kernels preserve measure; not proof of global equilibration. Initial trial froze all 11 uniform directions, leaving seven optical directions untreated; corrected projection, then executed both controls. Long k=0 preliminary trial interrupted; final complete shorter control runs below.
# STEIN: X is the prior periodic gauge-invariant Fourier curl observable, complex in general. For v constant tangent, integral over compact torus d_v(O exp(-S))=0, hence E[O d_v S-d_v O]=0. The determinant density is smooth periodic including zeros since c_q and mass multiplicities are integers and c_q even; dS used only away from zeros. Thus power estimator |X|^2 - (Re X d_vR S + Im X d_vI S - d_vR Re X - d_vI Im X) is exactly unbiased under equilibrium. Choose vR,I = H^+ gradients of real and imaginary X at nonflat saddle, fixed independently of samples. For linear Gaussian theory corrected estimator identically equals j^*H^+j. At nonzero momentum translation invariance gives E X=0, so this measures connected power in the stipulated finite ensemble. Gauge invariance and periodicity exact; no linearized measure substituted. This is not the exact charge-one Wilson pole; it is a high-momentum finite diagnostic. Need small k, growing volumes, verified mixing and native selection of history scale and physical vacuum measure. Step size .18, steps 5, seeds, starts and burn-in are algorithmic choices. No empirical alpha used.
# REPRODUCE: NumPy/SciPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u hmc.py 6 96 .005 .18 5 ; repeat 6 96 0 .18 5. Run from separate extracted directory. Raw arrays saved on each step. Executed in sandbox. Original code body SHA256 944bc2ee2cf1ce7fc0996ff94ed90335528112f2e000c4f34f26f4112aee7d58 (before appending these notes).
# EXACT CAPTURED SUMMARY (floating-point, not interval proof):
# k=.005: force fd max 3.426747253243434e-05, Ward relative 6.4784771067666485e-15, leapfrog reversal 5.284661597215745e-12.
# retained (2,72,20), acceptance .8958333333333334, 405 force calls per chain including initialization; high mode [pi,pi,pi,0].
# raw power .00023170151938697783, chain powers [.0002475566035703206,.00021584643520363504], Gaussian .00024231746561740518.
# Stein power .00023872331084076243, control mean -7.021791453784636e-06, corrected chains [.0002380781002936262,.00023936852138789865], variance ratio 8682.044001334854.
# block4 raw SE 3.2760325200907325e-05, corrected SE 3.475496632785844e-07; block8 raw 3.518707137313398e-05, corrected 3.0243177223381414e-07; block16 raw 3.4221212763927255e-05 corrected 3.562079725126639e-07.
# loops [.9912848392833806,.9912391768755214,.9911858553913027,.9829165582210764,.9824662334620595,.9829505714751741].
# k=0: force fd max .00010722003126062418, Ward relative 4.777259767210677e-15, reversal 4.007461029686965e-12. retained (2,72,20), acceptance .9027777777777778, 405 calls per chain.
# raw power .00023128533069394387, chains [.00024724222950814085,.00021532843187974693], Gaussian .0002418546505165557.
# Stein power .00023832683743064888, control mean -7.041506736704987e-06, corrected chains [.00023768717726842793,.00023896649759286976], variance ratio 8851.589343983287.
# block4 raw SE 3.2707571297278545e-05 corrected 3.48168085671871e-07; block8 raw 3.5118891646403784e-05 corrected 3.084949511137513e-07; block16 raw 3.414294603850507e-05 corrected 3.7770610928013585e-07.
# loops [.9913011551201762,.991253884612826,.9912030386050689,.9829492986094674,.9824958738531944,.9829831333870005].
# Diagnostic inverse from corrected power 2666.7683609340984 and 2671.204717147444 respectively. No physical alpha claim. Block errors only short-chain internal precision, not global sampling guarantees. Common seed intentionally matches control trajectories; no independent comparison of history effects. Cost per force exceeds action-only sampler; no ESS/s benchmark yet. Next repair: cheaper deterministic spectral force approximation as proposal only, exact endpoint accept, compute Stein score on retained samples; move to 8x4^3 and static low k and charge-one Wilson loops. Manager independent validation required.
# 
