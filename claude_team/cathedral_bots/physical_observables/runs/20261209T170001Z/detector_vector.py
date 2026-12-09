import ast,hashlib,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,null_space
np.set_printoptions(precision=10,suppress=True)
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
tree=ast.parse(raw.decode().split('# For any 50-component complex vertex scalar')[0]);tree.body=[n for n in tree.body if not(isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))];s={};exec(compile(tree,'native','exec'),s)
p=s['points'];C=s['C'];P=np.stack([s['P3'],s['P5']]);F=C@s['Plinear'];faces=[tuple(np.flatnonzero(r)) for r in C];edges=[(i,j) for i in range(12) for j in range(12) if abs(np.linalg.norm(p[i]-p[j])-2)<1e-10];H=np.array([[int(i in f and j in f) for i,j in edges] for f in faces]);e,V=eigh(H@H.T);W=(V/np.sqrt(e))@V.T@H
B=np.stack([W.T@x@W for x in P]);U=np.concatenate([eigh(x)[1][:,-4:] for x in B],axis=1)
D=np.zeros(50)
for n,sign in [('tetrahedron',1),('octahedron',-1)]:
 g=s['geom'][n];D[g['v_offset']:g['v_offset']+g['V']]=sign*g['Pdip'][:,0]
D/=np.linalg.norm(D); d=F@D;g=s['geom']['dodecahedron'];x,y,z=s['unitrows'](g['points']).T
inputs=[]
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3]:
 Q=np.zeros(50);Q[g['v_offset']:g['v_offset']+g['V']]=x*x-y*y+c*(x*x+y*y-2*z*z);Q/=np.linalg.norm(Q);h=P.sum(0)@(2*d*(F@Q));inputs.append(W.T@h);print('fixed shape',c,'native amplitudes',[np.linalg.norm(a@h) for a in P])
def real(a):return np.concatenate([a.real,a.imag],axis=0)
def bases(R):
 Z=(U[:,:,None]*R[:,None,:]).transpose(0,2,1).reshape(180,8)
 T=np.tile(np.eye(3),(60,1));rot=np.cross(np.eye(3)[None,:,:],R[:,None,:]).transpose(0,2,1).reshape(180,3)
 assert np.linalg.norm(Z.T@Z-np.eye(8))<1e-12 and np.linalg.norm(Z.T@np.c_[T,rot])<1e-12
 return Z,null_space(Z.T),T,rot
def ampjac(q,R):
 M=q@R.T;A=np.exp(1j*M).mean(axis=1);J=(1j*np.exp(1j*M)[:,:,None]*q[:,None,:]/60).reshape(len(q),180)
 return A,J
def profile(J,N,Z):
 L=real(J);N=real(N);a,b,_=np.linalg.svd(N,full_matrices=False);keep=b>1e-10;a=a[:,keep];E=L@Z-a@(a.T@(L@Z));sv=np.linalg.svd(E,compute_uv=False);return sv,E,int(sum(keep))
angles=np.pi*np.arange(1,13)/24;az=2*np.pi*np.arange(32)/32;out=np.array([(np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)) for a in angles for b in az]);delta=out-[0,0,1]
for t in [1/4,1/3,2/5]:
 R=np.array([(1-t)*p[i]+t*p[j] for i,j in edges]);R/=np.linalg.norm(R[0]);Z,V0,T,rot=bases(R)
 for kr in [1.,3.,5.]:
  for n in [1,3]:
   q=kr*np.concatenate([np.roll(delta,k,axis=1) for k in range(n)]);A,J=ampjac(q,R)
   assert np.max(abs(J@T-1j*A[:,None]*q))<1e-12
   masks=np.repeat(np.eye(n),len(delta),axis=0);cal=A[:,None]*masks
   # arbitrary full-vector nuisance plus independently unknown constant complex reference gain per beam axis
   sv,E,rk=profile(J,np.c_[J@V0,cal,1j*cal],Z)
   L=real(J);sf=np.linalg.svd(L,compute_uv=False);print('t,kR,axes',t,kr,n,'full rank',sum(sf>1e-10),'nuisance rank',rk,'hidden min/max',sv[-1],sv[0],'rank',sum(sv>1e-10))
   if t==1/3 and kr==3 and n==3:
    # exact phase-ramp nuisance aliases translation, which is orthogonal to hidden basis
    sv2,E2,rk2=profile(J,np.c_[J@V0,cal,1j*cal,1j*A[:,None]*q],Z)
    print('translation ramp rank',rk2,'profile difference',np.linalg.norm(E2-E));assert np.linalg.norm(E2-E)<1e-8
    # all-q phase nuisance: odd channel purely imaginary, exact nonidentifiability where A != 0
    assert min(abs(A))>1e-10
    odd=J@Z[:,:4];even=J@Z[:,4:];print('phase calibration parity residuals',np.linalg.norm(odd.real),np.linalg.norm(even.imag),'min equilibrium amplitude',min(abs(A)))
    assert np.linalg.norm(odd.real)+np.linalg.norm(even.imag)<1e-12
    # finite doses, unknown tangential + radial nuisance, blind full least squares; reference exactly known for injection
    rng=np.random.default_rng(20261209);v=V0@rng.normal(size=172);v/=np.linalg.norm(v);print('nuisance injection norm',np.linalg.norm(v))
    def amplitude(displacement):return np.exp(1j*q@(R+displacement.reshape(60,3)).T).mean(axis=1)
    def retrieve(a):
     I=abs(a[None,:]+np.array([1,1j,-1,-1j])[:,None])**2;return (I[0]-I[2]+1j*(I[1]-I[3]))/4
    for k,u in enumerate(inputs):
     h=(u[:,None]*R).ravel();target=Z.T@h;w=h+v
     for dose in [.01,.02,.04]:
      ap=retrieve(amplitude(dose*w));am=retrieve(amplitude(-dose*w));obs=real((ap-am)/(2*dose));out=np.linalg.lstsq(L,obs,rcond=1e-10)[0];rec=Z.T@out;err=np.linalg.norm(rec-target);print('injection',k,dose,'target',np.linalg.norm(target[:4]),np.linalg.norm(target[4:]),'recovered',np.linalg.norm(rec[:4]),np.linalg.norm(rec[4:]),'hidden error',err);assert err<.005
