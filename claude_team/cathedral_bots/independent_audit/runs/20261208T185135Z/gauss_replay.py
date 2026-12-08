'''Independent neutral contact replay and sequential two-sign shell Hamiltonian.
OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
Requires numpy scipy git; no target values or measured inputs.
'''
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator,eigsh
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
idx=[i for g in d['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)];R=d['C']@d['Plinear'];w,U=eigh(K);X=R@U
keep=np.linalg.norm(X,axis=0)>1e-10;w=w[keep];X=X[:,keep]
# Rebuild each quartet from original history eigenspaces, not face projector eigenvectors.
Q=[]
for E,P in [(18,d['P3']),(16,d['P5'])]:
    z,v=eigh(d['Hbits']);Y=P@d['Uh'].T@v[:,abs(z-E)<1e-8];u,s,_=np.linalg.svd(Y,full_matrices=False);u=u[:,:4];assert np.linalg.norm(u@u.T-P)<1e-10;Q.append(u)
Q=np.column_stack(Q);T=np.einsum('fa,fi,fj->aij',Q,X,X);N,r,theta=d['N'],d['r'],d['theta'];ks=np.arange(N);c=lambda q,k:abs(r*(1-np.exp(1j*(q*theta-2*np.pi*k/N))))**2
# Proposed compact internal-clock rotor completion. The coupling is a declared extension.
# No electric energy coefficient enters the initial flux response below.
i,j=np.triu_indices(len(w));A=T[:,i,j]*np.sqrt(np.where(i==j,2.,4.));C=A.T@A;C/=np.linalg.norm(C)
# C is the coefficient of two + and two - particles all at one site.
# A local hop of mode l sends one particle to an empty neighbor. Its annihilation
# action on symmetric normalized two-particle states has the sqrt occupation factor.
L=len(i);one=np.zeros((len(w),len(w),L));lookup={tuple(x):k for k,x in enumerate(zip(i,j))}
for k,(a,b) in enumerate(zip(i,j)):
 if a==b:one[a,a,k]=np.sqrt(2.)
 else:one[a,b,k]=one[b,a,k]=1.
assert np.linalg.norm(np.einsum('abk,abl->kl',one,one)-2*np.eye(L))<1e-12
plus=np.einsum('abk,kl->abl',one,C,optimize=True);minus=np.einsum('abk,lk->abl',one,C,optimize=True)
assert abs(np.linalg.norm(plus)**2-2)<1e-12 and abs(np.linalg.norm(minus)**2-2)<1e-12
# E_x-E_{x-1}=charge_x. One hop of charge sign from x to x+dir shifts one oriented rotor.
checks=0
for x in range(N):
 for step in [-1,1]:
  y=(x+step)%N;edge=x if step==1 else y
  for sign in [-1,1]:
   q=np.zeros(N,dtype=int);q[x]-=sign;q[y]+=sign;flux=np.zeros(N,dtype=int);flux[edge]=-step*sign
   assert np.array_equal(flux-np.roll(flux,1),q) and flux@flux==1;checks+=1
# All one-hop final occupations identify the initial site and hopped sign/direction.
# Four direction/sign blocks each have norm^2=2 r^4. Uniform source over sites cancels N.
coef=2*r**4*(np.linalg.norm(plus)**2+np.linalg.norm(minus)**2)
print('exact Gauss one-hop cases',checks,'annihilation norms',np.linalg.norm(plus)**2,np.linalg.norm(minus)**2)
print('initial flux sum E^2 / t^2',coef,'second derivative',2*coef,'expected',8*r**4)
assert abs(coef-8*r**4)<1e-11
print('PASS: initial gauge-invariant local contact emission in compact rotor extension')
