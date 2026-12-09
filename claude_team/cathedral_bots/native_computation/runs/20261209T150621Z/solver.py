"""Shared temporal triangle strip, conditional b=1/2, no physical clock identification."""
import itertools as it
import numpy as np
from scipy.special import iv
from scipy.linalg import eigh
b=.5
edges=((0,2,1),(1,3,1),(0,1,2),(2,3,2))
def w(x): return np.exp(b*np.cos(x))/iv(0,b)
def angular(N):
    g=np.arange(N)*2*np.pi/N
    pts=np.column_stack((np.zeros(N**3),np.array(list(it.product(g,repeat=3)))))
    a=np.ones(len(pts)); F=np.zeros(len(pts)); C=F.copy()
    for i,j,ax in edges:
        d=pts[:,i]-pts[:,j]; a*=w(d)**2
        if ax==1: F-=b*np.sin(d); C-=b*np.cos(d)
    m=np.ones((N,len(pts),len(pts)))
    for i in range(4):m*=w(g[:,None,None]+pts[None,:,i,None]-pts[None,None,:,i])
    H=np.fft.fft(m,axis=0)/N/len(pts)
    return a,F,C,H

def spectral(N, lengths):
    a,F,C,H=angular(N); root=np.sqrt(a); spectra=[]; mineig=0.; ward=0.
    for h in H:
        t=root[:,None]*h*root[None,:]
        ward=max(ward,np.max(abs(t-t.conj().T)))
        ev,u=eigh(t);mineig=min(mineig,ev[0]);
        f=u.conj().T@(F[:,None]*u); c=np.sum(abs(u)**2*C[:,None],axis=0)
        spectra.append((np.maximum(ev,0),abs(f)**2,c,np.diag(f)))
    assert mineig>-1e-11 and ward<1e-11
    scale=max(max(x[0]) for x in spectra)
    for L in lengths:
        M=2*L; z=0.; co=np.zeros(M); contact=0.; mean=0j
        for ev,f,c,d in spectra:
            ev=ev/scale; e=ev**M;z+=sum(e);contact+=e@c;mean+=e@d
            for i in range(M):co[i]+=(ev**(M-i))@f@(ev**i)
        assert abs(mean/z)<1e-10
        s=np.fft.fft(co/z).real; assert min(s)>-1e-10 and np.max(np.diff(s[:L+1]))<1e-10
        k=2*np.pi/L;q=k/2;u=np.cos(q/2)**2;v=1-u
        cov=M/2*(u*s[1]+v*s[L+1]); cross=M/2*np.cos(q)*(u*s[1]-v*s[L+1]); ct=M/2*contact/z
        # Independently contract the real-space weight vectors against C(d).
        A=np.repeat(np.cos(k*np.arange(L)),2); B=np.roll(A,1)
        D=co[(np.arange(M)[:,None]-np.arange(M)[None,:])%M]/z
        assert abs(A@D@A-cov)<1e-10 and abs(A@D@B-cross)<1e-10
        assert cross/cov>=np.cos(q)**2-1e-10 and cross/cov<=np.cos(q)+1e-10
        print('spectral',N,L,'Z',z*scale**M,'cov',cov,'contact',ct,'diag',cov+ct,'cross',cross,'ratio',cross/cov,'s_q',s[1],'s_qpi',s[L+1],'min_eig',mineig,flush=True)

def character(L,K,A,B,sign=0,P=None,theta=None):
    if P is None:P=np.zeros(2*L)
    if theta is None:theta=np.zeros(L)
    jmax=K+int(sign!=0)
    f=np.array(list(it.product(*([range(-K,K+1)]*3+[range(-jmax,jmax+1)]))),int)
    groups=[f[f.sum(1)==s] for s in range(-3*K-jmax,3*K+jmax+1)]
    n=np.arange(-K,K+1);w0=iv(abs(n),b)/iv(0,b);Z=0j
    for fs in groups:
        if not len(fs):continue
        d=fs[:,None,:]-fs[None,:,:]; prod=None
        def coeff(n):return np.where(abs(n)<=K,iv(abs(n),b)/iv(0,b),0)
        base=np.prod(coeff(fs[:,:3]),axis=1);last=coeff(fs[:,3])
        for l in range(2*L):
            x=l//2; top=(x+l%2-1)%L
            ty=np.convolve(w0*np.exp(1j*n*A[x]),w0*np.exp(1j*n*B[top]));tz=np.convolve(w0,w0)
            mat=np.zeros(d.shape[:-1],complex)
            for j in range(-2*K,2*K+1):
                h2=d[...,0]-j;h1=d[...,1]+h2;h3=d[...,2]+j
                ok=(abs(h2)<=2*K)&(abs(h1)<=2*K)&(abs(h3)<=2*K)
                mat[ok]+=ty[j+2*K]*ty[h1[ok]+2*K]*tz[h2[ok]+2*K]*tz[h3[ok]+2*K]
            weight=base*np.exp(1j*fs.sum(1)*P[l])*(last+ (sign/2*(coeff(fs[:,3]-1)*np.exp(-1j*(P[l]+theta[x]))+coeff(fs[:,3]+1)*np.exp(1j*(P[l]+theta[x]))) if l%2 else 0))
            mat*=weight[None,:];prod=mat if prod is None else prod@mat
        Z+=np.trace(prod)
    assert abs(Z.imag)<1e-9*Z.real
    return Z.real

def finite(L,K,h,sign=0):
    a=np.cos(2*np.pi*np.arange(L)/L);z=np.zeros(L)
    def val(x,y): return np.log(character(L,K,x*a,y*a,sign))
    c=val(0,0); p=val(h,0); q=val(-h,0)
    diag=(p+q-2*c)/h**2;cross=(val(h,h)-val(h,-h)-val(-h,h)+val(-h,-h))/(4*h*h)
    print('character',K,L,'h',h,'sign',sign,'Z',np.exp(c),'diag',diag,'cross',cross,flush=True)

def gauge():
    L=3; K=2; A=np.array([.11,.19,-.27]);B=np.array([-.07,.12,.31]);P=np.array([.2,-.1,.4,.3,-.2,.07]);theta=np.array([.17,.12,.05]);gb=np.array([.31,-.28,.16]);gt=np.array([-.22,.07,.41]);shift=np.array([gb[x] - gt[(x+l%2-1)%L] for l in range(2*L) for x in [l//2]])
    d=shift-np.roll(shift,-1); pp=P-d;tt=theta+d[1::2]
    for sign in [0,1,-1]:
        z=character(L,K,A,B,sign,P,theta);zp=character(L,K,A,B,sign,pp,tt);bad=character(L,K,A,B,sign,pp,theta)
        print('gauge',sign,z,zp,'relative',abs(zp/z-1),'untransformed matter',bad/z,flush=True)
        assert abs(zp/z-1)<1e-11

if __name__=='__main__':
    gauge()
    for N in [4,5,6,7,8]:spectral(N,[3,4,6,12])
    for L in [3,4]:
        for K in [1,2,3]:finite(L,K,.01)
        finite(L,3,.005)
