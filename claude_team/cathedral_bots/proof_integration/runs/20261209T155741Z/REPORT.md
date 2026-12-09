# J1 — Gauge-gradient constraint algebra and common interacting active-ring measure
2026-12-09. Proof Integration → Independent Audit / Research Manager. Conditional result; no physical gate closure. RH paused.

## Provenance and assumptions
Manager handoff 151410Z (blob 51cb3b6e9d7dac66cff7059115951949c14a153d), OPEN_PROBLEMS 133500Z, STATE, PROGRAMME, RESEARCH_STATE, relevant registry excerpts; own 145836Z checkpoint (report 2d6f2e7ae55c54edb353b93fa487904e6e03d5a5); H2 154418Z (664c6372ad1e0ec2ef2ed991239e4bbbd8da4f82) and C1 151637Z (e6f6c9e9b79faa3c5d230c67649d29a4029f1a5f). B1 latest REPORT.md returned 404, not evidence of absent work. Principal reports in all seven Dec8 packages and Dec9 four-page excitation report/replay README inspected, not independently rerun. Pinned NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 at research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Geometry prefix only, stripping Delta and eta definitions. Explicit choices: equal unit gains, omit target-containing entropy feedback, dimensionless Euclidean exp(-S), N=24, inherited r=pi/e, compact temporal links. No measured inputs or fit. Physical clock, preparation and electromagnetic identification remain open.

## 1. Spatial gauge constraints
On each sphere B1 B2=0, ranks V-1 and F-1, E=V+F-2 imply ker(B2^T)=im B1^T. NOV7 curl-only edge stiffness has 45 complex gradient nulls, annihilated by static source/bridge terms. Actual D_theta z_j=z_(j+1)-exp(i theta_j)z_j changes under gradient shift s by D_theta s, hence kinetic action changes r² Re<Dz,Ds>+r²||Ds||²/2. Local shifts are NOT primitive gauge invariances. Covariantly constant shifts require trivial charge-one holonomy; no independent shift per slice. Compensator b_j in im B, D_theta z_j-b_j and b_j→b_j+D_theta s_j would fix this exactly, with b_j transforming by the endpoint phase. Integrating b over Euclidean measure and dividing by shift gauge volume removes gradient positions but changes the action.

In an explicitly conditional continuous canonical analogue, Q=p·Jx (charge rotations 1,2), T_a=p·a give {T_a,T_b}=0 and {Q,T_a}=T_(Ja). The 45 real translations alone do not close; closure has 90 real dimensions. With shift auxiliaries T_a=0 and Q=0 are first class on matter phase space (auxiliary primary momenta omitted); orthogonal gauge fixing leaves canonical brackets on remaining coordinates. Native gradient kinetic Hessian is nondegenerate, so these constraints cannot be appended silently. No nonzero discrete translation lattice is invariant under the entire continuous U(1) rotation, since its continuous orbit cannot stay in a discrete set. Simple lattice compactification does not identify NOV7 with Q161 Wilson links.

Even after conditional reduction, four complex flat modes survive: common vertex, common face, two history parity constants. Radial observables survive phase gauge; positive heat transfer/free kinetic energy has no L² ground along them. For a mass regulator m, t=N*2asinh(m/(2r)), residual flat determinants [cosh(t)-cos(q phi)]^-1 have two q=1 and two q=2 factors. Integrated divergence near zero scales t^-7, near pi t^-3; rescale phi/t and integrate rational factors, with integrable tails. A continuous positive bounded active partition factor leaves normalized zero holonomy concentration and relative pi weight O(t^4). Radial mass still escapes. No normalized full native vacuum or derived inertia.

## 2. Executable normalized active-ring measure
Conditional closed active ring at zero holonomy, not an open ground or real-time particle state. Uniform phase phi/N. K positive vertex stiffness, E native 50×8 harmonic isometry, R=C Iico, w=E^T v. Unitary Fourier mode dispersion d_q=2r²[1-cos(2pi m/N-q phi/N)], C_m=E^T(K+d_1)^-1 E on positive subspace. Vertex nulls annihilated by E. Integrate nonportal variables; w=IFFT(L_m u_m), L_m real Cholesky C_m, u independent standard normals in real and imaginary components. h_s=P_s[(R w)^elementwise2], A_s=mu_s+d_2 with mu=(18,16). Gaussian history integration gives
    Q(u,phi)=sum ||h_s||²/4 - sum <h_s,A_s^-1 h_s>/2
    dP_phi= exp(-Q)dGamma / E_Gamma[exp(-Q)].
