#!/usr/bin/env python3
"""NOV7 native interacting clock transfer audit. Run: OPENBLAS_NUM_THREADS=1 python certificate.py native_nov7.py. Dependencies numpy, scipy, mpmath. No fitted or measured values; source's preinserted gains are not derived. Finite orbit quadrature is a structural control, not an estimate of the full integral."""
import sys, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
p=Path(sys.argv[1]); raw=p.read_bytes(); sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(); print('source blob',sha); assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={'__name__':'audit','__file__':str(p)}; exec(raw.decode().split('# The KMS state is a clean internal reference')[0],d)
N=d['N']; r=d['r']; assert N==24
# Native local action, using independent decomposition of the actual full_action.
K=d['Cbridge'].copy(); idx=[]
for name in d['names']:
 g=d['geom'][name]; o=g['offset']; v,e,f=g['V'],g['E'],g['F']; b1,b2=g['b1'],g['b2']; idx.extend(range(o,o+v))
 K[o:o+v,o:o+v]+=b1@b1.T; K[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T; K[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=b2.T@b2
E,U=eigh(K); F,W=eigh(d['Hbits']); Q=U[:,E>1e-9]; R=W[:,F>1e-9]; assert Q.shape==(190,143) and R.shape==(64,62)
def local(z,y):
 h3,h5=d['hidden_source'](z[idx]); delta=d['Delta']; b=d['Uh']@(h3+delta*h5)
 return (.5*np.vdot(z,K@z).real+.5*np.vdot(y,d['Hbits']@y).real+.25*(np.vdot(h3,h3).real+delta**2*np.vdot(h5,h5).real)-np.vdot(y,b).real+d['entropy_response'](h3,h5)['F'])
def rot(z,y,a): return z*np.exp(1j*a),y*np.exp(2j*a)
def link(z,y,z2,y2,a):
 z,y=rot(z,y,a);return .5*r*r*(np.vdot(z2-z,z2-z).real+np.vdot(y2-y,y2-y).real)
rng=np.random.default_rng(20261208); maxsplit=0.; maxrot=0.; maxgauge=0.
for trial in range(12):
 z=(rng.normal(size=(N,143))+1j*rng.normal(size=(N,143)))@Q.T/10
 y=(rng.normal(size=(N,62))+1j*rng.normal(size=(N,62)))@R.T/10
 a=rng.uniform(-np.pi,np.pi,N); b=rng.uniform(-np.pi,np.pi,N)
 v=np.array([local(x,h) for x,h in zip(z,y)]); alt=sum(v)+sum(link(z[j],y[j],z[(j+1)%N],y[(j+1)%N],a[j]) for j in range(N)); orig=d['full_action'](z,y,a)
 maxsplit=max(maxsplit,abs(orig-alt)); zg,yg=rot(z,y,b[:,None]); maxgauge=max(maxgauge,abs(orig-d['full_action'](zg,yg,a+np.roll(b,-1)-b)))
 maxrot=max(maxrot,max(abs(local(x,h)-v[j]) for j,(x,h) in enumerate(zip(zg,yg))))
assert maxsplit<1e-9 and maxrot<1e-10 and maxgauge<1e-9
print('12 native action splits max error',format(maxsplit,'.9g'),'onsite rotation',format(maxrot,'.9g'),'full gauge',format(maxgauge,'.9g'))
# Four independently chosen active source-containing states and their entire C24 rotation orbits.
# Use active native vertex source subspace rather than surrogate operators.
Z=[];Y=[];V=[]; sources=[]; L=24
for k in range(4):
 z=np.zeros(190,complex); z[idx]=d['Eglobal']@(rng.normal(size=8)+1j*rng.normal(size=8)); z*= (1.4+.35*k)/np.linalg.norm(z)
 h3,h5=d['hidden_source'](z[idx]); sources.append((np.linalg.norm(h3),np.linalg.norm(h5))); y=d['Uh']@(h3+d['Delta']*h5)/18
 for m in range(L):
  zz,yy=rot(z,y,2*np.pi*m/L);Z.append(zz);Y.append(yy);V.append(local(zz,yy))
Z=np.array(Z);Y=np.array(Y);V=np.array(V);assert min(min(x) for x in sources)>1e-8
# symmetric weighted transfer of actual nonlinear onsite action, unit inverse action scale (control only)
D2=np.sum(abs(Z[:,None]-Z[None,:])**2,axis=2)+np.sum(abs(Y[:,None]-Y[None,:])**2,axis=2)
T=np.exp(-.5*(V[:,None]+V[None,:])-.5*r*r*D2); evals=eigh(T,eigvals_only=True); assert min(evals)>-1e-10
T/=max(evals); TN=np.linalg.matrix_power(T,N)
# U shifts each orbit by one angle; Fourier block matrices independently built from orbit kernel.
rows=np.arange(len(Z)).reshape(-1,L); shift=np.roll(rows,-1,axis=1).ravel(); assert np.max(abs(T-T[np.ix_(shift,shift)]))<1e-12
B=np.array([[T[rows[i,0],rows[j,:]] for j in range(4)] for i in range(4)]); amps=[]
for m in range(L):
 block=np.einsum('ijk,k->ij',B,np.exp(2j*np.pi*m*np.arange(L)/L)); assert np.max(abs(block-block.conj().T))<1e-12
 es=eigh(block,eigvals_only=True); assert min(es)>-1e-10; amps.append(sum(es**N))
amps=np.array(amps); assert amps[1]>0
traces=np.array([np.trace(TN[:,np.roll(rows,-m,axis=1).ravel()]) for m in range(L)])
fft=np.array([sum(amps*np.exp(2j*np.pi*m*np.arange(L)/L)) for m in range(L)]); err=np.max(abs(traces-fft)); assert err<1e-12
assert np.all(traces[0]>traces[1:]); print('native nonlinear finite-orbit control: 96 nodes; 24 sectors; min eigenvalue',format(min(evals),'.9g'))
print('source norm minima P3,P5',np.min(sources,axis=0));print('charge-one coefficient / total',format(amps[1]/sum(amps),'.12g')); print('max trace-vs-Fourier error',format(err,'.9g')); print('Z(pi)/Z(0)',format(traces[12]/traces[0],'.12g'),'largest nonidentity ratio',format(max(traces[1:])/traces[0],'.12g'))
# No additive flat-sector gauge translations away from qPhi=0. Native clock matrix applied directly.
for a in [.17,.71,1.31]:
 for q in (1,2):
  angles=np.zeros(N);angles[-1]=a; eig=eigh(d['clock_laplacian'](angles,q),eigvals_only=True); assert min(eig)>0
  predicted=2-2*np.cos(q*a/N);assert abs(min(eig)-predicted)<1e-12
print('6 generic holonomy clock positive-definiteness controls passed')
print('all assertions passed')
