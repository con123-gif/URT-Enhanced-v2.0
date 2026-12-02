#!/usr/bin/env python3
"""2D compact gauge clock: exact small-excess-energy rate bound and flux."""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid

L=5; N=L*L; M=1.2; I=.9; C=1.1; kappa=.75; a0=3.; mu=.1
alpha=kappa-I*mu**2; astar=kappa*a0/alpha; qb=I*mu*astar**2
rng=np.random.default_rng(20261202)
grid=np.arange(N).reshape(L,L)
src=np.tile(grid.ravel(),2)
dst=np.r_[np.roll(grid,-1,axis=1).ravel(),np.roll(grid,-1,axis=0).ravel()]
D=np.zeros((2*N,N)); D[np.arange(2*N),dst]=1; D[np.arange(2*N),src]=-1
B=np.zeros((N,2*N))
for y in range(L):
    for x in range(L):
        j=grid[y,x]; right=grid[y,(x+1)%L]; up=grid[(y+1)%L,x]
        B[j,j]=1; B[j,N+right]=1; B[j,up]=-1; B[j,N+j]=-1
assert np.max(abs(B@D))==0
w=(grid.ravel()%L<2).astype(float); we=(w[src]+w[dst])/2
wp=np.array([np.mean(w[[grid[y,x],grid[y,(x+1)%L],grid[(y+1)%L,x],grid[(y+1)%L,(x+1)%L]]]) for y in range(L) for x in range(L)])

def unpack(z):
    return np.split(z,[N,2*N,3*N,4*N,6*N])

def run(name,ka,kj,kb):
    def terms(z):
        a,p,theta,q,A,E=unpack(z)
        d=D@theta-A; b=B@A; v=p/M; om=q/(I*a*a)
        F=ka*(D@a); J=kj*np.sin(d); H=kb*np.sin(b)
        onsite=p*p/(2*M)+kappa*(a-a0)**2/2+q*q/(2*I*a*a)
        bond=ka*(D@a)**2/2+kj*(1-np.cos(d))+E*E/(2*C)
        plaq=kb*(1-np.cos(b))
        excess=p*p/(2*M)+alpha*(a-astar)**2/2+(q-I*mu*a*a)**2/(2*I*a*a)
        return a,p,q,A,E,v,om,F,J,H,onsite,bond,plaq,excess
    def rhs(t,z):
        a,p,q,A,E,v,om,F,J,H,*_=terms(z)
        return np.r_[v,-D.T@F-kappa*(a-a0)+q*q/(I*a**3),om,-D.T@J,E/C,J-B.T@H]
    pulse=np.exp(-.5*((grid%L)**2+(grid//L)**2)).ravel()
    A=.025*B.T@pulse; E=.018*B.T@pulse
    # Divergence-free magnetic/electric packet, zero initial charge modulation.
    z0=np.r_[astar+.025*pulse,.025*pulse,np.zeros(N),np.full(N,qb),A,E]
    t=np.linspace(0,100,10001)
    sol=solve_ivp(rhs,(t[0],t[-1]),z0,t_eval=t,method='DOP853',rtol=2e-10,atol=2e-12)
    assert sol.success
    rows=[]
    for z in sol.y.T:
        a,p,q,A,E,v,om,F,J,H,on,bo,pl,ex=terms(z)
        total=on.sum()+bo.sum()+pl.sum(); excess=ex.sum()+bo.sum()+pl.sum()
        region=w@on+we@bo+wp@pl
        # Regional power, including link<->plaquette exchange.
        flow=(D@w)@(-.5*(F*(v[src]+v[dst])+J*(om[src]+om[dst])))
        mag=wp@(H*(B@(E/C)))-we@((E/C)*(B.T@H))
        # D@w = w_dst-w_src, so flow is the power into the region.
        gauss=np.max(abs(-D.T@E-(q-qb)))
        rows.append((total,excess,region,flow+mag,mag,gauss,a.min(),om.min(),om.max(),np.linalg.norm(H)))
    r=np.array(rows); delta=r[0,1]; amin=astar-np.sqrt(2*delta/alpha)
    assert amin>0
    rate=mu-np.sqrt(2*delta/I)/amin
    upper=mu+np.sqrt(2*delta/I)/amin
    assert rate>0
    assert r[:,7].min()>=rate-2e-9 and r[:,8].max()<=upper+2e-9
    assert np.max(abs(r[:,0]-r[0,0]))<1e-8
    assert np.max(abs(r[:,1]-delta))<1e-8
    assert r[:,5].max()<1e-10
    err=np.max(abs(r[:,2]-r[0,2]-np.r_[0,cumulative_trapezoid(r[:,3],t)]))
    assert err<1e-6,(name,err)
    z=sol.y[:,-1].copy(); before=terms(z); chi=rng.uniform(-3,3,N)
    z[2*N:3*N]+=chi; z[4*N:6*N]+=D@chi; after=terms(z)
    assert max(np.max(abs(before[i]-after[i])) for i in [6,7,8,9,10,11,12,13])<1e-13
    phase=sol.y[2*N:3*N]-sol.y[2*N:3*N,0,None]
    assert np.min(phase-rate*t)>-1e-8
    print(name,'excess',delta,'rate lower/upper',rate,upper,'actual',r[:,7].min(),r[:,8].max(),
          'flux',np.max(abs(r[:,3])),'mag flux',np.max(abs(r[:,4])),
          'mag current',np.max(r[:,9]),'continuity error',err,'energy drift',np.max(abs(r[:,0]-r[0,0])),'Gauss',r[:,5].max(),flush=True)
    return r

if __name__=='__main__':
    ones=np.ones(2*N); pl=np.ones(N)
    r=run('uniform',.72*ones,.58*ones,.6*pl)
    assert np.max(abs(r[:,4]))>1e-5
    r=run('random',.72*rng.uniform(.8,1.2,2*N),.58*rng.uniform(.8,1.2,2*N),.6*rng.uniform(.8,1.2,N))
    assert np.max(abs(r[:,4]))>1e-5
    profile=(1+(grid%L).ravel())**(-.65); profile/=profile.mean()
    r=run('power',.72*np.tile(profile,2),.58*np.tile(profile,2),.6*profile)
    assert np.max(abs(r[:,4]))>1e-5
    r=run('no magnetic plaquette',.72*ones,.58*ones,0*pl)
    assert np.max(abs(r[:,4]))==0
