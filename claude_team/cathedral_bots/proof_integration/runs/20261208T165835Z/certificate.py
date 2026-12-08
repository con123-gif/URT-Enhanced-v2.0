"""Conditional compact Haar transfer, neutral two-mode vacuum. Native NOV7 prefix only."""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.special import ive, roots_legendre
from scipy.sparse.linalg import LinearOperator, eigsh, cg
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={}; exec('\n'.join(l for l in p.read_text().split('def hidden_source')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
r,N=d['r'],d['N']; K=d['Cbridge'].copy();
for a in d['geom'].values():
    o,vv,e,f=[a[k] for k in ('offset','V','E','F')]; b1,b2=a['b1'],a['b2']; K[o:o+vv,o:o+vv]+=b1@b1.T; K[o+vv:o+vv+e,o+vv:o+vv+e]+=b2@b2.T; K[o+vv+e:o+vv+e+f,o+vv+e:o+vv+e+f]+=b2.T@b2
idx=[i for a in d['geom'].values() for i in range(a['offset'],a['offset']+a['V'])]; kv=K[np.ix_(idx,idx)]
v=(d['Eglobal'][:,2]+d['Eglobal'][:,6])/np.sqrt(2); lam=v@kv@v; face=d['C']@d['Plinear']@v; g=np.array([np.linalg.norm(d[s]@(face**2))/np.sqrt(N) for s in ('P3','P5')]); E=np.array([18.,16.])
for i,s in enumerate(('P3','P5')): assert np.linalg.norm(d['Hbits']@d['Uh']@d[s]-E[i]*d['Uh']@d[s])<1e-10
assert np.linalg.eigvalsh(K)[46]<1e-8 and np.linalg.eigvalsh(K)[47]>1e-8
assert np.sum(np.linalg.eigvalsh(d['Hbits'])<1e-8)==2
print('native r, stiffness, portal gains: %.12g %.12g %.12g %.12g'%(r,lam,*g))

def solve(n,L,m,kind,sector=0,source=True):
    # Dimensionless radial coordinate x=r|z|, y=r|h|; flat measure x dx y dy.
    a,w=roots_legendre(n); x=(a+1)*L/2; w=w*L/2*x; xx=x[:,None,None]; yy=x[None,:,None]
    t=2*np.pi*np.arange(256)/256; c=np.cos(t); c2=np.cos(2*t)
    h=np.exp(-x[:,None,None]**2*(1-c)-x[None,:,None]**2*(1-c2)); Z=h.mean(2)
    f=np.stack([(h*np.cos(j*t)).mean(2)/Z for j in (1,2,24)])
    second=np.stack([(h*np.cos(j*t)**2).mean(2)/Z for j in (1,2,24)])
    mixed=(h*c*c2).mean(2)/Z
    phase=2*np.pi*np.arange(m)/m; cs=np.cos(phase)[None,None,:]
    if kind=='soft': V=np.zeros((n,n,m)); f0=0
    else:
        f0=g[sector] if source else 0.
        V=.5*(lam*xx**2+E[sector]*yy**2)/r**2 + (np.dot(g,g) if source else 0.)*xx**4/(4*r**4)-f0*xx**2*yy*cs/r**3
    W=np.sqrt(Z[:,:,None]*np.exp(-V))*np.ones((1,1,m)); shape=W.shape; size=W.size
    # Neutral angular basis exp(i k(2 arg z-arg h)); FFT modes carry (2k,-k).
    orders=abs(np.fft.fftfreq(m)*m).round().astype(int)
    u=x[:,None]*x; common=np.exp(-.5*(x[:,None]-x)**2)*np.sqrt(w[:,None]*w)
    A=np.array([common*ive(2*k,u) for k in orders]); B=np.array([common*ive(k,u) for k in orders])
    def mul(z):
        z=np.fft.fft(W*z.reshape(shape),axis=2).transpose(2,0,1)
        z=A@z@B; z=np.fft.ifft(z.transpose(1,2,0),axis=2).real
        return (W*z).ravel()
    T=LinearOperator((size,size),matvec=mul,dtype=float)
    ev,U=eigsh(T,k=2,which='LA',v0=np.ones(size)+.01*np.arange(size)/size,tol=2e-11); l=ev[-1]; psi=U[:,-1]; psi*=np.sign(psi.sum()); prob=psi.reshape(shape)**2
    gap=-np.log(ev[-2]/l); residual=np.linalg.norm(mul(psi)-l*psi)/l; assert residual<1e-9
    def mean(a):return np.sum(prob*a)
    mu=np.array([mean(a[:,:,None]) for a in f]); vs=[((a[:,:,None]-b)*psi.reshape(shape)).ravel() for a,b in zip(f,mu)]
    op=LinearOperator((size,size),matvec=lambda z:z-mul(z)/l+psi*np.dot(psi,z),dtype=float)
    sol=[]
    for v0 in vs:
        z,info=cg(op,v0,rtol=1e-10,atol=1e-14); assert info==0; sol.append(z-v0)
    chi=np.array([mean(a[:,:,None])-b*b+2*np.dot(v0,z) for a,b,v0,z in zip(second,mu,vs,sol)])
    cross=mean(mixed[:,:,None])-mu[0]*mu[1]+2*np.dot(vs[0],sol[1]); assert abs(np.dot(vs[0],sol[1])-np.dot(vs[1],sol[0]))<1e-8
    assert min(chi)>0 and chi[0]*chi[1]>=cross*cross-1e-10
    out=np.array([l,gap,mean(xx**2)/r**2,mean(yy**2)/r**2,mean(cs),mean(xx**2*yy*cs)/r**3,*mu,*chi,cross])
    return out

for kind,s,source in [('soft',0,False),('active',0,True),('active',1,True),('active',0,False),('active',1,False)]:
    results=[]
    for n,L,m in [(28,7.,16),(40,9.,24),(52,11.,32)]:
        a=solve(n,L,m,kind,s,source); results.append(a)
        print(kind,s,source,n, ' '.join('%.10g'%z for z in a),flush=True)
    err=np.max(abs(results[-1]-results[-2])); print('refinement absolute max %.4g'%err,flush=True); assert err<2e-4
    if kind=='active' and source: assert results[-1][4]>0 and results[-1][5]>0
    else: assert abs(results[-1][4])<1e-9
print('PASS')
