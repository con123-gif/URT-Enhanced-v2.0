"""Independent D4 mirror calculation. No small-momentum replacement in the Fourier tests.
a=1. The free covariance is assumed to be the inverse of the mirror kernel."""
import numpy as np,itertools,sympy as s
from math import sqrt,acosh,pi
from pathlib import Path
import csv
I=np.eye(4)
N=np.array([(u*I[i]+v*I[j])/sqrt(2) for i,j in itertools.combinations(range(4),2) for u,v in itertools.product([-1,1],repeat=2)])
U=I-2*N[:,:,None]*N[:,None,:]
def L(q):return 24*I-np.einsum('...i,ijk->...jk',np.cos(q@N.T),U)
assert np.allclose(L(np.zeros(4)),12*I)
for q in [*I,np.array([1.,2.,3.,4.])]:
    assert np.allclose(np.einsum('i,ijk->jk',(N@q)**2/2,U),2*(I*(q@q)-np.outer(q,q)))
    assert np.isclose(np.sum((N@q)**2)/2,3*q@q)
print('all 24 bonds give a Proca expansion 12 I + 2(q^2 I - qq^T) to second order')
c,C=s.symbols('c C')
det=(5-2*c)*(5-2*C)+(1-c**2)*(C**2-1)
A=(6-c)/(1+c); B=(4-c)/(1-c)
assert s.simplify(det-(1-c*c)*(A-C)*(B-C))==0
print('D4 longitudinal determinant divided by 16:',s.factor(det))
u=acosh(2.5)
z=7*u/(4*sqrt(2.5**2-1))
print('m*a quadratic approximation',sqrt(6),'exact coordinate time',sqrt(2)*u,'exact bond time',2*acosh(sqrt(7)-1))
print('coordinate time coefficient of p^2 in E^2',z,'scalar 1')
for size in (256,1024,4096):
    w=np.arange(size)*2*pi/size
    cs=np.cos(w)
    # Coordinate time x4, spatial momentum sqrt(2)*pi/3 along x1
    M=L(sqrt(2)*(I[0]*pi/3+w[:,None]*I[3]))
    G=np.linalg.inv(M)[:,0,0]
    assert max(abs(G-(2/5)*(1/(11/3-cs)-1/(7-cs))))<2e-15
    # Time chosen along a nearest-neighbour relation instead, zero spatial momentum.
    e=N[-1]
    R=L(2*w[:,None]*e)
    Gt=e@np.linalg.inv(R)@e
    assert max(abs(Gt-1/(12+4*(cs-1)**2)))<2e-15
    assert np.max(abs(R[:,0,0]-(24-8*cs-4*cs**2)))<1e-12
    for label,g in [('spatial component axis time',G),('time component bond time',Gt)]:
        corr=np.fft.ifft(g).real
        H=corr[np.array([[2,3],[3,4]])]
        print(size,label,'C(2),C(3),C(4)',corr[2:5],'determinant',np.linalg.det(H))
        assert np.linalg.det(H)<-1e-10
    # Direct checks of both rest poles
    assert abs(L(1j*sqrt(2)*u*I[3])[0,0])<1e-12
    assert abs(L(2j*acosh(sqrt(7)-1)*e)[0,0])<1e-12
with open('dispersion.csv','w',newline='') as out:
    t=csv.writer(out);t.writerow(['p_a','scalar_Ea','mirror_transverse_Ea','mirror_other_pole_Ea','quadratic_Proca_Ea'])
    for q in np.linspace(0,pi*sqrt(2)*.49,201):
        x=np.cos(q/sqrt(2))
        scalar=sqrt(2)*acosh((5-2*x)/(2+x))
        m=sqrt(2)*acosh((6-x)/(1+x))
        n=sqrt(2)*acosh((4-x)/(1-x)) if q else ''
        t.writerow([q,scalar,m,n,sqrt(6+q*q)])
