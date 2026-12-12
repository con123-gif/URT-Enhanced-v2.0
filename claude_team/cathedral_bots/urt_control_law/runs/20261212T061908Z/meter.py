"""Autonomous single-collision meter extension: fixed equal-bond hypothesis.
No external time gate, no fitted inputs. Incoming wave energy is preparation.
"""
import numpy as np
from scipy.sparse import diags,eye,kron,csr_matrix
from scipy.sparse.linalg import expm_multiply
r=np.pi/np.e;g=r*r;phi=(1+np.sqrt(5))/2;theta=2*np.pi/phi**2
N=24
def scattering(e,E):
 z=E-e;op=abs(z)<2*g;assert np.all(abs(abs(z)-2*g)>1e-12)
 G=np.empty(len(e),complex);G[op]=-1j/np.sqrt(4*g*g-z[op]**2);G[~op]=np.sign(z[~op])/np.sqrt(z[~op]**2-4*g*g)
 w=np.sqrt(-G[op].imag/len(e));R=-1j*g*np.outer(w,w)/(1-g*np.mean(G));T=np.eye(len(w))+R
 S=np.block([[R,T],[T,R]])
 assert np.linalg.norm(S.conj().T@S-np.eye(len(S)))<1e-12
 return op,R,T
for q in [1,2]:
 e=g*(2-2*np.cos(2*np.pi*np.arange(N)/N+q*theta));m0=np.argmin(e);m1=np.argmax(e)
 for m in [m0,0,m1]:
  for k in [.7,np.pi/2,2.4]:
   E=e[m]-2*g*np.cos(k);op,R,T=scattering(e,E);j=np.flatnonzero(op).tolist().index(m)
   out=abs(R[:,j])**2+abs(T[:,j])**2;pr=np.sum(abs(R[:,j])**2);inel=1-out[j];de=np.dot(out,e[op]-e[m])
   print('q,m,k,open,R,inelastic,dE_sys',q,m,round(k,6),op.sum(),pr,inel,de)
for q in [1,2]:
 S=np.roll(np.eye(N),1,axis=0);H=g*(2*np.eye(N)-np.exp(1j*q*theta)*S-np.exp(-1j*q*theta)*S.T)
 e,U=np.linalg.eigh(H);n=321;x=np.arange(n)-n//2
 Hd=diags([-g,-g],[-1,1],shape=(n,n),dtype=complex);p=np.zeros(N);p[0]=1;p0=np.zeros(n);p0[n//2]=1
 HH=kron(csr_matrix(H),eye(n))+kron(eye(N),Hd)+g*kron(diags(p),diags(p0));HH=HH.tocsr()
 k=np.pi/2;te=90/(2*g)
 for m in [0,N//2,N-1]:
  psi=np.exp(-(x+45)**2/(4*10**2)+1j*k*x);psi/=np.linalg.norm(psi);ini=np.kron(U[:,m],psi);en=np.vdot(ini,HH@ini).real
  out=expm_multiply(-1j*te*HH,ini).reshape(N,n);flat=out.ravel();en2=np.vdot(flat,HH@flat).real
  pr=np.sum(abs(out[:,x<0])**2);pn=np.sum(abs(U.conj().T@out)**2,axis=1);de=np.dot(pn,e-e[m]);op,R,T=scattering(e,e[m]);j=np.flatnonzero(op).tolist().index(m)
  print('packet q,m R,Rplane,inel,inelplane,dE,total drift',q,m,pr,np.sum(abs(R[:,j])**2),1-pn[m],1-(abs(R[j,j])**2+abs(T[j,j])**2),de,en2-en)
  assert abs(en2-en)<1e-9 and abs(np.linalg.norm(flat)-1)<1e-9
