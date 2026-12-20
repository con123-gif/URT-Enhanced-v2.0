"""Test the full link covariance in the original D4 geometry."""
from tri import *
from numpy.linalg import eigvalsh,norm
import csv
def check():
    # t = ak/sqrt(2), dots use integer vectors in the D4 lattice.
    S=dirs/np.sqrt(6)
    assert np.allclose(S.T@S,np.eye(4))
    d0=curl(np.zeros(4))
    assert np.allclose(d0@S,0)
    for q in [*E,*[a+b for a,b in it.combinations(E,2)]]:
        # linear term of the curl on a smooth vector. Matching all mixed coefficients
        m=np.zeros_like(d0)
        m[np.arange(32)[:,None],ids]=1j*sign*(mid@q)/np.sqrt(2)
        assert np.allclose(d0.T@m@S,0)
        assert np.allclose(3*(m@S).conj().T@(m@S),(q@q)*np.eye(4)-np.outer(q,q))
    print('low-q tensor and absence of first-order mixing verified')
    rng=np.random.default_rng(405)
    worst=0
    for t in rng.uniform(-np.pi,np.pi,(4096,4)):
        v=grad(t)
        worst=max(worst,norm(K(t)@v-2*v)/norm(v))
    print('4096 gradient tests, max absolute deviation per norm',worst)
    assert worst<5e-13
    Z=np.linspace(-np.pi,np.pi,41)
    dif=0
    for a,b in it.product(Z,repeat=2):
        c,C=np.cos([a,b]);M=K(np.array([a,0.,0.,b]))
        A=(96-19*c)/(19+9*c)
        W=np.array([1.,1.,1.,1.,0.,0.,0.,0.,0.,0.,0.,0.])/2
        X=W@np.linalg.solve(M,W)
        assert abs(X-5*(22-8*c)/(4*(19+9*c)*(A-C)))<1e-12
        v=G(np.array([a,0.,0.,b]))[0,0]
        pred=(C*(9*c**2+c-10)/(36*(9*c+19))+(162*c**3+1089*c**2-1250*c-2157)/(36*(9*c+19)**2)+12005*(c+1)*(11-4*c)/(18*(9*c+19)**3)/(A-C))
        dif=max(dif,abs(v-pred))
    print('1681 direct site-readout comparisons with the one-pole expression, max error',dif)
    assert dif<1e-12
    M=E[0]*np.pi/3
    for nw in [64,256,1024]:
        w=2*np.pi*np.arange(nw)/nw
        f=np.array([G(M+x*E[3])[0,0] for x in w])
        c=np.fft.ifft(f).real
        H=c[np.add.outer([1,2],[1,2])]
        print('positive-time spatial readout',nw,'g(2..4)',c[2:5],'det',np.linalg.det(H))
        assert np.min(eigvalsh(H))>-1e-13
    for axis in [E[3],E[2]+E[3]]:
        edge_rp(axis)
def edge_rp(axis):
    # Time of an endpoint x is x.axis. Bond centres are on integer or half-integer slices.
    # Reflected finite-time form for all 12 edge directions, including the sign of a reversed edge.
    R=np.eye(4)-2*np.outer(axis,axis)/(axis@axis)
    ref=np.zeros((12,12))
    for j,n in enumerate(dirs):
        i,sgn=index[tuple(np.rint(R@n).astype(int))]
        ref[i,j]=sgn
    assert np.allclose(ref@ref,np.eye(12))
    z=np.abs(dirs@axis)/2
    # Each bond lies wholly in the closed positive half, starting at time 0,1 or 2.
    ts=(np.arange(3)[:,None]+z[None,:]).ravel()
    w=np.arange(128)*2*np.pi/128
    wave=np.exp(1j*np.outer(w,ts))
    rng=np.random.default_rng(62)
    pts=np.vstack([np.zeros((1,4)),E[0]*np.pi/3,np.pi*E,rng.uniform(-np.pi,np.pi,(96,4))])
    out=[]
    for a in pts:
        p=a-axis*(axis@a)/(axis@axis)
        t=p[None,:]+w[:,None]*axis
        M=np.empty((len(t),32,12),complex);M.fill(0)
        M[:,np.arange(32)[:,None],ids]=sign*np.exp(1j*(t@mid.reshape(-1,4).T).reshape(-1,32,3))
        L=2*np.eye(12)+M.conj().transpose(0,2,1)@M
        B=np.linalg.inv(L)@ref
        H=np.mean(wave[:,:,None]*np.tile(B,(1,3,3))*wave[:,None,:],axis=0)
        assert np.max(abs(H-H.conj().T))<1e-12
        ev=eigvalsh(H)
        out.append([*p,ev[0],ev[-1],np.count_nonzero(ev>1e-10)])
    name='axis' if axis@axis==1 else 'bond'
    np.savetxt('rp_'+name+'.csv',out,delimiter=',',header='p1,p2,p3,p4,min,max,rank_above_1e-10')
    print('Reflection',name,'36 by 36 matrices',len(out),'lowest eigenvalue',min(v[4] for v in out))
    assert min(v[4] for v in out)>-1e-11
if __name__=='__main__':check()
