# Replay of native 190/H64/24 source symmetries and phase reduction.
# git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
# OPENBLAS_NUM_THREADS=1 python phase_symmetry.py nov7.py
import numpy as np
from itertools import combinations
from scipy.linalg import eigh,svd
from pathlib import Path
import sys
src=Path(sys.argv[1] if len(sys.argv)>1 else 'nov7.py').read_text().split('# The same 64 histories')[0]
exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))))
Q3=eigh(P3)[1][:,-4:];Q5=eigh(P5)[1][:,-4:];Q=np.column_stack([Q3,Q5]);F=C@Iico
T=np.einsum('fa,fi,fj->aij',Q,F,F)
print('portal Gram output eigenvalues',np.linalg.eigvalsh(np.einsum('aij,bij->ab',T,T)))
print('portal radical gram',np.linalg.eigvalsh(np.einsum('aij,akj->ik',T,T)))
def basis(n,kind,blocks=None):
    groups=blocks or [list(range(n))]; ans=[]
    for ids in groups:
        for i,j in combinations(ids,2):
            a=np.zeros((n,n));a[i,j]=1/np.sqrt(2);a[j,i]=(1 if kind=='sym' else -1)/np.sqrt(2);ans.append(a)
        if kind=='sym':
            for i in ids:
                a=np.zeros((n,n));a[i,i]=1;ans.append(a)
    return np.array(ans)
def dx(x):return np.einsum('akj,ki->aij',T,x)+np.einsum('aik,kj->aij',T,x)
def dy(y):return np.einsum('ab,bij->aij',y,T)
for kind in ['skew','sym']:
    X=basis(8,kind)
    for block in [False,True]:
        Y=basis(8,kind,[range(4),range(4,8)] if block else None)
        L=np.column_stack([dx(x).ravel() for x in X]+[-dy(y).ravel() for y in Y]);s=svd(L,compute_uv=False)
        print(kind,'Hbits block',block,'columns',len(s),'rank',sum(s>1e-10),'nullity',sum(s<1e-10),'nonzero min',s[s>1e-10][-1])
O=np.zeros((2,12,20,20));fc=np.array([points[f].mean(axis=0) for f in faces])
for v in range(12):
    ix=np.flatnonzero(C[:,v])
    for i,j in combinations(ix,2):
        fam=0 if face_adj[i,j] else 1
        O[fam,v,i,j]=np.sign(points[v]@np.cross(fc[i],fc[j]));O[fam,v,j,i]=-O[fam,v,i,j]
W=O[1].sum(axis=0);J=W/np.sqrt(15)
print('native J square residual',np.linalg.norm(J@J+Ph),'exchange residual',np.linalg.norm(J@P3-P5@J))
A=(C.T@C-5*np.eye(12))/2
inv=np.zeros((12,12))
for a,b in pairs:inv[a,b]=inv[b,a]=1
Vodd=(np.eye(12)-inv)/2;Vp=(np.eye(12)+A/np.sqrt(5))@Vodd/2;Vm=(np.eye(12)-A/np.sqrt(5))@Vodd/2
U=J@Q3;Qj=np.column_stack([Q3,U]);assert np.linalg.norm(Qj.T@Qj-np.eye(8))<1e-10
X=basis(8,'skew');L=np.column_stack([dx(x).ravel() for x in X])
def test(label,Y):
    y=Q.T@Y@Q;b=dy(y).ravel();coef=np.linalg.lstsq(L,b,rcond=None)[0];err=np.linalg.norm(L@coef-b);print(label,'norm',np.linalg.norm(Y),'source obstruction rel',err/np.linalg.norm(b),'absolute',err,'history comm',np.linalg.norm(Hbits@Uh@Y-Uh@Y@Uh.T@Hbits@Uh))
test('J',J);Gs=[]
for sign,V in [(1,Vp),(-1,Vm)]:
    vs=eigh(V)[1][:,-3:]
    for i,v in enumerate(vs.T):
        op=np.einsum('v,vab->ab',v,O[0]);a=Q3.T@op@Q3;a/=np.sqrt(-np.trace(a@a)/4)
        G=Qj@np.kron(np.diag([1,-1]) if sign==1 else np.array([[0,1],[1,0]]),a)@Qj.T
        Gs.append(G);test('gamma %s %s'%(sign,i),G)
