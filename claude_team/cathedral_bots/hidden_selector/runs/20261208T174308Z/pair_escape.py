"""Local stationary parent loss/escape benchmark; rates from moving.py run.
This is an irreversible reduced kinetics, not a physical hidden gate closure.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# Native stripped rates from earlier certificate (not measured or fitted).
Gamma3=0.007544745622543369;Gamma5=0.0005987911779443971
sv=1.613731761047607e-9
# For stationary parents, opposite signs locally equal; products escape.
# n'= -Gamma n -sv n^2. Integrated decays = (Gamma/sv)log(1+sv*n0/Gamma).
# dimensionless peak opacity A=sv*N/(Gamma*(2*pi)^1.5*sigma^3).
def fraction(A):
    # Stable loss fraction: 1-log(1+a)/a; integrate with Gaussian parent weight.
    def fun(q):
        a=A*np.exp(-q*q/2)
        f=a/2-a*a/3+a**3/4 if a<1e-4 else 1-np.log1p(a)/a
        return np.sqrt(2/np.pi)*q*q*np.exp(-q*q/2)*f
    return quad(fun,0,12,epsabs=1e-18,epsrel=1e-10)[0]
for A in [1e-10,1e-6,.01,1.,10.,100.,1e4]:
    print('peak opacity',A,'pair fraction',fraction(A),'decay fraction',1-fraction(A))
assert abs(fraction(1e-10)/(1e-10/2**2.5)-1)<1e-9
for sigma in [10.,100.,1000.]:
    A=sv/(Gamma5*(2*np.pi)**1.5*sigma**3)
    approx=sv/(2*Gamma5)*(4*np.pi*sigma*sigma)**(-1.5)
    f=fraction(A);assert abs(f/approx-1)<1e-8
    print('sigma',sigma,'N5=1 exact fraction',f,'first-order',approx)
Ahalf=brentq(lambda A:fraction(A)-.5,1,100)
print('half pair loss requires peak opacity',Ahalf,'peak density',Ahalf*Gamma5/sv,'N5 at sigma=10',Ahalf*Gamma5/sv*(2*np.pi)**1.5*10**3)
# Independent direct time integral at a local point with A=1,10,100.
for A in [1.,10.,100.]:
    v=quad(lambda t: A*np.exp(-2*t)/(1+A*(-np.expm1(-t)))**2,0,100)[0]
    assert abs(v-(1-np.log1p(A)/A))<1e-10
print('PASS local exact decay/annihilation balance and weak-density crosscheck')
