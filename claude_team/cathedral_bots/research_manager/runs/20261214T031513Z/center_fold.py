"""R1: exact center collapse on S 030323Z conditional action; numerical circle quadrature.
Requires support files and arrays in that public replay, and pinned NOV7 geometry.
"""
import sys,time
from itertools import product
import numpy as np
from scipy.special import logsumexp
from compact import Compact
from sheets import fermi
from orbit_transport import scalar

def seams(c):
    chi=np.column_stack((c.sites[:,0]/c.N,(c.sites[:,1:]+c.sites[:,0,None]/2)/c.L))
    raw=c.T-c.B@chi; U=np.rint(raw).astype(int)
    assert np.max(abs(raw-U))<1e-12 and np.max(abs(c.C@U))==0
    W=np.zeros((4,c.E),int);p=0
    for j in range(c.N):
        e=11*p+(3 if j%2==0 else 10);W[0,e]+=1;p=c.head[e]
    assert p==0
    for i in range(3):
        p=0
        for _ in range(c.L):
            e=11*p+i;W[i+1,e]+=1;p=c.head[e]
        assert p==0
    assert np.max(abs(W@c.B))==0 and np.array_equal(W@U,np.eye(4,dtype=int))
    return U,W

def report(ff,ss,Z):
    n=ff.shape[1]
    for stride in (4,2,1):
        if n%stride or n//stride%3:continue
        f=ff[:,::stride]; sgrid=ss[:,::stride]; nn=f.shape[1];dx=2*np.pi/nn;h=np.arange(nn)*dx
        kk=np.fft.fftfreq(nn,1/nn); deriv=lambda x,p:np.fft.ifft((1j*kk)**p*np.fft.fft(x,axis=-1),axis=-1).real
        fc=-logsumexp(-f,axis=0)+np.log(len(Z)); cond=np.exp(-f+fc[None,:]-np.log(len(Z)))
        fd=deriv(f,1);fdd=deriv(f,2);cd=np.sum(cond*fd,axis=0);cvar=np.sum(cond*(fd-cd)**2,axis=0);cdd=np.sum(cond*fdd,axis=0)-cvar
        for label,sg in zip(('white','fixed'),sgrid):
            l=-f-sg; lognorm=logsumexp(l);p=np.exp(l-lognorm);ph=p.sum(0);pz=p.sum(1)
            sd=deriv(sg,1);sdd=deriv(sg,2);mean=lambda x:np.sum(p*x);cov=lambda x,y:mean(x*y)-mean(x)*mean(y)
            m=lambda x:np.sum(ph*x);cv=lambda x,y:m(x*y)-m(x)*m(y)
            rel=-(logsumexp(-f-np.roll(sg,1))+logsumexp(-f-np.roll(sg,-1))-2*lognorm)/dx**2
            p0=np.exp(l[0]-logsumexp(l[0]));m0=lambda x:p0@x
            rel0=m0(sdd)-(m0(sd**2)-m0(sd)**2)
            chars=[np.sum(ph*np.exp(1j*h))]+[np.sum(pz*np.exp(2j*np.pi*Z[:,j]/3)) for j in range(3)]
            joint=np.sum(p*np.exp(1j*h)[None,:]*np.exp(2j*np.pi*Z[:,0]/3)[:,None])-chars[0]*chars[1]
            logother=logsumexp(l[1:])-lognorm;logmarg=[logsumexp(l[Z[:,j]!=0])-lognorm for j in range(3)]
            entropy=-np.sum(pz*np.log(np.maximum(pz,1e-300)))
            ward1=mean(fd+sd);ward2=mean(fdd+sdd)-cov(fd+sd,fd+sd)
            cross=cov(fd,sd);collapsed=cv(cd,sd);curv=m(sdd)-cv(sd,sd);variance_reduction=m(cvar)
            assert abs(cross-collapsed)<1e-7*max(1,abs(cross))
            assert abs(cov(fd,fd)-cv(cd,cd)-variance_reduction)<1e-6*max(1,cov(fd,fd))
            print('RESULT',nn,label,'logZ',lognorm-np.log(nn*27),'logOther',logother,'logMargins',logmarg,'centerEntropy',entropy,'chars',[(x.real,x.imag) for x in chars],'jointConnected',joint,'cross',cross,'collapsed',collapsed,'scalarCurv',curv,'directFD',rel,'otherZeroCurv',rel0,'ward',ward1,ward2,'fermiVarianceRemoved',variance_reduction,'collapsedDerivErr',np.sqrt(m((cd-deriv(fc,1))**2)),np.sqrt(m((cdd-deriv(fc,2))**2)),flush=True)

def calc(seed,n,axis):
    t=time.monotonic(); c=Compact(6,2);st=np.load(f'compact_6_2_{seed}.npz');a,b=st['a'],st['b'];U,W=seams(c)
    rem=[i for i in range(4) if i!=axis]; Z=np.array(list(product(range(3),repeat=3)));shift=(2*np.pi/3)*(Z@U[:,rem].T)
    phase=2*np.pi*np.arange(n)/n; d=U[:,axis]
    z=scalar(c,a,b=b)[3]; f0=-fermi(c,a,(1,2,3)); orig=c.evaluate(a,b,False)
    ff=np.empty((len(Z),n)); ss=np.empty((2,n))
    for i,h in enumerate(phase):
        aa=a+h*d
        base,v,lg,_,_=scalar(c,aa,z=z);bb,vb,lgb,zz,_=scalar(c,aa,b=b)
        ss[:,i]=[base+v,bb+vb+lgb+.5*np.vdot(zz,zz).real]
        q3=fermi(c,aa,(3,));ff[:,i]=[-fermi(c,aa+sh,(1,2))-q3-f0 for sh in shift]
        if i==0:
            for j in (0,1,13,26):
                aaa=aa+shift[j];rr=c.evaluate(aaa,b,False);base2,v2,*_=scalar(c,aaa,z=z)
                assert abs(rr[2]-orig[2])<1e-7 and abs((base2+v2)-ss[0,0])<1e-7
                assert abs((-rr[1]-f0)-ff[j,i])<1e-6
    ss-=ss[:,0,None]
    assert np.max(abs(ss-np.roll(ss,n//3,axis=1)))<1e-7
    print('START',seed,'axis',axis,'Ngrid',n,'E',c.E,'support',np.count_nonzero(U,axis=0).tolist(),'period pairing', (W@U).tolist(),'scalar periodic err',np.max(abs(ss-np.roll(ss,n//3,axis=1))),'eval seconds',time.monotonic()-t,flush=True)
    np.savez(f'fold_{seed}_{axis}_{n}.npz',f=ff,s=ss,Z=Z,U=U,W=W)
    report(ff,ss,Z)
    print('DONE seconds',time.monotonic()-t,flush=True)
if __name__=='__main__':calc(*map(int,sys.argv[1:]))
