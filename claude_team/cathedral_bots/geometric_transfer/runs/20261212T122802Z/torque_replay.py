# Consolidated replay of fixed golden clock and autonomous initially flat rotor calculations.
# OPENBLAS_NUM_THREADS=1 python torque_replay.py nov7.py fixed .005
# OPENBLAS_NUM_THREADS=1 python torque_replay.py nov7.py rotor .005
import numpy as np
from pathlib import Path
from scipy.linalg import eigh
from itertools import combinations
import sys,time
src=Path(sys.argv[1]).read_text().split('# The same 64 histories')[0]
exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))))
rotor=sys.argv[2]=='rotor';dt=float(sys.argv[3])
vid=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in geom.values()]);K=(D@D+Cbridge)[np.ix_(vid,vid)]
Q=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]]);F=C@Plinear;E=Eglobal;Ed=E[:,:3];Eq=E[:,3:];hd=np.r_[np.ones(4),np.zeros(4)];hq=np.r_[np.ones(4),2*np.ones(4)];H=np.r_[18*np.ones(4),16*np.ones(4)]
fc=np.array([points[f].mean(axis=0) for f in faces]);W=np.zeros((20,20))
for v in range(12):
    ix=np.flatnonzero(C[:,v])
    for i,j in combinations(ix,2):
        if face_adj[i,j]:continue
        u=np.sign(points[v]@np.cross(fc[i],fc[j]));W[i,j]+=u;W[j,i]-=u
J=Q.T@W@Q/np.sqrt(15)
def clock(x,theta,q):
    if rotor:
        u=np.exp(1j*q*theta)[:,:,None]
        return r*r*(2*x-np.roll(u,1,axis=1)*np.roll(x,1,axis=1)-u.conj()*np.roll(x,-1,axis=1))
    u=np.exp(1j*q*theta)[:,None,None]
    return r*r*(2*x-u*np.roll(x,1,axis=1)-u.conj()*np.roll(x,-1,axis=1))
def hsrc(z):
    f=z@F.T;return f,(f*f)@Q
def force(z,y,th):
    f,h=hsrc(z);return -z@K-clock(z,th,1)-(f.conj()*((h-2*y)@Q.T))@F,-y*H-clock(y,th,2)+h
def sumsq(x):return np.sum(abs(x)**2,axis=(1,2))
def ip(x,y):return np.sum(x.conj()*y,axis=(1,2))
def energy(z,p,y,v,th):
    _,h=hsrc(z);return .5*(sumsq(p)+sumsq(v)+ip(z,z@K+clock(z,th,1)).real+ip(y,y*H+clock(y,th,2)).real)+.25*sumsq(h)-ip(y,h).real
def charge(z,p,y,v):
    qd=ip(z@Ed,p@Ed).imag+ip(y,v*hd).imag
    qq=ip(z@Eq,p@Eq).imag+ip(y,v*hq).imag
    qt=ip(z,p).imag+2*ip(y,v).imag
    return np.column_stack([qd,qq,qt-qd-qq,qt])
def torque(z):
    kz=z@K;td=-ip(z@Ed,kz@Ed).imag;tq=-ip(z@Eq,kz@Eq).imag
    return np.column_stack([td,tq,-td-tq,0*td])
def chir(y):return ip(y,1j*y@J.T).real
def ef(z,y,th):
    uz=np.exp(1j*th);return -r*r*(np.sum(np.roll(z,-1,axis=1).conj()*uz[:,:,None]*z,axis=2).imag+2*np.sum(np.roll(y,-1,axis=1).conj()*uz[:,:,None]**2*y,axis=2).imag)
def gauss(z,p,y,v,e):return np.sum((z.conj()*p).imag,axis=2)+2*np.sum((y.conj()*v).imag,axis=2)+np.roll(e,1,axis=1)-e
rng=np.random.default_rng(20261212);n=12
z0=rng.normal(size=(n,N,50))+1j*rng.normal(size=(n,N,50));z0=np.concatenate([z0,z0.conj()])
th=np.zeros((2*n,N)) if rotor else np.r_[np.full(n,theta),np.full(n,-theta)]
y0=np.zeros((2*n,N,8),complex);p0=np.zeros_like(z0);v0=np.zeros_like(y0)
_,h0=hsrc(z0);a=.5*ip(z0,z0@K+clock(z0,th,1)).real;b=.25*sumsq(h0);scale=np.sqrt(128/(a+np.sqrt(a*a+256*b)))
z0*=scale[:,None,None];assert max(abs(energy(z0,p0,y0,v0,th)-64))<1e-10
f,g=force(z0,y0,th);pred=charge(z0,f,y0,g);assert np.max(abs(pred-torque(z0)))<1e-10
z,p,y,v=[a.copy() for a in [z0,p0,y0,v0]];a=th.copy();e=np.zeros_like(a);t0=time.monotonic();c0=charge(z,p,y,v);tau=torque(z);acc=np.zeros_like(c0);chint=np.zeros(2*n);hint=np.zeros(2*n);sh=np.zeros(2*n);sp=np.zeros(2*n);maxerr=0.;maxchg=0.;maxdrift=0.;pairerr=0.;maxchir=0.;gerr=0.;steps=round(40/dt)
f,g=force(z,y,a)
if rotor:fe=ef(z,y,a)
for it in range(steps):
    p+=dt/2*f;v+=dt/2*g
    if rotor:e+=dt/2*fe
    z+=dt*p;y+=dt*v
    if rotor:a+=dt*e
    f,g=force(z,y,a)
    if rotor:fe=ef(z,y,a)
    p+=dt/2*f;v+=dt/2*g
    if rotor:e+=dt/2*fe
    nt=torque(z);acc+=dt/2*(tau+nt);tau=nt
    if (it+1)%10==0:
        c=charge(z,p,y,v);maxerr=max(maxerr,np.max(abs(c-c0-acc)));maxchg=max(maxchg,np.max(abs(c[:,:3])))
        en=energy(z,p,y,v,a)
        if rotor:
            en+=.5*np.sum(e*e,axis=1);gerr=max(gerr,np.max(abs(gauss(z,p,y,v,e))))
        maxdrift=max(maxdrift,np.max(abs(en-64)))
        pairerr=max(pairerr,np.max(abs(z[:n]-z[n:].conj())),np.max(abs(y[:n]-y[n:].conj())))
        if rotor:pairerr=max(pairerr,np.max(abs(a[:n]+a[n:])))
        _,h=hsrc(z);chint+=chir(y);hint+=sumsq(y);sh+=chir(h);sp+=sumsq(h)
        maxchir=max(maxchir,np.max(abs(chir(y)/np.maximum(sumsq(y),1e-100))))
print('dt',dt,'steps',steps,'wall seconds',time.monotonic()-t0,'max discrete torque identity error',maxerr,'max relative charge change',maxchg,'max energy abs drift',maxdrift,'conjugate pair error',pairerr,'Gauss max (rotor only)',gerr)
print('hidden normalized integrated chirality independent starts',chint[:n]/hint[:n]);print('mirror',chint[n:]/hint[n:]);print('source normalized integrated chirality independent',sh[:n]/sp[:n]);print('max instantaneous normalized hidden chirality',maxchir,'max total charge',max(abs(charge(z,p,y,v)[:,-1])))
if rotor:
    print('unwrapped holonomy independent',a[:n].sum(axis=1));print('final clock electric energies independent',.5*np.sum(e[:n]**2,axis=1))
print('final relative charges independent',charge(z,p,y,v)[:n,:3]);assert maxerr<1e-8 and pairerr<1e-8 and gerr<1e-8
