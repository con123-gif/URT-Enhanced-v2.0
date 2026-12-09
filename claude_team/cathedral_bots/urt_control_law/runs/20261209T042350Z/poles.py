#!/usr/bin/env python3
"""Infinite lead bound-pole calculation; run with same NOV7 source argument."""
from lead import *
from scipy.integrate import quad
from scipy.optimize import brentq

def calc(th,K):
    channels,_,_=pairs(th,K)
    for mu,(E,g) in zip((18,16),channels):
        base=mu+2*r*r*(1-np.cos(2*th-2*pi*K/N)); lo=sqrt(base);hi=sqrt(base+4*r*r)
        def om(k):return sqrt(base+2*r*r*(1-np.cos(k)))
        def S(x):
            if x==lo: fun=lambda k: -np.cos(k/2)**2*(x+om(k))/(pi*om(k)*r*r)
            elif x==hi: fun=lambda k: np.sin(k/2)**2*(x+om(k))/(pi*om(k)*r*r)
            else: fun=lambda k: np.sin(k)**2/(pi*om(k)*(x-om(k)))
            return quad(fun,0,pi,epsabs=2e-11,epsrel=2e-11)[0]
        def Sp(x):return np.sum(g*g/(x-E))
        def F(x):return 1/S(x)-Sp(x)
        # F strictly increasing away from poles. Isolate every root exterior to continuum.
        roots=[]
        for cuts in [np.r_[-100,E[E<lo],lo],np.r_[hi,E[E>hi],100]]:
            for a,b in zip(cuts[:-1],cuts[1:]):
                aa=a if a in (lo,hi,-100,100) else np.nextafter(a,b)
                bb=b if b in (lo,hi,-100,100) else np.nextafter(b,a)
                if F(aa)<0<F(bb): roots.append(brentq(F,aa,bb,xtol=5e-14))
        weight=[]; init=g/np.linalg.norm(g)
        for x in roots:
            aa=g/(x-E)
            I2=quad(lambda k:np.sin(k)**2/(pi*om(k)*(x-om(k))**2),0,pi,epsabs=1e-10)[0]
            norm=aa@aa+Sp(x)**2*I2
            weight.append((float(aa[0]**2/norm),float((aa@init)**2/norm)))
        w=np.sum(weight,axis=0)
        print('theta,K,mu,Emin,bandlo,edgeProduct,below,above,lowest bound weight,source bound weight',format(th,'.9f'),K,mu,E[0],lo,S(lo)*Sp(lo),sum(x<lo for x in roots),sum(x>hi for x in roots),*w)
        assert np.all(w>=0) and np.all(w<=1+1e-9)
        if mu==16 and K==18 and th==theta:assert E.min()>lo and S(lo)*Sp(lo)<1 and not any(x<lo for x in roots)
        if mu==18 and K==18 and th==theta:assert E.min()<lo and roots[0]<E.min()
    return
if __name__=='__main__':
    for th,K in [(theta,18),(0.,0),(2*pi/3,16),(theta,17),(theta,19)]:calc(th,K)
    print('CONTINUUM POLE CHECKS PASSED')
