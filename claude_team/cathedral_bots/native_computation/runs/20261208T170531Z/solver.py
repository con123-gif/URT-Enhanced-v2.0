"""Run with path to unmodified NOV7 python source. No target or Delta used."""
import sys, numpy as np
from scipy.special import ndtri, roots_laguerre
from scipy.stats import qmc
from pathlib import Path
src=Path(sys.argv[1]).read_text().split('def entropy_response(')[0]
src='\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta=')))
ns={};exec(compile(src,'NOV7 prefix','exec'),ns)
r=ns['r']; P=ns['Eglobal']; C=ns['C']; F=C@ns['Plinear']; P3=ns['P3'];P5=ns['P5'];
idx=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in ns['geom'].values()]); D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(idx,idx)]
# Mixed one-dimensional slice and full collective 3+5 subspace.
V1=(P[:,0]+P[:,3])[:,None]/np.sqrt(2)
print('projected vertex stiffness',np.linalg.eigvalsh(P.T@K@P),flush=True)

def evaluate(z,V,flux):
    n=z.shape[1]; m=np.arange(n); k=V.T@K@V
    lam=lambda q: 2-2*np.cos(q*flux/n-2*np.pi*m/n)
    d=lambda q: 2*q/n*np.sin(q*flux/n-2*np.pi*m/n)
    dd=lambda q: 2*(q/n)**2*np.cos(q*flux/n-2*np.pi*m/n)
    zz=np.fft.fft(z,axis=1,norm='ortho'); power=np.sum(abs(zz)**2,axis=-1)
    s=.5*np.einsum('bni,ij,bnj->b',z.conj(),k,z).real+.5*r*r*(power@lam(1))
    j=.5*r*r*(power@d(1)); t=.5*r*r*(power@dd(1))
    f=(z@(F@V).T)**2
    hpow=[]
    for mu,proj in [(18,P3),(16,P5)]:
        h=f@proj; hp=np.sum(abs(np.fft.fft(h,axis=1,norm='ortho'))**2,axis=-1); a=mu+r*r*lam(2); ap=r*r*d(2); app=r*r*dd(2)
        s+=hp@(.25-.5/a); j+=.5*(hp@(ap/a**2));t+=.5*(hp@(app/a**2-2*ap**2/a**3));hpow.append(hp)
    # full 62 history Gaussian determinant on quotient, not just sourced modes
    det=detj=dett=0.
    for mu,g in [(10,12),(16,30),(18,20)]:
        a=mu+r*r*lam(2); ap=r*r*d(2); app=r*r*dd(2)
        det+=g*np.log(a).sum();detj+=g*np.sum(ap/a);dett+=g*np.sum(app/a-(ap/a)**2)
    return s,j,t,det,detj,dett

def sums(z,V,logref,flux=0.,step=.02):
    s,j,t,det,dj,dt=evaluate(z,V,flux); w=np.exp(logref-s); sm=w.sum(); w/=sm
    mean=w@j; chi=w@t-(w@(j*j)-mean**2)+dt
    sp,*_,dp,_,_=evaluate(z,V,flux+step);sn,*_,dn,_,_=evaluate(z,V,flux-step)
    fd=(-np.log(w@np.exp(s-sp)) -np.log(w@np.exp(s-sn)) + dp+dn-2*det)/step**2
    return np.array([chi,fd,mean+dj,1/np.sum(w*w)/len(w),sm/len(w)])

def quad(order):
    u,w=roots_laguerre(order); angles=2*np.pi*np.arange(4*order)/(4*order)
    a,b,c=np.meshgrid(u,u,angles,indexing='ij'); wa,wb,_=np.meshgrid(w,w,angles,indexing='ij'); weight=(wa*wb).ravel();
    m=(V1.T@K@V1).item()+2*r*r
    z=np.stack([np.sqrt(2*a/m),np.sqrt(2*b/m)*np.exp(1j*c)],axis=-1).reshape(-1,2,1)
    logref=(a+b).ravel()+np.log(np.maximum(weight,1e-300))
    return sums(z,V1,logref)

def sample(n,V,pow,seed):
    k=V.T@K@V; l,U=np.linalg.eigh(k); dim=V.shape[1]; m=np.arange(n)
    inv=np.sqrt(1/(l[None,:]+r*r*(2-2*np.cos(2*np.pi*m/n))[:,None]))
    u=qmc.Sobol(2*n*dim,scramble=True,seed=seed).random_base2(pow); a=ndtri(u).reshape(-1,2,n,dim)
    z=np.fft.ifft((a[:,0]+1j*a[:,1])*inv,axis=1,norm='ortho')@U.T
    logref=.5*np.sum(a*a,axis=(1,2,3));return sums(z,V,logref)

if __name__=='__main__':
    print('columns: curvature connected, curvature free energy FD, mean current, ESS fraction, mean weight (quadrature last two not comparable)',flush=True)
    print('one mode source norms',*[np.linalg.norm(p@(F@V1)**2) for p in [P3,P5]],flush=True)
    for o in [8,16,24,32]: print('quadrature',o,quad(o),flush=True)
    for n,V in [(2,V1),(2,P),(4,P),(8,P),(24,P)]:
        for pow in [10,12,14]:
            if n==24 and pow==14:continue
            res=np.array([sample(n,V,pow,s) for s in range(4)])
            print('QMC',n,V.shape[1],2**pow,'mean',res.mean(0),'SEM',res.std(0,ddof=1)/2,flush=True)
