"""Analytic midpoint jet for original Q161, no finite-k subtraction."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
root=Path(sys.argv[1]);src=root/'final_selection/charged_native/research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
print('Q161 sha256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
ns={'__file__':str(src),'__name__':'native_jet'};exec(compile(src.read_text().split('# Full original 888 vs 43 weighted resolution')[0],str(src),'exec'),ns)
D=ns['D'];r=ns['r'];M=ns['M'];mm=ns['masses'];ww=ns['weights'];T=np.eye(4);T[0,1:]=-.5;P=D@np.linalg.inv(T);N=null_space(P.T)
w=np.r_[np.ones(3),np.ones(8)/8];rr=np.r_[np.full(3,r),np.ones(8)];ix=np.r_[np.arange(2,5),np.ones(8,dtype=int)]
dirs=np.array([[1,0,0,0],[0,1,0,0],[1,2,3,4]],float);dirs/=np.linalg.norm(dirs,axis=1)[:,None]
def integrate(n,masses,weights):
 H0=np.zeros((11,11));jets=np.zeros((3,4,4));total=n**4
 for off in range(0,total,8192):
  i=np.arange(off,min(total,off+8192));p=np.array([i//n**3,(i//n**2)%n,(i//n)%n,i%n],float).T;p[:,0]+=.5
  u=(2*np.pi/n)*p@D.T;sn=np.sin(u);cs=np.cos(u);j0=sn*(w*rr);j1=cs*w;w0=cs*(w*rr);w1=-sn*w
  X=np.zeros((len(i),5));X[:,0]=3*r+1-M-cs@(w*rr);X[:,1]=sn[:,3:].mean(axis=1);X[:,2:]=sn[:,:3]
  E=np.sum(X*X,axis=1);R=1/(E[:,None]+masses);R2=R*R;R3=R2*R;R4=R2*R2
  a1=R@weights;a2=R2@weights;a3=R3@weights;a4=R4@weights
  xj=X[:,0,None]*j0+X[:,ix]*j1;xw=X[:,0,None]*w0+X[:,ix]*w1
  H0+=2*(xj.T*a2)@xj-(j0.T*a1)@j0;H0[3:,3:]-=(j1[:,3:].T*a1)@j1[:,3:];H0[np.arange(3),np.arange(3)]-=np.sum(a1[:,None]*j1[:,:3]**2,axis=0);H0[np.diag_indices(11)]-=np.sum(a1[:,None]*xw,axis=0)
  V=np.empty((len(i),4,5));V[:,:,0]=j0@P;V[:,:,1]=j1[:,3:]@P[3:];V[:,:,2:]=j1[:,None,:3]*P[:3].T[None,:,:];xv=np.einsum('pi,pai->pa',X,V);vv=V@V.transpose(0,2,1)
  for k,d in enumerate(dirs):
   v=P@d;X1=np.einsum('a,pai->pi',d/2,V);z=v*v/8;X2=np.column_stack((w0@z,w1[:,3:]@z[3:],w1[:,:3]*z[:3]))
   e1=2*np.sum(X*X1,axis=1);e2=np.sum(X1*X1+2*X*X2,axis=1);f2=np.sum(2*X*X2-X1*X1,axis=1)
   a=np.einsum('pi,pai->pa',X1,V);b=np.einsum('pi,pai->pa',X2,V)
   aa=e1*e1*a4-2*e2*a3;bb=e1*e1*a3-2*e2*a2
   jets[k]+=2*((xv.T*a2)@b+(b.T*a2)@xv-(a.T*a2)@a+(xv.T*aa)@xv)-np.einsum('p,pab->ab',f2*a2+bb,vv)
 H0*=64/total;jets*=64/total
 opt=np.linalg.eigvalsh(N.T@H0@N);eps=jets[1,0,0];b=jets[1,2,2];ele=jets[0,1,1]
 ward=max(np.linalg.norm(K@d) for K,d in zip(jets,dirs))
 return dict(n=n,eps=eps,b=b,ele=ele,static_inverse=4*np.pi*eps,photon_inverse=4*np.pi*np.sqrt(eps*b),optical_eigenvalues=opt.tolist(),zero_flat_residual=float(np.linalg.norm(H0@P)),jet_ward_residual=float(ward),jets=jets.tolist())
out=json.loads(Path(__file__).with_name('results.json').read_text()) if Path(__file__).with_name('results.json').exists() else []
for label,m,wt,grids in [('archived',mm,ww,[12,20,28,36]),('zero_hidden_mass',np.array([0.]),np.array([888]),[20,28])]:
 for n in grids:
  if len(sys.argv)>2 and label!=sys.argv[2]: continue
  row=integrate(n,m,wt);row['case']=label;old=next((r for r in out if r['n']==n and r['case']==label),None);
  if old is not None:
   assert np.max(np.abs(np.array(old['jets'])-np.array(row['jets'])))<1e-8;print('optimized agrees with original jet',flush=True)
  else: out.append(row)
  print(json.dumps({k:v for k,v in row.items() if k!='jets'}),flush=True);Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2))