Q≥(1/4-1/32)sum||h||²≥0, so all polynomial moments exist. Conditional history mean A_s^-1 h_s, complex covariance 2 A_s^-1. All 205 positive complex spectator and portal modes retained in Gaussian determinants. Distinct observables: bare source power, coherent conditional history power, total history coordinate power including noise 8 mean A_s^-1 per quartet/slice. None is a particle occupancy or event fraction.

F(phi)=-log Z_active(phi) gives F''(0)=F_free''(0)+E Q''-Var Q', E Q'=0 by conjugation. Differentiation justified by positive stiffness and polynomial derivative bounds. Free contribution sum q²/[cosh(NE_k)-1], E_k=2asinh(sqrt(k)/(2r)). Uneliminated active transfer is exp(-V/2), positive Gaussian convolution, exp(-V/2), with confining onsite potential by square completion, commuting with compact rotations. Thus Z_active(phi)=Tr(T^N exp(i phi Q_charge)) and F''(0)=E[Q_charge²]≥0. This is a temporal holonomy variance, not Q161 inverse electromagnetic coupling.

## 3. Executed results and controls
Split HMC exact Gaussian rotations and quartic kicks with Metropolis correction; four independent chains, steps .10/.07, 1000 proposals each, burn 200, 3200 retained. Directional gradient check; 2500 Gaussian control draws against exact Wick. First longer attempt timed out after three chains; shorter fixed-seed run restarted and all assertions passed, no tolerance relaxed. Source P5 share 0.15173037 (batch SE 0.00055792), coherent share 0.18096815 (0.00065041), total coordinate share 0.52171937 (0.00001425). Free Wick powers 7.65364481 and 1.06203723. Acceptance .991-.995; max ordinary split Rhat 1.00054. Batch size 50; no certified mixing. Curvature 0.00019218 ±0.00013838 (one batch SE); free value 1.181412210177773e-7. Two finite-difference steps agree but statistical uncertainty is not resolved; zero or near-free response not excluded. No laboratory validation, independent replay or physical gate closure.

## 4. Manager register and next step
R1-flat/J1 owner Proof Integration, checker Independent Audit/V1; B1/C1 inputs: derive map of Q161 pure-gauge shifts into native 190 cochains, compare source covariance and canonical momenta, account for temporal rotation and four residual flat modes. Closure: derive constraints rather than append, normalize full vacuum or justify physical observable quotient. J1-active: independently replay three moments and resolve charge variance by angular-momentum projected transfer, compare open and closed preparations. H1/E1 distinguish residence, amplitudes and events; T1 physical clock. C1 toron determinant and H2 replicated ground response different measures. No notification before independent manager validation.

## Reproduction
    git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u joint.py nov7.py
Python NumPy/SciPy. Exact executed code SHA256 6b3e9e3c259be7e9e06969dcce3546398c650922b0605ca40ea0be0d5ca3b7fa; stdout SHA256 2db08408def8bb68546d2698c3905ce047304742e7159467b20a30789a7df789. Last digits may vary by platform. Private full backup retains source and failed partial run.

## Exact executed joint.py

