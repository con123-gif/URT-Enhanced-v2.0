"""Exact Bargmann moments for a rationalized portal; no experimental input.
Rationalized model is a numerical approximation to native geometry until bounded.
"""
from conditional import *
from itertools import combinations_with_replacement
from fractions import Fraction
from math import factorial,prod
from scipy.integrate import quad
from scipy.linalg import eigh
Q=10**10
# Unit-norm proper complex Gaussian w; h_a = sum B_aij w_i w_j.
L=np.linalg.cholesky(C);M=geo.C@geo.I@L
B=np.einsum('af,fi,fj->aij',P,M,M)*np.sqrt(co)[:,None,None]
terms=[]
for a in range(8):
    terms.append({(1<<(4*i))+(1<<(4*j)):int(round(Q*B[a,i,j]*(1 if i==j else 2))) for i in range(8) for j in range(i,8)})
from functools import lru_cache
@lru_cache(None)
def fac(k):return prod(factorial((k>>(4*i))&15) for i in range(8))
def mul(p,h):
    z={}
    for k,v in p.items():
        if v:
            for l,u in h.items():
                if u:z[k+l]=z.get(k+l,0)+v*u
    return z
mom=[Fraction(1)];prev={():{0:1}}
for m in range(1,5):
    accum=0;curr={}
    for ix in combinations_with_replacement(range(8),m):
        z=mul(prev[ix[:-1]],terms[ix[-1]])
        if m<4:curr[ix]=z
        weight=factorial(m)//prod(factorial(ix.count(i)) for i in set(ix))
        accum+=weight*sum(v*v*fac(k) for k,v in z.items())
    prev=curr
    mom.append(Fraction(accum,Q**(2*m)*prod(range(8,8+2*m))))
    print('angular moment',m,float(mom[-1]),'exact fraction',mom[-1],flush=True)
# Gaussian and Radau proposal only; see interval certificate for verified bounds.
def fun(x):return quad(lambda u:u**7*np.exp(-u-x*u*u)/factorial(7),0,80,epsabs=2e-13)[0]
def gauss(mm):
    H=np.array([[float(mm[i+j]) for j in range(2)] for i in range(2)]);J=np.array([[float(mm[i+j+1]) for j in range(2)] for i in range(2)]);x=eigh(J,H,eigvals_only=True)
    w=np.linalg.solve(np.vander(x,2,increasing=True).T,np.array(list(map(float,mm[:2]))));return x,w
x,w=gauss(mom[:4]);lower=w@np.array([fun(t) for t in x]);print('Gauss nodes weights lower',x,w,lower,'a lower',pref*lower)
x,w=gauss(mom[1:]);w=w/x;upper=1-w.sum()+w@np.array([fun(t) for t in x]);print('Radau nodes weights upper',x,w,1-w.sum(),upper,'a upper',pref*upper)
print('radial Jensen',pref*fun(float(mom[1])))
eps=np.sqrt(8)*36/(2*Q);norm=np.linalg.norm(B.reshape(8,64));print('rounding only sphere error X <=',eps*(2*norm+eps),'a error <=',pref*72*eps*(2*norm+eps));print('not yet interval-certified geometry or radial quadrature')
import json
with open('moments.json','w') as f:json.dump({'moments':[str(x) for x in mom],'terms':[{str(k):v for k,v in a.items()} for a in terms],'L':L.tolist(),'P':P.tolist()},f)
