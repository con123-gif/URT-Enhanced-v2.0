"""Conditional canonical scalar NOV7 pair contact and continuum; no frozen weights."""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(z for z in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),s)
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];R=s['C']@s['Plinear'];w,U=eigh(K)
B=[];l=[]
for a in np.unique(np.round(w,8)):
 b=R@U[:,abs(w-a)<1e-7];
 if np.linalg.norm(b)>1e-9:B.append(b);l.append(w[np.argmin(abs(w-a))])
N=s['N'];r=s['r'];theta=s['theta'];n=np.arange(N);sh=lambda q:2*r*r*(1-np.cos(q*theta-2*np.pi*n/N))
x=np.sqrt(np.array(l)[:,None]+sh(1));ys=np.sqrt(np.array([18,16])[:,None]+sh(2));Q=np.column_stack([eigh(s['P'+str(j)])[1][:,-4:] for j in (3,5)])
T={(i,j):np.einsum('fa,fi,fj->aij',Q,b,c).reshape(8,-1) for i,b in enumerate(B) for j,c in enumerate(B)}
k=int(np.argmin(ys[0]));M=np.repeat(ys[:,k],4);terms=[]
for i in range(len(B)):
 for j in range(len(B)):
  for m in n:
   h=(k-m)%N;a,b=x[i,m],x[j,h];t=T[i,j]
   if np.linalg.norm(t)>1e-12:terms.append((a+b,abs(a-b),t@t.T))
a,b,g=map(np.array,zip(*terms));emin=a.min()
# ordered pair integral, same normalization as prior 183646Z shell
# J = F F^T * E / (2pi sqrt(M_i M_j)); F F^T is inclusive decay Gram

def J(E):
 fac=np.sqrt(np.maximum((E*E-a*a)*(E*E-b*b),0))*(E>a)/(16*np.pi**2*N*E**2)
 return np.einsum('i,iab->ab',fac,g)/np.sqrt(M[:,None]*M)
print('k,threshold,masses,terms',k,emin,M[::4],len(a))
print('on shell widths',*[np.trace(2*np.pi*J(M[i])[i:i+4,i:i+4])/4 for i in (0,4)])
for cutoff in (1.25,2.,4.):
 last=None
 for nodes in (64,128,256):
  z,w=leggauss(nodes);hi=cutoff*M[0];en=(hi+emin)/2+(hi-emin)*z/2;weights=(hi-emin)*w/2
  blocks=[];ener=[]
  for E,dE in zip(en,weights):
   val,u=eigh(J(E));assert val.min()>-1e-13;ok=val>1e-16;blocks.append(u[:,ok]*np.sqrt(val[ok]*dE));ener.extend([E]*sum(ok))
  C=np.concatenate(blocks,axis=1);ener=np.array(ener);D=np.diag(M);P=np.diag(ener);A=np.diag(M) # contact c=1/2, 2cM=M
  # Schur complement positive: A-M^-1 positive. Exact determinant lemma for dressed self-energy.
  assert np.min(M-1/M)>0
  results=[]
  for contact in (False,True):
   W=C.T@A@C if contact else np.zeros_like(P);H=np.block([[D,C],[C.T,P+W]])
   ev,U=eigh(H);u=U[:8];assert ev.min()>0
   zz=M[0]+.1j;L=(C/(zz-ener))@C.T
   S=np.linalg.solve(np.eye(8)-L@A,L) if contact else L
   exact=(u/(zz-ev))@u.T;pred=np.linalg.inv(zz*np.eye(8)-D-S);assert np.linalg.norm(exact-pred)<1e-10
   assert np.linalg.norm((u*ev**2)@u.T-D@D-C@C.T)<1e-9
   # below lowest open pair threshold: min eigenvalue vs quadrature edge
   obs=[]
   for t in (10,50,100):
    Upar=(u*np.exp(-1j*t*ev))@u.T
    pp=np.array([[np.linalg.norm(Upar[i:i+4,j:j+4])**2/4 for j in (0,4)] for i in (0,4)])
    assert abs(pp[0,1]-pp[1,0])<1e-12;obs.extend(pp.ravel())
   results.extend(obs)
   if nodes==256:print('cutoff,contact,minE,below threshold,contact norm,t=100 P',cutoff,contact,ev.min(),sum(ev<emin),np.linalg.norm(W),np.array(obs[-4:]))
  if last is not None:print('refinement',cutoff,nodes,np.max(abs(np.array(results)-last)))
  last=np.array(results)
 # independent exact finite-cutoff Euclidean spectral sum, contact regularization diagnostic
 for E in (0.,emin-.01):
  L=(C/(E-ener))@C.T;S=np.linalg.solve(np.eye(8)-L@A,L)
  assert np.linalg.eigvalsh((S+S.T)/2).max()<1e-10
  print('subthreshold E, bare self-energy norm, contact dressed norm',E,np.linalg.norm(L),np.linalg.norm(S))
print('PASS')
# Uniform no-bound-state certificate for the positive contact model:
# H-emin I Schur on parent gives P-emin I + C^T(A-(D-emin I)^-1)C.
print('uniform threshold margin',np.min(M-emin-1/M))
assert np.min(M-emin-1/M)>0
# UV behavior of fixed-z resolvent (not time propagation at huge cutoff).
Jinf=g.sum(0)/(16*np.pi**2*N*np.sqrt(M[:,None]*M));assert np.linalg.eigvalsh(Jinf).min()>0
print('UV Jinf eig',np.linalg.eigvalsh(Jinf))
zz=M[0]+.1j;z,w=leggauss(512)
for cut in (4.,100.,1e6,1e12):
 hi=np.log(cut*M[0]/emin);y=hi*(1+z)/2;E=emin*np.exp(y);L=sum(J(e)*e/(zz-e)*v*hi/2 for e,v in zip(E,w));S=np.linalg.solve(np.eye(8)-L@A,L)
 print('UV cutoff ratio, L norm, distance S to -A^-1',cut,np.linalg.norm(L),np.linalg.norm(S+np.diag(1/M)))
print('PASS UV')