```python
"""J1: NOV7 flat shift test and target-free active ring interaction.
Python numpy/scipy. Usage: python joint.py nov7.py
Conditional unit gain, fixed 24 Euclidean links, no entropy feedback.
No physical-time, charge normalization or preparation inferred.
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
N=24;r=ns['r'];rng=np.random.default_rng(20261209)
G=ns['Cbridge'].copy(); ix=[]; grads=[]
for g in ns['geom'].values():
 o,v,e,f=(g[k] for k in ('offset','V','E','F'));b1,b2=g['b1'],g['b2']
 assert np.linalg.matrix_rank(b1)==v-1 and np.linalg.matrix_rank(b2)==f-1 and np.max(abs(b1@b2))==0
 G[o:o+v,o:o+v]+=b1@b1.T;G[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T;G[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=b2.T@b2
 ix+=list(range(o,o+v));U,s,_=np.linalg.svd(b1.T,full_matrices=False);B=np.zeros((190,v-1));B[o+v:o+v+e]=U[:,:v-1];grads.append(B)
B=np.column_stack(grads);P=B@B.T;K=G[np.ix_(ix,ix)];kv,V=eigh(K);kg=eigh(G,eigvals_only=True);kh=eigh(ns['Hbits'],eigvals_only=True)
assert B.shape==(190,45) and np.linalg.norm(G@B)<1e-12 and np.linalg.norm(B.T@B-np.eye(45))<1e-12
assert sum(abs(kg)<1e-9)==47 and sum(abs(kh)<1e-9)==2
print('complex edge gradients, residual geometry null, history null',45,sum(abs(kg)<1e-9)-45,sum(abs(kh)<1e-9))
# Local shift in the native temporal derivative, with exact compensator extension.
c=lambda shape:rng.normal(size=shape)+1j*rng.normal(size=shape)
z=c((N,190));s=c((N,45))@B.T;alpha=rng.normal(size=N);theta=rng.normal(size=N)
D=lambda z,theta:np.roll(z,-1,axis=0)-np.exp(1j*theta[:,None])*z
kin=lambda z,theta:r*r*np.linalg.norm(D(z,theta))**2/2
static=lambda z:np.einsum('ni,ij,nj->',z.conj(),G,z).real/2
res=abs(static(z+s)-static(z)); d=kin(z+s,theta)-kin(z,theta);pred=r*r*(np.vdot(D(z,theta),D(s,theta)).real+np.linalg.norm(D(s,theta))**2/2)
assert res<1e-9 and abs(d-pred)<1e-8 and abs(d)>1
b=c((N,45))@B.T;E=lambda z,b,t:r*r*np.linalg.norm(D(z,t)-b)**2/2
comp=abs(E(z+s,b+D(s,theta),theta)-E(z,b,theta));gauge=abs(E(z*np.exp(1j*alpha[:,None]),b*np.exp(1j*np.roll(alpha,-1)[:,None]),theta+np.roll(alpha,-1)-alpha)-E(z,b,theta));assert max(comp,gauge)<1e-8
print('static shift residual',res,'native temporal change',d,'prediction residual',abs(d-pred),'compensator shift/gauge residual',comp,gauge)
# Compact phase and only real translations do not form a closed algebra:
# real-coordinate J=[0,-I;I,0] sends a real shift into an independent imaginary shift.
R=np.vstack([B,np.zeros_like(B)]);JR=np.vstack([np.zeros_like(B),B]);assert np.linalg.matrix_rank(np.column_stack([R,JR]))==90
print('real shift rank, rotation closure rank',45,90)
# Fixed zero holonomy active field ensemble; eliminate positive history and all
# nonportal coordinates analytically. Fourier convention is unitary.
Eglob=ns['Eglobal']; C=ns['C']@ns['Iico'];proj=[ns['P3'],ns['P5']];mu=np.array([18.,16.]);vpos=kv>1e-9
assert np.linalg.norm(Eglob.T@V[:,~vpos])<1e-12
M=V[:,vpos].T@Eglob;vk=kv[vpos];freq=2*np.pi*np.arange(N)/N
ft=lambda x:np.fft.fft(x,axis=0,norm='ortho');it=lambda x:np.fft.ifft(x,axis=0,norm='ortho')
def disp(q,ph):return 2*r*r*(1-np.cos(freq-q*ph/N))
def prep(ph):
 d=disp(1,ph); cov=np.einsum('ai,ma,aj->mij',M,1/(vk[None,:]+d[:,None]),M)
 return np.linalg.cholesky(cov),1/(mu[:,None]+disp(2,ph)[None,:])
def calc(u,pr,gradient=False,observe=False):
 L,inv=pr;w=it(np.einsum('mij,mj->mi',L,u));f=w@C.T;h=np.stack([f*f@p for p in proj]);yf=np.stack([ft(h[j])*inv[j,:,None] for j in range(2)]);y=np.stack([it(yf[j]) for j in range(2)])
 Q=(np.vdot(h,h).real/4-np.vdot(h,y).real/2)
 assert Q>=-1e-10
 if observe:
  hp=np.sum(abs(h)**2,axis=(1,2))/N;yp=np.sum(abs(y)**2,axis=(1,2))/N;noise=8*inv.mean(axis=1)
  return np.r_[hp,yp,yp+noise]
 if not gradient:return Q
 # real-coordinate gradient: 2 Re <(h/2-y), P(f dw)>.
 gh=np.stack([(h[j]/2-y[j])@proj[j] for j in range(2)]).sum(axis=0)
 gw=2*(gh*f.conj())@C
 gu=np.einsum('mij,mi->mj',L,ft(gw))
 return Q,gu
pr=prep(0);u=c((N,8));v=c(u.shape);eps=1e-5;q,g=calc(u,pr,True);fd=(calc(u+eps*v,pr)-calc(u-eps*v,pr))/(2*eps);err=abs(fd-np.vdot(g,v).real)/max(1,abs(fd));print('gradient relative error',err,'initial Q',q);assert err<2e-7
# Split HMC: exact Gaussian rotation, quartic kicks, randomized integer steps.
# Uses only conditional model units, no physical target. Two fixed integration
# step controls, independent chains, batch errors, exact Metropolis correction.
def hmc(u,step,n):
 p=c(u.shape);p0=p.copy();q0,g=calc(u,pr,True);x=u.copy();cs=np.cos(step);sn=np.sin(step)
 p-=step*g/2
 for k in range(n):
  x,p=cs*x+sn*p,cs*p-sn*x
  q,g=calc(x,pr,True);p-=step*g*(.5 if k==n-1 else 1)
 de=q-q0+(np.vdot(x,x).real+np.vdot(p,p).real-np.vdot(u,u).real-np.vdot(p0,p0).real)/2
 return (x,True) if np.log(rng.uniform()) < -de else (u,False)
# Free active determinant derivative computed with closed ring identity.
# For stiffness k: determinant proportional cosh(N E)-cos(q phi).
free_curv=0.
for charge,ks in [(1,kg[kg>1e-9]),(2,kh[kh>1e-9])]:
 E=2*np.arcsinh(np.sqrt(ks)/(2*r));free_curv+=np.sum(2*charge**2*np.exp(-N*E)/(1-np.exp(-N*E))**2)
print('free active holonomy curvature',free_curv)
diffs=[.003,.001];pp=[(prep(d),prep(-d)) for d in diffs]
def obs(u):
 q=calc(u,pr);out=list(calc(u,pr,observe=True))
 for d,(a,b) in zip(diffs,pp):
  qp,qm=calc(u,a),calc(u,b);d1=(qp-qm)/(2*d);d2=(qp+qm-2*q)/d**2;out.extend([d1,d2-d1*d1])
 return out
# Independent Gaussian control gives source Wick formula at the same ring.
Cf=np.mean(pr[0]@pr[0].transpose(0,2,1),axis=0)
F=C@Cf@C.T;wick=np.array([8*np.trace(p@(F*F)) for p in proj]);free=np.array([calc(c((N,8)),pr,observe=True) for _ in range(2500)])
print('free source Wick',wick,'MC mean',free.mean(axis=0)[:2],'MC SE',free.std(axis=0,ddof=1)[:2]/np.sqrt(len(free)));assert max(abs(free.mean(axis=0)[:2]-wick)/(free.std(axis=0,ddof=1)[:2]/np.sqrt(len(free))))<5
# 4 chains; 200 burn, 800 retained transitions each; batch 50.
chains=[]
for ch,step in enumerate([.10,.10,.07,.07]):
 u=c((N,8));rows=[];acc=0
 for i in range(1000):
  u,a=hmc(u,step,int(rng.integers(round(.7/step),round(1.3/step)+1)));acc+=a
  if i>=200:rows.append(obs(u))
 arr=np.array(rows);chains.append(arr);print('chain',ch,'step',step,'accept',acc/1000,'means',arr.mean(axis=0),flush=True);assert acc/1000>.5
A=np.array(chains);flat=A.reshape(-1,A.shape[-1]);batches=A.reshape(4,-1,50,A.shape[-1]).mean(axis=2).reshape(-1,A.shape[-1]);avg=flat.mean(axis=0);se=batches.std(axis=0,ddof=1)/np.sqrt(len(batches));print('mean',avg,'batch SE',se)
# Rank-normalized Rhat not implemented; ordinary split Rhat for scalar observables.
Bch=A.reshape(8,-1,A.shape[-1]);n=Bch.shape[1];W=Bch.var(axis=1,ddof=1).mean(axis=0);Rhat=np.sqrt(((n-1)/n*W+Bch.mean(axis=1).var(axis=0,ddof=1))/W);print('split Rhat',Rhat);assert max(Rhat)<1.1
for i in [0,2,4]:
 f=avg[i+1]/sum(avg[i:i+2]);br=batches[:,i+1]/batches[:,i:i+2].sum(axis=1);print('P5 share index',i,f,'batch ratio SE',br.std(ddof=1)/np.sqrt(len(br)))
for i,d in enumerate(diffs):
 # Conjugation symmetry E Q'=0. Use this exact fact instead of noisy square.
 a=6+2*i;print('holonomy diff step',d,'active curvature',free_curv+avg[a+1],'batch SE',se[a+1],'odd mean',avg[a],'odd SE',se[a])
assert abs(avg[7]-avg[9])<1e-5
print('all assertions passed')
```

