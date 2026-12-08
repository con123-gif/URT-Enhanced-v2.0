#!/usr/bin/env python3
"""Native NOV7 flat mode census and regulated clock concentration.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py native_nov7.py
Requires numpy scipy sympy mpmath. Source prefix only; no frozen-state tests.
"""
import sys, hashlib
from pathlib import Path
import numpy as np
import sympy as sp
import mpmath as mp
p=Path(sys.argv[1]); raw=p.read_bytes(); print('native git blob',hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={'__name__':'certificate','__file__':str(p)}; exec(raw.decode().split('# The same 64 histories')[0],d)
K=d['Cbridge'].copy(); V=[]; E=[]; F=[]; edge_null=0
for name in d['names']:
 g=d['geom'][name]; o=g['offset']; v,e,f=g['V'],g['E'],g['F']; b1=sp.Matrix(g['b1'].astype(int)); b2=sp.Matrix(g['b2'].astype(int)); assert b1*b2==sp.zeros(v,f); assert b1.rank()==v-1 and b2.rank()==f-1
 edge_null+=e-b2.rank(); V.extend(range(o,o+v)); E.extend(range(o+v,o+v+e)); F.extend(range(o+v+e,o+v+e+f)); K[o:o+v,o:o+v]+=np.array(b1*b1.T,float); K[o+v:o+v+e,o+v:o+v+e]+=np.array(b2*b2.T,float); K[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=np.array(b2.T*b2,float)
 print(name,'edge null',e-b2.rank())
assert edge_null==45
# Ctop couples five constants, leaving exactly one common vertex and one common face.
L5=5*sp.eye(5)-sp.ones(5); assert L5.rank()==4
for inds in [V,E,F]: print('block size/nullity',len(inds),int(np.sum(abs(np.linalg.eigvalsh(K[np.ix_(inds,inds)]))<1e-9)))
Z=np.column_stack([d['U0']@np.ones(5),d['U2']@np.ones(5)])
assert np.linalg.norm(K@Z)<1e-10
assert np.linalg.norm(d['Plinear']@Z[V,0])<1e-12
assert np.sum(abs(np.linalg.eigvalsh(K))<1e-9)==47
w=np.array([[(-1)**((s&m).bit_count()) for s in range(64)] for m in range(64)],dtype=int).T
assert np.array_equal(d['Hbits'].astype(int)@w,w*np.array([2*m.bit_count()*(6-m.bit_count()) for m in range(64)]))
assert np.linalg.norm(w[:,[0,63]].T@d['Uh'])<1e-12
print('flat channel counts q=1:47 q=2:2; source decoupled')
mp.mp.dps=60; N=24
# det(L_q+eps I)=2(cosh(N arcosh(1+eps/2))-cos(q Phi))
for eps in [mp.mpf('0.01'),mp.mpf('0.000001'),mp.mpf('1e-12')]:
 for q in [1,2]:
  for phi in [mp.mpf('0'),mp.pi,mp.mpf('.719')]:
   lhs=mp.fprod([eps+2-2*mp.cos((2*mp.pi*j+q*phi)/N) for j in range(N)])
   rhs=2*(mp.cosh(N*mp.acosh(1+eps/2))-mp.cos(q*phi)); assert abs(lhs/rhs-1)<mp.mpf('1e-43')
print('18 determinant comparisons passed')
# Exact regulator factor, compare relative weight at pi with 0 and scaled profile.
for eps in [mp.mpf('1e-4'),mp.mpf('1e-8'),mp.mpf('1e-12')]:
 def logw(phi):
  c=mp.cosh(N*mp.acosh(1+eps/2)); return -47*mp.log(2*(c-mp.cos(phi)))-2*mp.log(2*(c-mp.cos(2*phi)))
 rr=(logw(mp.pi)-logw(0))/mp.log(10)
 x=mp.mpf(3); target=-47*mp.log(1+x*x/N**2)-2*mp.log(1+4*x*x/N**2)
 err=abs(logw(x*mp.sqrt(eps))-logw(0)-target)
 print('eps',mp.nstr(eps,4),'log10 W(pi)/W(0)',mp.nstr(rr,14),'scaled profile log error',mp.nstr(err,8))
 if eps==mp.mpf('1e-12'): assert err<mp.mpf('1e-8')
print('all assertions passed')
