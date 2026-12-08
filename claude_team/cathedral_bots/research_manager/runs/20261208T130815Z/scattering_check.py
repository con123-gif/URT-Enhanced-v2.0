#!/usr/bin/env python3
"""Independent numerical check of hidden-selector 124303Z Gram and threshold controls.
Use the original NOV7 shell incidence and projectors; conditional OCT28 tree vertex.
Run OPENBLAS_NUM_THREADS=1 python scattering_check.py native_nov7.py.
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from math import sqrt,pi
p=Path(sys.argv[1]); raw=p.read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={'__name__':'certificate','__file__':str(p)}; exec(raw.decode().split('# The same 64 histories')[0],d)
C=d['C']; L=d['ico']['b1']@d['ico']['b1'].T; ev,Q=np.linalg.eigh(L); masses=[5-sqrt(5),6,5+sqrt(5)]; X=[C@Q[:,np.isclose(ev,v)] for v in masses]
A=np.linalg.eigh(d['P3'])[1][:,-4:]; B=np.linalg.eigh(d['P5'])[1][:,-4:]
T=lambda a,i,j:2*np.einsum('fa,fi,fj->aij',a,X[i],X[j])
for j,t,sgn in [(0,2,-1),(2,0,1)]:
 S=np.einsum('aiz,bjz->abij',T(A,1,t),T(B,j,t)); U=np.einsum('ajz,biz->abij',T(A,j,1),T(B,1,1)); ss=np.sum(S*S); uu=np.sum(U*U); su=np.sum(S*U); gram=np.array([ss,uu,su]); expected=np.array([64+sgn*128*sqrt(5)/5,384/5-sgn*768*sqrt(5)/25,112/5]); assert np.max(abs(gram-expected))<1e-10
 det=ss*uu-su**2; assert abs(det-12032/25)<1e-9
 E=sqrt(18)+sqrt(6); s=E**2; ej=(s+masses[j]-16)/(2*E); pf=sqrt(ej**2-masses[j]); u=18+masses[j]-2*sqrt(18)*ej
 avg=np.sum((S/(s-masses[t])+U/(u-6))**2)/20; rate=pf*avg/(16*pi*E*sqrt(18)*sqrt(6))
 print('out',j,'Gram',gram,'det',det,'pf',pf,'avg',avg,'sigma*v',rate)
print('all assertions passed; numerical independent check, not exact derivation of tensor geometry')