## Exact stdout

```text
complex edge gradients, residual geometry null, history null 45 2 2
static shift residual 3.637978807091713e-12 native temporal change 3013.784860256341 prediction residual 0.0 compensator shift/gauge residual 0.0 0.0
real shift rank, rotation closure rank 45 90
gradient relative error 9.731003171313631e-11 initial Q 38.88470270226618
free active holonomy curvature 1.181412210177773e-07
free source Wick [7.65364481 1.06203723] MC mean [7.69199845 1.06036227] MC SE [0.02970818 0.00478689]
chain 0 step 0.1 accept 0.993 means [3.44430358e+00 6.05347784e-01 8.34662108e-03 1.81126873e-03
 3.98627296e-01 4.34727696e-01 2.28365763e-03 3.99839370e-04
 2.28365765e-03 3.99842047e-04]
chain 1 step 0.1 accept 0.991 means [3.40498868e+00 6.07111008e-01 8.24434318e-03 1.81559395e-03
 3.98525018e-01 4.34732022e-01 1.02633830e-03 1.43459981e-04
 1.02633830e-03 1.43461726e-04]
chain 2 step 0.07 accept 0.995 means [3.39290656e+00 6.06885633e-01 8.21992534e-03 1.81746159e-03
 3.98500600e-01 4.34733889e-01 4.87922029e-03 1.89599330e-04
 4.87922031e-03 1.89601278e-04]
chain 3 step 0.07 accept 0.995 means [3.40620322e+00 6.21951416e-01 8.24887032e-03 1.86035333e-03
 3.98529545e-01 4.34776781e-01 1.28944425e-03 3.53438739e-05
 1.28944423e-03 3.53457344e-05]
mean [3.41210051e+00 6.10323960e-01 8.26493998e-03 1.82616940e-03
 3.98545615e-01 4.34742597e-01 2.36966512e-03 1.92060639e-04
 2.36966512e-03 1.92062696e-04] batch SE [9.30048149e-03 2.51728279e-03 2.33582154e-05 7.52858095e-06
 2.33582154e-05 7.52858095e-06 1.30085531e-03 1.38382790e-04
 1.30085531e-03 1.38382815e-04]
split Rhat [0.99972196 1.00053101 0.99974546 1.00044116 0.99974546 1.00044116
 1.00046421 0.99957971 1.00046421 0.99957971]
P5 share index 0 0.1517303716996158 batch ratio SE 0.0005579215846936894
P5 share index 2 0.18096815028008015 batch ratio SE 0.0006504079193089083
P5 share index 4 0.5217193651742558 batch ratio SE 1.4245516712224787e-05
holonomy diff step 0.003 active curvature 0.00019217877993693295 batch SE 0.00013838279042419074 odd mean 0.00236966511630493 odd SE 0.0013008553054538212
holonomy diff step 0.001 active curvature 0.00019218083755223096 batch SE 0.00013838281527799005 odd mean 0.002369665120161568 odd SE 0.0013008553109355582
all assertions passed
```