print('PASS full vector detector and nuisance tests; no material response inferred')
# Independently identify the quartet multiplicity on physical C60 vector displacements.
# Rotational action via all oriented icosahedral face frames; no material force constants fitted.
R=np.array([(2*p[i]+p[j])/3 for i,j in edges]);R/=np.linalg.norm(R[0]);Z,V0,T,rot=bases(R)
from itertools import permutations
f0=list(faces[0]);G0=p[f0].T;perms=[];Gs=[]
for f in faces:
 for v in permutations(f):
  A=p[list(v)].T@np.linalg.inv(G0)
  if np.linalg.det(A)<0:continue
  assert np.linalg.norm(A.T@A-np.eye(3))<1e-12
  ix=np.argmin(np.linalg.norm((R@A.T)[:,None,:]-R[None,:,:],axis=2),axis=1)
  assert max(np.linalg.norm(R@A.T-R[ix],axis=1))<1e-12
  perms.append(ix);Gs.append(A)
assert len({tuple(a) for a in perms})==60
Pc=np.zeros((180,180));Pr=np.zeros((60,60));ch={}
for ix,A in zip(perms,Gs):
 o=next(k for k in [1,2,3,5] if np.linalg.norm(np.linalg.matrix_power(A,k)-np.eye(3))<1e-10);chi={1:4,2:0,3:1,5:-1}[o];ch[o]=ch.get(o,0)+1;S=np.eye(60)[:,ix];Pc+=chi*np.kron(S,A)/15;Pr+=chi*S/15
neg=np.argmin(np.linalg.norm(R[:,None,:]+R[None,:,:],axis=2),axis=1);J=np.eye(60)[:,neg];Jv=-np.kron(J,np.eye(3));
for sign,k in [(-1,0),(1,1)]:
 A=Pc@(np.eye(180)+sign*Jv)/2;B0=Pr@(np.eye(60)+sign*J)/2;h=Z[:,4*k:4*k+4]
 print('quartet parity',sign,'radial/full ranks',round(np.trace(B0)),round(np.trace(A)),'source containment residual',np.linalg.norm(A@h-h));assert round(np.trace(B0))==8 and round(np.trace(A))==24 and np.linalg.norm(A@h-h)<1e-12
 assert np.linalg.norm(A@A-A)<1e-12
print('rotation orders',ch)
# Conditional equal central-spring network: geometry fixes bonds but not the material law.
# Compare nearest shell alone and cumulative 2/3 shells; unit mass and unit stiffness.
DD=np.linalg.norm(R[:,None,:]-R[None,:,:],axis=2);shells=np.unique(np.round(DD[np.triu_indices(60,1)],10));K=np.zeros((180,180))
for a,dd in enumerate(shells[:3]):
 pairs=np.argwhere(np.triu(abs(DD-dd)<1e-9,1));
 for i,j in pairs:
  v=np.zeros((60,3));v[i]=(R[i]-R[j])/DD[i,j];v[j]=-v[i];v=v.ravel();K+=np.outer(v,v)
 res=[]
 for k in range(2):
  h=Z[:,4*k:4*k+4];res.append(np.linalg.norm(K@h-h@(h.T@K@h)))
 print('cumulative shells',a+1,'new bonds',len(pairs),'hidden mixing residual',res,'rigid residual',np.linalg.norm(K@np.c_[T,rot]));assert min(res)>1e-3 and np.linalg.norm(K@np.c_[T,rot])<1e-12
print('PASS quartet multiplicities and conditional spring mixing; mode selection not fixed by symmetry')
