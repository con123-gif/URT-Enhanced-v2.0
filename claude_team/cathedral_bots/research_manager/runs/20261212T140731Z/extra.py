#!/usr/bin/env python3
# Run as python extra.py nov7.py in same dir as overlay.py
from pathlib import Path
exec(compile(Path(__file__).with_name('overlay.py').read_text(),'overlay.py','exec'))
for name,w in zip(names[:-1],W[:-1]):
    M=W[-1].T@w; T=M@M.T
    print(name,'overlap per ico face (unique rounded)',np.unique(np.round(M*np.sqrt(20/w.shape[1]),12)))
    print('  P3 return eigenvalues',np.linalg.eigvalsh(P3@T@P3)[-4:]);print('  P5 return eigenvalues',np.linalg.eigvalsh(P5@T@P5)[-4:])
    print('  hidden joint eigenvalues',np.linalg.eigvalsh((P3+P5)@T@(P3+P5))[-8:])
# Octahedron overlap is EXACT: its radial faces are the coordinate octants.
# Each ico face lies in one octant or crosses just one coordinate plane;
# in the latter case that reflection fixes the triangle setwise, dividing its
# spherical area equally. No numerical areas enter the matrix below.
import sympy as sp
from itertools import product
O=geom['octahedron'];oc=[tuple(np.sign(O['points'][f].sum(axis=0)).astype(int)) for f in O['faces']]
N=sp.zeros(20,8);bisected=0
for k,f in enumerate(ico['faces']):
    vs=ico['points'][f];allowed=[];mixed=[]
    for i in range(3):
        sgn={int(np.sign(x)) for x in vs[:,i]}-{0};assert sgn
        allowed.append(sorted(sgn))
        if len(sgn)==2:mixed.append(i)
    assert len(mixed)<=1
    if mixed:
        i=mixed[0];bisected+=1
        rawv=[raw(x) for x in vs]; reflected=[tuple(neg(z) if j==i else z for j,z in enumerate(v)) for v in rawv]
        assert set(rawv)==set(reflected)
    for x in product(*allowed):N[k,oc.index(x)]=sp.Rational(1,2**len(mixed))
assert np.max(abs(np.array(N,float)-(W[-1].T@W[2])*np.sqrt(20/8)))<1e-12
Cs=sp.Matrix(C.astype(int));As=sp.Matrix(A.astype(int));Ps=sp.eye(20)-Cs*(Cs.T*Cs).inv()*Cs.T;Ls=3*sp.eye(20)-As
P3s=Ps*(5*sp.eye(20)-Ls)/2;P5s=Ps*(Ls-3*sp.eye(20))/2;Ts=sp.Rational(2,5)*N*N.T
assert P5s*Ts==sp.zeros(20)
R3=P3s*Ts*P3s;assert R3.rank()==4
print('EXACT octa bisected ico faces',bisected,'unsplit',20-bisected)
print('EXACT octa P3 full charpoly',sp.factor(R3.charpoly().as_expr()),'trace',sp.trace(R3),'P5 exactly zero')
assert R3.charpoly().as_expr()==sp.Poly(R3.charpoly().gen**16*(R3.charpoly().gen-sp.Rational(2,25))**3*(R3.charpoly().gen-sp.Rational(2,5)),R3.charpoly().gen).as_expr().expand()
