import numpy as np
from scipy.linalg import eigh, solve, eigh_tridiagonal
def measure(t,kind,n=361):
    if kind=='sextic': s=t**.25; limit=6
    elif kind=='harmonic': s=t**.5; limit=9
    else: s=t**(1/3); limit=7
    L=min(np.pi,limit*s) if kind in ('compact','golden') else limit*s
    u=np.linspace(-L,L,n,endpoint=False)+L/n; d=2*L/n
    a=u[:,None]; b=u[None,:]
    if kind in ('compact','golden'):
        v=2*(np.cos((a+b)/2)*np.cos((a-b)/2)-1)**2+2*(np.cos((a+b)/2)*np.sin((b-a)/2))**2
        if kind=='golden': v+=((1+np.sqrt(5))/2)*((1-np.cos(a))+(1-np.cos(b)))/2
        f=np.sin(u)
    else:
        m={'quartic':2,'sextic':3,'harmonic':1}[kind]
        v=(a-b)**2/2+(a**(2*m)+b**(2*m))/4; f=u
    K=np.exp(-v/t)*d/np.sqrt(2*np.pi*t)
    ev,U=eigh(K,subset_by_index=[n-2,n-1]); lam=ev[-1]; ground=U[:,-1]; ground*=np.sign(ground[n//2]); assert np.max(abs(ground-ground[::-1]))<1e-9
    z=f*ground; z-=ground*(ground@z)
    R=K/lam; y=solve(np.eye(n)-R+np.outer(ground,ground),z,assume_a='sym')
    var=z@z; chi=(2*z@y-var)/t; gap=-np.log(ev[-2]/lam)
    assert chi>0 and gap>0 and np.linalg.norm((np.eye(n)-R)@y-z)<1e-8
    return var,chi,gap,lam
def continuum(m,n=2401,L=8):
    x=np.linspace(-L,L,n); dx=x[1]-x[0]; x=x[1:-1]; diag=1/dx**2+x**(2*m)/2; off=np.full(len(x)-1,-.5/dx**2)
    ev,U=eigh_tridiagonal(diag,off,select='i',select_range=(0,39)); z=x*U[:,0]; amp=U[:,1:].T@z
    return z@z,2*np.sum(amp**2/(ev[1:]-ev[0])),ev[1]-ev[0]
if __name__=='__main__':
    print('continuum',[(m,continuum(m)) for m in [1,2,3]])
    for kind in ['compact','quartic','sextic','harmonic','golden']:
        rows=[]
        for t in [1e-2,1e-3,1e-4,1e-5,1e-6]:
            a=measure(t,kind,361); b=measure(t,kind,481); err=max(abs(np.array(a)-b)/np.maximum(np.abs(b),1e-15)); assert err<.003,(kind,t,err); rows.append(b)
            print(kind,t,*b,'ref',err,flush=True)
        var,chi,gap,_=np.array(rows).T; print('slopes last decade',kind,np.log(var[-1]/var[-2])/np.log(.1),-np.log(chi[-1]/chi[-2])/np.log(.1),np.log(gap[-1]/gap[-2])/np.log(.1),'random independent chi',var[-1]/1e-6,flush=True)
    rng=np.random.default_rng(681204)
    for t in [1e-3,1e-6]:
        n=481; L=7*t**(1/3); u=np.linspace(-L,L,n,endpoint=False)+L/n; d=2*L/n; a=u[:,None]; b=u[None,:]
        v=2*(np.cos((a+b)/2)*np.cos((a-b)/2)-1)**2+2*(np.cos((a+b)/2)*np.sin((b-a)/2))**2
        assert np.max(abs(v-(3-2*np.cos(a)-2*np.cos(b)+np.cos(a+b))))<5e-15
        K=np.exp(-v/t)*d/np.sqrt(2*np.pi*t); ev,U=eigh(K,subset_by_index=[n-1,n-1]); g=U[:,0]; f=np.sin(u)
        samples=f[rng.choice(n,size=(8192,128),p=g*g)]; shuffled=np.var(samples.sum(axis=1))/(128*t); expect=np.sum(g*g*f*f)/t; assert abs(shuffled/expect-1)<.06
        h=t*.001; vals=[]
        for x in [-h,0,h]:
            A=K*np.exp(x*(f[:,None]+f[None,:])/(2*t)); vals.append(np.log(eigh(A,subset_by_index=[n-1,n-1],eigvals_only=True)[0]))
        fd=t*(vals[0]+vals[2]-2*vals[1])/h**2; chi=measure(t,'compact',481)[1]; assert abs(fd/chi-1)<.0001
        print('random and field checks',t,shuffled,expect,fd,chi)
