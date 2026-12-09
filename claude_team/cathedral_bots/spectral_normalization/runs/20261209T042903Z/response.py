"""Conditional neutral-pair model, native spatial charge response. No target inputs."""
import numpy as np, json
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
from itertools import product
from functools import lru_cache
from pathlib import Path
x=np.load('native.npz');out=[]

def block_response(H,g,n,control,gmin):
    K=H@H;m=len(g); I=np.eye(m);G=np.diag(g)
    @lru_cache(None)
    def spec(l):
        A=K+l*I; B=np.block([[A,G],[G,-A]])
        ev,U=eigh(B,check_finite=False,driver='evd');assert ev[m]>min(g)-1e-8 and np.max(abs(ev[:m]+ev[:m-1:-1]))<1e-9
        return ev[:m],ev[m:],U[:,:m],U[:,m:]
    def ell(p):return round(float(6-2*np.cos(p).sum()),12)
    T=np.r_[np.ones(m),-np.ones(m)]
    k=2*np.pi/n; V=n**3; diam=long=trans=eps0=0.; density=np.zeros(3); freqs=np.array([0.,gmin,2*gmin])
    w={}; u={}
    for a,b,c in product(range(n),repeat=3):
        p=k*np.array([a,b,c]); lp=ell(p);lq=ell(p+np.array([k,0,0]))
        w.setdefault((lp,lq),np.zeros(3));w[lp,lq]+=np.array([1.,4*np.sin(p[0]+k/2)**2,4*np.sin(p[1])**2])/V
        u.setdefault(lp,np.zeros(2));u[lp]+=np.array([2*np.cos(p[0]),4*np.sin(p[0])**2])/V
    for l,(wd,we) in u.items():
        em,ep,Um,Up=spec(l); D=ep[:,None]-em[None,:]; J=abs(Up.conj().T@(T[:,None]*Um))**2
        diam+=wd*np.sum(T[:,None]*abs(Um)**2);eps0+=2*we*np.sum(J/D**3)
    for (lp,lq),(w0,wl,wt) in w.items():
        em,_,Um,_=spec(lp);_,ep,_,Up=spec(lq);D=ep[:,None]-em[None,:]; O=abs(Up.conj().T@Um)**2; J=abs(Up.conj().T@(T[:,None]*Um))**2
        assert np.max(abs(D*(Up.conj().T@Um)-(lq-lp)*(Up.conj().T@(T[:,None]*Um))))<2e-8
        density+=2*w0*np.array([np.sum(O*D/(D*D+f*f)) for f in freqs]);long+=2*wl*np.sum(J/D);trans+=2*wt*np.sum(J/D)
    khat2=4*np.sin(k/2)**2
    assert abs(diam-long)<5e-8*max(1.,abs(diam)),(diam,long,n,m)
    assert density[0]>=density[1]>=density[2]>=0
    return np.r_[eps0,density/khat2,diam,long,trans,(diam-trans)/khat2],spec.cache_info().currsize

def run(name,g,n,control):
    H=x[name]; _,lab=connected_components(csr_matrix(abs(H)>1e-10),directed=False);total=np.zeros(8);calls=0
    singles={}
    for i in np.unique(lab):
        ix=np.flatnonzero(lab==i)
        if len(ix)==1:
            key=round(float(g[ix[0]]),12);singles[key]=singles.get(key,0)+1;continue
        r,c=block_response(H[np.ix_(ix,ix)],g[ix],n,control,min(g));total+=r;calls+=c
    for gg,count in singles.items():
        r,c=block_response(np.zeros((1,1)),np.array([gg]),n,control,min(g));total+=count*r;calls+=c
    row=dict(chirality=name,control=control,n=n,g_min=float(min(g)),g_max=float(max(g)),eig_calls=calls,eps_gradient=total[0],eps_finite_k=total[1:4].tolist(),diamagnetic=total[4],longitudinal_paramagnetic=total[5],transverse_paramagnetic=total[6],magnetic_curvature=total[7]);out.append(row);print(json.dumps(row),flush=True);Path('results.json').write_text(json.dumps(out,indent=2))

if __name__=='__main__':
    for n in (4,6,8):
        for name in ('R','L'):
            run(name,x['gs'][0],n,'record_beta0')
    for name in ('R','L'):
        run(name,x['gs'][1],6,'record_beta3')
        run(name,np.full(444,np.sqrt(np.mean(x['gs'][0]**2))),6,'uniform_RMS_control')
    for n in (4,6,8):
        rows=[r for r in out if r['control']=='record_beta0' and r['n']==n]
        print('Q96_total',n,'epsilon_gradient',8*sum(r['eps_gradient'] for r in rows),'epsilon_k',8*np.sum([r['eps_finite_k'] for r in rows],axis=0),'magnetic',8*sum(r['magnetic_curvature'] for r in rows),flush=True)
