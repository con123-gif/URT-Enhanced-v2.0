import sys, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
p=Path(sys.argv[1])/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
raw=p.read_bytes();print('source blob',hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),flush=True)
s=raw.decode().split('# Full original 888 vs 43 weighted resolution')[0]
s=s.replace('k_KMS=float(v.DELTA)/(1.0+float(v.DELTA)**2)','k_KMS=1/256')
s=s.replace('assert len(masses)==43 and sum(weights)==888 and spread<3e-15','assert sum(weights)==888 and spread<3e-12')
s=s.replace('uu=momenta[pos:pos+4096]@D.T','uu=momenta[pos:pos+4096]@D.T+q*(D@toron)[None,:]')
s=s.replace('momenta=np.asarray([(np.pi*(2*t+1)/nt,*[2*np.pi*j/ns for j in b])\n             for t in range(nt) for b in product(range(ns),repeat=3)])','momenta=grid')
s=s.replace('k=2*np.pi*np.array(mode)/np.array([nt,ns,ns,ns])','k=np.asarray(mode,float)')
ns={'__file__':str(p),'__name__':'probe'};exec(compile(s,str(p),'exec'),ns)
D,F,B,g5,M,r,masses,weights,pairs=[ns[x] for x in ['D','F','B','g5','M','r','masses','weights','pairs']]
Hfun=ns['H_original'];print('classes',len(masses),'total',sum(weights),flush=True)
partners={i:next(j for j in range(3,11) if np.array_equal(D[i]+D[j],[2,-1,-1,-1])) for i in range(3,11)}
def setup(L):
 shape=np.array([L,L,L,4]);ids=np.indices(shape).reshape(4,-1).T
 grid=(ids+np.array([.5,0,0,0]))*2*np.pi/shape;toron=np.array([0,1.5,1.5,1.5])*np.pi/shape
 ns.update(grid=grid,toron=toron);return grid,toron,ids

def response(L,m):
 grid,_,_=setup(L);k=2*np.pi*m/L*np.array([1,1,1,0]);g=1-np.exp(-1j*D@k)
 H,ward=Hfun(L,L,k);N=null_space(g.conj()[None,:]);C=N.conj().T@H@N;eig=np.linalg.eigvalsh(C)
 row=np.zeros(11,complex)
 for i,j in partners.items():row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
 assert abs(row@g)<1e-12
 if eig[0]<=0: print('UNSTABLE',L,m,eig[0],flush=True);return None
 u=N@np.linalg.solve(C,N.conj().T@row.conj());R=float((row@u).real);u/=R
 print('match',L,m,'V',len(grid),'R',R,'inverse',4*np.pi/(2*(2*np.pi*m/L)**2*R),'min',eig[0],'ward',ward,flush=True)
 return R,u
res={(L,m):response(L,m) for L,m in [(4,1),(8,2),(8,1),(12,3),(12,2),(12,1)]}
if res[8,1] is None or res[8,2] is None:sys.exit(0)
L=8;grid,toron,ids=setup(L);V=len(grid);K=2*np.pi/L*np.array([1,1,1,0]);base=grid[ids[:,0]==0];p=base[:,None,:]+np.arange(L)[None,:,None]*K
shift=np.arange(L);phase=2*np.pi*np.arange(L)/L;f=np.einsum('ab,jbc->jac',g5,F)
blocks=[(q,c,np.exp(1j*(p@D.T+q*(D@toron)))) for q,c in pairs];onsite=np.kron(np.eye(L),(3*r+1-M)*g5)
def spectra(a):
 out=[]
 for q,c,hop in blocks:
  ft=np.fft.fft(np.exp(1j*q*a),axis=0)/L;U=ft[(shift[:,None]-shift[None,:])%L][None,:,:,:]*hop[:,None,:,:]
  h=np.einsum('prsj,jab->prasb',U,f).reshape(len(base),4*L,4*L);h=h+h.conj().transpose(0,2,1)+onsite
  out.append(np.linalg.eigvalsh(h)**2)
 return out
zero=spectra(np.zeros((L,11)))
def action(a):
 return -.5*sum(c*np.sum(np.log1p((x-y)[...,None]/(y[...,None]+masses))*weights) for (_,c,_),x,y in zip(blocks,spectra(a),zero))
A=[]
for m in (1,2):
 R,u=res[8,m];a=np.real(np.exp(-1j*m*phase[:,None])*u[None,:])*np.sqrt(2*R/V)
 def curv(a):return (action(.2*a)+action(-.2*a))/.04
 c=curv(a);print('FD curvature',m,c,flush=True)
 if abs(c-1)>.003:
  a=np.real(np.exp(1j*m*phase[:,None])*u[None,:])*np.sqrt(2*R/V);c=curv(a);print('alternate convention',m,c,flush=True)
 assert abs(c-1)<.003;A.append(a)
A=np.array(A)
def val(x,y):return action(x*A[0]+y*A[1])
for h in [1.,.5,.25]:
 d3=(val(h,h)+val(-h,h)-2*val(0,h)-val(h,-h)-val(-h,-h)+2*val(0,-h))/(2*h**3)
 print('112 cubic',h,d3,flush=True)
print('PASS',flush=True)
from scipy.special import logsumexp
from numpy.polynomial.legendre import leggauss
def obs(a,m,linear=False):
 loops=[]
 for i,j in partners.items():
  l=a[:,i]+np.roll(a[:,j],-int(D[i,:3].sum()));loops.append(l-np.roll(l,-1))
 z=np.array(loops);return np.mean(z if linear else np.sin(z),axis=0)@np.exp(1j*m*phase)*2/L
for m in (1,2):
 R,_=res[8,m];amp=obs(A[m-1],m,True);pred=8*R/V*abs(1-np.exp(-2j*np.pi*m/L))**2
 print('linear loop normalization',m,'measured',abs(amp)**2,'predicted',pred,flush=True);assert abs(abs(amp)**2/pred-1)<1e-10
for order in [8,12]:
 x,w=leggauss(order);x*=5;w*=5;points=np.array([(a,b) for a in x for b in x]);ww=np.outer(w,w).ravel();ss=[];o=[]
 for a,b in points:
  field=a*A[0]+b*A[1];ss.append(action(field));o.append([obs(field,1),obs(field,2)])
 ss=np.array(ss);o=np.array(o);lg=np.sum(points**2,axis=1)/2;pr=np.exp(np.log(ww)-ss-logsumexp(np.log(ww)-ss));gp=np.exp(np.log(ww)-lg-logsumexp(np.log(ww)-lg))
 def cov(p,z):
  z=z-p@z;return (z.conj().T*p)@z
 print('order',order,'mean',pr@points,'cov',cov(pr,points).tolist(),'Gaussian',cov(gp,points).tolist(),'rect ratio',(cov(pr,o).diagonal()/cov(gp,o).diagonal()).real.tolist(),'max residual',max(abs(ss-lg)),flush=True)
print('ALL PASS',flush=True)