Gs.append(J)
print('Clifford residual',max(np.linalg.norm(a@b+b@a+2*(i==j)*Ph) for i,a in enumerate(Gs) for j,b in enumerate(Gs)))
for i,j in combinations(range(7),2):test('bivector %d %d'%(i,j),Gs[i]@Gs[j])
X=np.eye(64).reshape(64,8,8)
L=np.column_stack([dx(x).ravel() for x in X]+[-dy(y).ravel() for y in X]);s=svd(L,compute_uv=False)
print('general GL rank',sum(s>1e-10),'nullity',sum(s<1e-10),'nonzero min',s[s>1e-10][-1])
for x,y in [(np.diag([1]*3+[0]*5),np.diag([1]*4+[0]*4)),(np.diag([0]*3+[1]*5),np.diag([1]*4+[2]*4))]:print('phase law residual',np.linalg.norm(dx(x)-dy(y)))
vid=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in geom.values()]);K=(D@D+Cbridge)[np.ix_(vid,vid)]
print('compressed stiffness cross',np.linalg.norm((Eglobal.T@K@Eglobal)[:3,3:]))
import sympy as s
q=s.sqrt(5);d=s.Matrix([s.sqrt(s.Rational(n,3)) for n in [4,8,6,20,12]]);qt=s.sqrt(2)*2/3
qd=[s.Rational(8,9),s.Rational(16,9),0,s.Rational(40,15),s.Rational(24,15)]
G=s.Matrix([[s.Rational(50,3),d[0]*qt],[d[0]*qt,sum(qd)]])
lam=[4,2,4,3-q,5-q];Hxx=sum(lam[i]*d[i]**2 for i in range(5))+5*d.dot(d)-sum(d)**2
Hxy=9*d[0]*qt-sum(d)*qt;Hyy=sum(a*b for a,b in zip(qd,[4,4,0,2,6]))+4*qd[0]
H=s.Matrix([[Hxx,Hxy],[Hxy,Hyy]])
root=s.sqrt(G.det());R=s.sqrt(s.trace(G)+2*root)*(G+root*s.eye(2)).inv();W=R*H*R
ix=[0,7];print('raw G',G,'H',H.applyfunc(s.expand));print('whitened cross',W[0,1].evalf(20))
assert np.max(np.abs(np.array(G,float)-(Eraw.T@Eraw)[np.ix_(ix,ix)]))<1e-10
assert np.max(np.abs(np.array(H,float)-(Eraw.T@K@Eraw)[np.ix_(ix,ix)]))<1e-10
from fractions import Fraction as Fr
from math import isqrt
class I:
    def __init__(self,l,h=None):self.l=Fr(l);self.h=Fr(l if h is None else h)
    def __add__(self,o):o=o if isinstance(o,I) else I(o);return I(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,o):return self+-o if isinstance(o,I) else self+I(-o)
    def __rsub__(self,o):return I(o)+-self
    def __mul__(self,o):
        o=o if isinstance(o,I) else I(o);x=[a*b for a in [self.l,self.h] for b in [o.l,o.h]];return I(min(x),max(x))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=o if isinstance(o,I) else I(o);assert o.l*o.h>0;return self*I(1/o.h,1/o.l)
    def sqrt(self):
        scale=10**18;assert self.l>=0
        lo=isqrt(self.l.numerator*scale**2//self.l.denominator);hi=isqrt(self.h.numerator*scale**2//self.h.denominator)+1
        return I(Fr(lo,scale),Fr(hi,scale))
d=[I(Fr(n,3)).sqrt() for n in [4,8,6,20,12]];qt=I(2).sqrt()*Fr(2,3);a=I(Fr(50,3));b=d[0]*qt;c=I(Fr(104,15));g=(a*c-b*b).sqrt();ll=[4,2,4,3-I(5).sqrt(),5-I(5).sqrt()];hxx=sum(l*x*x for l,x in zip(ll,d))+5*sum(x*x for x in d)-sum(d)*sum(d);hxy=9*b-sum(d)*qt;hyy=I(Fr(1312,45))
num=((a+g)*(c+g)+b*b)*hxy-b*((c+g)*hxx+(a+g)*hyy);den=((a+g)*(c+g)-b*b);cross=(a+c+2*g)*num/(den*den)
assert cross.h<0
print('certified rational cross within',float(cross.l),float(cross.h))
lam,V=eigh(K);B=V.T@Eglobal;assert np.linalg.norm(B[lam<1e-9])<1e-9
for orient in [-1,1]:
    vals=[];res=[]
    for k in range(N):
        ell=2*r*r*(1-np.cos(orient*theta-2*pi*k/N));active=lam>1e-9
        S=np.linalg.inv(B[active].T@((1/(lam[active]+ell))[:,None]*B[active]))
        vals.append(S[0,7]);res.append(np.linalg.norm(S[:3,3:]))
    print('orientation',orient,'Schur cross all windings',np.array(vals));print('range',min(vals),max(vals),'cross norm range',min(res),max(res))
rng=np.random.default_rng(20261212);over=[];ch=[];pref=[];ener=[];err=[]
for k in range(N):
    ell=2*r*r*(1-np.cos(theta-2*pi*k/N));ell2=2*r*r*(1-np.cos(2*theta-4*pi*k/N));active=lam>1e-9
    S=np.linalg.inv(B[active].T@((1/(lam[active]+ell))[:,None]*B[active]))
    for _ in range(12):
        a=np.r_[rng.normal(size=3),np.zeros(5)];a/=np.linalg.norm(a);b=np.r_[np.zeros(3),rng.normal(size=5)];b/=np.linalg.norm(b)
        c=a@S@b;phase=0 if c<0 else pi;pref.append(c)
        h3=P3@(C@Iico@(a+b))**2;h5=P5@(C@Iico@(a+b))**2
        y3=h3/(18+ell2);y5=h5/(16+ell2);den=y3@y3+y5@y5;over.append(y3@J@y5)
        y=y3*np.exp(1j*phase)+y5*np.exp(2j*phase);ch.append(np.vdot(y,1j*J@y).real/den);ener.append(abs(c))
        for t in [0,pi/2,pi,3*pi/2]:
            u=a+np.exp(1j*t)*b;f=(C@Iico@u)**2
            err.append(max(np.linalg.norm(P3@f-np.exp(1j*t)*h3),np.linalg.norm(P5@f-np.exp(2j*t)*h5)))
print('random orientations',len(ch),'overlap min/max',min(over),max(over),'nonzero overlaps',sum(abs(np.array(over))>1e-10),'phase torque nonzero',sum(abs(np.array(pref))>1e-10),'min/max phase stiffness',min(ener),max(ener),'minimized chirality max',max(abs(np.array(ch))),'covariance residual',max(err))
