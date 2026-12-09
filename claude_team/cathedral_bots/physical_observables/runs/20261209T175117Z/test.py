#!/usr/bin/env python3
# python test.py /path/to/native/nov7.py
import sys,hashlib
from pathlib import Path
import numpy as np
import sympy as S
p=Path(sys.argv[1]); assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
m={}; exec(compile(p.read_text().split('rng=np.random.default_rng')[0],str(p),'exec'),m)
rt=S.sqrt(5); phi=(1+rt)/2
w=S.Matrix([1,15,20,12,12]); a=S.Matrix([3,-1,0,phi,1-phi]); b=S.Matrix([5,1,-1,0,0]); g=S.Matrix([4,0,1,-1,-1]); sq=S.Matrix([15,3,0,0,0]); # Sym^2(5): chi(g^2) = 5,5,-1,0,0
sq[2]=0
inner=lambda x,y:S.simplify(sum(w[i]*x[i]*y[i] for i in range(5))/60)
assert inner(a.multiply_elementwise(b),g)==inner(sq,g)==1
print('A5 multiplicities 3x5 ->4, Sym^2(5)->4:',1,1)
R=m['C']@m['Plinear']; P=[m['P3'],m['P5']]; d=np.zeros(50); q0=d.copy(); q1=d.copy()
for name,sign in [('tetrahedron',1),('octahedron',-1)]:
 z=m['geom'][name]; v=z['v_offset']; d[v:v+z['V']]=sign*z['Pdip'][:,0]
d/=np.linalg.norm(d); z=m['geom']['dodecahedron'];v=z['v_offset']; x,y,z0=m['unitrows'](z['points']).T
q0[v:v+z['V']]=x*x-y*y; q1[v:v+z['V']]=x*x+y*y-2*z0*z0
assert abs(q0@q1)<1e-13 and abs(q1@q1/(q0@q0)-3)<1e-13
f=m['Eglobal'].T@d; print('native launch portal coordinates:',np.round(f,12).tolist()); print('even/odd norm ratio',np.linalg.norm(f[3:])/np.linalg.norm(f[:3]))
# Inversion parity on physical interface, rather than on tetrahedral vertices.
e=m['Eglobal']; do=e[:,:3]@f[:3]; de=e[:,3:]@f[3:]
cs=[float((2+rt)/3),float(rt-S.Rational(8,3))]
B=lambda x,y:np.array([2*p@((R@x)*(R@y)) for p in P])
for i,c in enumerate(cs):
 q=q0+c*q1; q/=np.linalg.norm(q); full=B(d,q); odd=B(do,q); even=B(de,q)
 assert np.linalg.norm(full-odd-even)<1e-13 and np.linalg.norm(odd[1])<1e-13 and np.linalg.norm(even[0])<1e-13
 assert np.linalg.norm(full[1-i])<1e-13 and np.linalg.norm(full[i])>.08
 print('setting',i,'c',c,'full',np.linalg.norm(full,axis=1),'pure odd',np.linalg.norm(odd,axis=1),'pure even',np.linalg.norm(even,axis=1))
 # Derivative in normalized shape; relative to same channel at its bright setting.
 derivative=B(d,q1/np.linalg.norm(q0+c*q1)-q*((q0+c*q1)@q1)/np.linalg.norm(q0+c*q1)**2)
 j=1-i; bright=q0+cs[j]*q1; bright/=np.linalg.norm(bright)
 slope=np.linalg.norm(derivative[j])/np.linalg.norm(B(d,bright)[j]); print('relative null slope per c',slope)
 # Four-state phase cycle cancels arbitrary constant and linear responses.
 rng=np.random.default_rng(205); L=rng.normal(size=(2,20,50)); bg=rng.normal(size=(2,20))
 def H(x):return np.array(m['hidden_source'](x))+np.einsum('ijk,k->ij',L,x)+bg
 half=(H(d+q)-H(-d+q))/2
 four=(H(d+q)-H(-d+q)-H(d-q)+H(-d-q))/4
 assert np.linalg.norm(four-full)<1e-12
 print('four-phase residual',np.linalg.norm(four-full),'two-phase linear contamination',np.linalg.norm(half-full))
 for eps in [.001,.01]:
  qeps=q0+(c+eps)*q1; qeps/=np.linalg.norm(qeps)
  leak=np.linalg.norm(B(d,qeps)[j])/np.linalg.norm(B(d,bright)[j]);print('shape error',eps,'relative leakage',leak)
# Generic independently symmetry-allowed C60 cubic couplings: output copies
# can carry different scalar complex gains, but a vector zero survives.
# Diamond control predicts phase doubling, not the C60/URT shape test.
print('quadratic optical CEP factors at pi/2 and pi:',np.exp(2j*np.array([np.pi/2,np.pi])).round(12))
print('PASS')
