import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
import json

def run(seed=1,L=1,N=64,g=2,p=2,T=8,dt=.005,init='annulus'):
    k=fftfreq(N,1/N)/L; x,y=np.meshgrid(k,k,indexing='ij'); r=np.hypot(x,y); w=r**p
    cuts=np.array([2,3,4,6,8,12],float); masks=r[None,:,:]<=cuts[:,None,None]
    rng=np.random.default_rng(seed)
    if L==1 and N>64:
        base=np.exp(2j*np.pi*rng.random((64,64))); phases=base[(x.astype(int)%64),(y.astype(int)%64)]
    else: phases=np.exp(2j*np.pi*rng.random((N,N)))
    amp=((r>=1.5)&(r<=3.5)).astype(float) if init=='annulus' else np.exp(-.5*((r-6)/1.4)**2)
    c=amp*phases; c/=np.linalg.norm(c); u=ifft2(c)*N*N
    F=lambda u:fft2(u)/(N*N); I=lambda c:ifft2(c)*N*N
    def measure(u,random=False):
        c=F(u); n=abs(c)**2; grad=w*c+g*F(abs(u)**2*u); dc=-1j*grad
        low=c[None,:,:]*masks; ul=I(low); gl=w*low+g*F(abs(ul)**2*ul)
        El=(w*abs(low)**2).sum(axis=(1,2))+g/2*np.mean(abs(ul)**4,axis=(1,2))
        fl=-2*np.real(np.sum(np.conj(gl)*dc[None,:,:]*masks,axis=(1,2)))
        fa=-2*np.real(np.sum(np.conj(low)*dc[None,:,:],axis=(1,2)))
        al=(abs(low)**2).sum(axis=(1,2)); H=(w*n).sum()+g/2*np.mean(abs(u)**4)
        edge=n[(abs(x)>=N/(3*L))|(abs(y)>=N/(3*L))].sum()
        null=None
        if random:
            cr=abs(c)*np.exp(2j*np.pi*rng.random(c.shape)); ur=I(cr); dr=-1j*(w*cr+g*F(abs(ur)**2*ur)); lr=cr[None,:,:]*masks; vr=I(lr); gr=w*lr+g*F(abs(vr)**2*vr)
            null=-2*np.real(np.sum(np.conj(gr)*dr[None,:,:]*masks,axis=(1,2)))
        return n.sum(),H,edge,El,fl,al,fa,n,null
    steps=round(T/dt); dt=T/steps; lin=np.exp(-.5j*dt*w); stride=max(1,round(.025/dt)); times=[]; rows=[]
    for i in range(steps+1):
        if i%stride==0 or i==steps:
            times.append(i*dt); rows.append(measure(u,True))
        if i<steps:
            u=ifft2(fft2(u)*lin); u*=np.exp(-1j*g*dt*abs(u)**2); u=ifft2(fft2(u)*lin)
    t=np.array(times); mass=np.array([v[0] for v in rows]); H=np.array([v[1] for v in rows]); el=np.array([v[3] for v in rows]); flux=np.array([v[4] for v in rows]); al=np.array([v[5] for v in rows]); fa=np.array([v[6] for v in rows]); null=np.array([v[8] for v in rows]); n=np.mean([v[7] for v in rows[len(rows)//2:]],axis=0)
    edges=np.geomspace(1,16,25); spec=np.array([np.sum((w*n)[(r>=a)&(r<b)]) for a,b in zip(edges[:-1],edges[1:])]); counts=np.array([np.sum((r>=a)&(r<b)) for a,b in zip(edges[:-1],edges[1:])]); eligible=(counts>=8)&(spec>1e-5*H[0])
    trap=lambda x:np.trapezoid(x,t,axis=0)
    out=dict(seed=seed,L=L,N=N,g=g,p=p,init=init,dt=dt,T=T,H0=H[0],mass_error=np.max(abs(mass-1)),H_error=np.max(abs(H-H[0]))/H[0],edge_peak=max(v[2] for v in rows),cuts=cuts.tolist(),energy_flux=(trap(flux)/T).tolist(),energy_loss=((el[0]-el[-1])/T).tolist(),action_flux=(trap(fa)/T).tolist(),action_loss=((al[0]-al[-1])/T).tolist(),late_flux=(np.trapezoid(flux[len(t)//2:],t[len(t)//2:],axis=0)/(t[-1]-t[len(t)//2:])).tolist(),random_flux=(trap(null)/T).tolist(),energy_closure=np.max(abs(trap(flux)-(el[0]-el[-1])))/H[0],action_closure=np.max(abs(trap(fa)-(al[0]-al[-1]))),log_bins=edges.tolist(),log_kinetic=spec.tolist(),log_counts=counts.tolist(),eligible=eligible.tolist())
    assert out['mass_error']<1e-9 and out['H_error']<.003 and out['energy_closure']<.003 and out['action_closure']<.003, out
    return out

def main():
    configs=[{},dict(seed=2),dict(seed=3),dict(g=.5),dict(g=4),dict(g=0),dict(p=1.5),dict(p=2.5),dict(L=2,N=96),dict(N=96,dt=.0025),dict(init='broad')]
    rows=[]
    for cfg in configs:
        row=run(**cfg); rows.append(row); print(json.dumps(row),flush=True)
    with open('pct24_results.json','w') as f:json.dump(rows,f,indent=2)
if __name__=='__main__':main()
