"""Neutral three-mode interacting Haar vacuum. Run joint.py PATH_TO_NOV7."""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.special import ive, roots_legendre
from scipy.sparse.linalg import LinearOperator, eigsh, cg
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={}; exec('\n'.join(l for l in p.read_text().split('def hidden_source')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
r,N=d['r'],d['N']; K=d['Cbridge'].copy()
for a in d['geom'].values():
    o,v,e,f=[a[k] for k in ('offset','V','E','F')]; b1,b2=a['b1'],a['b2']; K[o:o+v,o:o+v]+=b1@b1.T; K[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T; K[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=b2.T@b2
idx=[i for a in d['geom'].values() for i in range(a['offset'],a['offset']+a['V'])]; v=(d['Eglobal'][:,2]+d['Eglobal'][:,6])/np.sqrt(2); lam=v@K[np.ix_(idx,idx)]@v
face=d['C']@d['Plinear']@v; g=np.array([np.linalg.norm(d[s]@(face**2))/np.sqrt(N) for s in ('P3','P5')]); E=np.array([18.,16.]); assert min(g)>0

def radial(n,L):
    a,w=roots_legendre(n); x=(a+1)*L/2; w=w*L/2*x
    u=x[:,None]*x; C=np.exp(-.5*(x[:,None]-x)**2)*np.sqrt(w[:,None]*w)
    return x, lambda k:C*ive(abs(k),u)

def solve(nx,nh,Lx,Lh,m,kind):
    x,A=radial(nx,Lx); y,B=radial(nh,Lh)
    X=x[:,None,None]; Y=y[None,:,None]; Z=y[None,None,:]
    t=2*np.pi*np.arange(128)/128; c=np.cos(t); c2=np.cos(2*t)
    a=np.exp(-X[...,None]**2*(1-c)); b=np.exp(-(Y[...,None]**2+Z[...,None]**2)*(1-c2))
    if kind=='independent':
        H=a.mean(-1)*b.mean(-1); f1=(a*c).mean(-1)/a.mean(-1); f2=(b*c2).mean(-1)/b.mean(-1); f12=f1*f2; s1=(a*c*c).mean(-1)/a.mean(-1); s2=(b*c2*c2).mean(-1)/b.mean(-1)
    else:
        h=a*b; H=h.mean(-1); f1=(h*c).mean(-1)/H; f2=(h*c2).mean(-1)/H; f12=(h*c*c2).mean(-1)/H; s1=(h*c*c).mean(-1)/H; s2=(h*c2*c2).mean(-1)/H
    # Phase 1 and 2 are each 2 arg(vertex) - arg(history_s).
    phase=2*np.pi*np.arange(m)/m; c3=np.cos(phase)[None,None,None,:,None]; c5=np.cos(phase)[None,None,None,None,:]
    X=X[...,None,None]; Y=Y[...,None,None]; Z=Z[...,None,None]; q3=X**2*Y*c3/r**3; q5=X**2*Z*c5/r**3
    gain=g if kind!='disabled' else np.zeros(2)
    V=.5*(lam*X**2+18*Y**2+16*Z**2)/r**2+np.dot(gain,gain)*X**4/(4*r**4)-gain[0]*q3-gain[1]*q5
    W=np.sqrt(H[...,None,None]*np.exp(-V))*np.ones((1,1,1,m,m)); shape=W.shape; size=W.size
    k=np.rint(np.fft.fftfreq(m)*m).astype(int); AA=np.array([[A(2*(i+j)) for j in k] for i in k]); BB=np.array([B(i) for i in k])
    def mul(a):
        a=np.fft.fftn(W*a.reshape(shape),axes=(3,4)).transpose(3,4,0,1,2)
        a=np.einsum('klai,klijh->klajh',AA,a,optimize=True)
        a=np.einsum('kbj,klajh->klabh',BB,a,optimize=True)
        a=np.einsum('lch,klabh->klabc',BB,a,optimize=True)
        # With even m, Nyquist alias can violate real conjugacy when one mode is Nyquist.
        # Project both Nyquist lines out before inverse FFT, a symmetric Galerkin cutoff.
        if m%2==0: a[m//2,:,:,:,:]=0; a[:,m//2,:,:,:]=0
        return (W*np.fft.ifftn(a.transpose(2,3,4,0,1),axes=(3,4)).real).ravel()
    T=LinearOperator((size,size),matvec=mul,dtype=float)
    ev,U=eigsh(T,k=2,which='LA',v0=np.ones(size),tol=1e-9); l=ev[-1]; psi=U[:,-1]; psi*=np.sign(psi.sum()); residual=np.linalg.norm(mul(psi)-l*psi)/l; assert residual<1e-8
    prob=psi.reshape(shape)**2; mean=lambda a:np.sum(prob*a)
    m3=mean(Y**2)/r**2; m5=mean(Z**2)/r**2
    f=[f1[...,None,None],f2[...,None,None]]; mus=np.array([mean(a) for a in f]); vs=[((a-b)*psi.reshape(shape)).ravel() for a,b in zip(f,mus)]
    op=LinearOperator((size,size),matvec=lambda a:a-mul(a)/l+psi*np.dot(psi,a),dtype=float)
    sol=[]
    for v0 in vs:
        a,info=cg(op,v0,rtol=1e-9,atol=1e-13); assert info==0; sol.append(a-v0)
    chi=np.array([mean(s[...,None,None])-b*b+2*np.dot(v0,a) for s,b,v0,a in zip([s1,s2],mus,vs,sol)])
    cross=mean(f12[...,None,None])-np.prod(mus)+2*np.dot(vs[0],sol[1]); assert abs(np.dot(vs[0],sol[1])-np.dot(vs[1],sol[0]))<1e-7
    coh=mean(np.cos(phase[:,None]-phase[None,:])[None,None,None,:,:]); out=np.array([l,-np.log(ev[-2]/l),mean(X**2)/r**2,m3,m5,m5/(m3+m5),mean(q3),mean(q5),coh,*mus,*chi,cross])
    assert np.all(np.isfinite(out)) and min(chi)>0
    return out

for kind in ['joint','disabled','independent']:
    rows=[]
    for nx,nh,Lx,Lh,m in [(16,12,4.,2.5,7),(20,18,5.,3.,7),(22,20,5.,3.,7)]:
        a=solve(nx,nh,Lx,Lh,m,kind); rows.append(a)
        print(kind,nx,nh,m,' '.join('%.10g'%z for z in a),flush=True)
    err=np.max(abs(rows[-1]-rows[-2])); print('refinement absolute max %.4g'%err,flush=True); assert err<2e-5
    if kind=='disabled': assert max(abs(rows[-1][6:9]))<1e-8
    else: assert min(rows[-1][6:9])>0
print('PASS')
