"""Leading cubic-only Lorentzian continuum return model (conditional)."""
from pathlib import Path
exec(Path(__file__).with_name('shell_recycling.py').read_text().split('records=[]')[0])
from numpy.polynomial.legendre import leggauss
k=int(np.argmin(ys[0]));M=np.repeat(ys[:,k],4);emin=min(x[i,m]+x[j,(k-m)%N] for i in range(len(B)) for j in range(len(B)) for m in n if np.linalg.norm(T[i,j])>1e-10)
# At a general pair energy E, the decay-width tensor F(E)F(E)^T uses
# parent external-state normalization 1/(2E). Replace it by 1/(2M_s).
# Hamiltonian spectral density J(E) = sqrt(E/M) F F^T sqrt(E/M)/(2pi).
# Fermi golden rule gives Gamma_s=2pi J_ss(M_s). This leading-order
# Friedrichs truncation omits the contact, real counterterms and higher Fock
# sectors; finite UV cutoffs are controls, not physical inputs selected.
def J(E):
    f,_=shell(k,E);a=np.sqrt(E/M);f=a[:,None]*f
    return f@f.T/(2*np.pi)
for i,mi in enumerate(ys[:,k]):
    f,_=shell(k,mi);ix=slice(i*4,(i+1)*4)
    assert np.max(abs(2*np.pi*J(mi)[ix,ix]-f[ix]@f[ix].T))<1e-12
print('cutoff continuum: k, threshold, parent masses',k,emin,M[[0,4]].tolist())
print('columns cutoff ratio, node count, input, t, p3, p5, total probability')
# Spectral moment compression, exact Schur resolvent for quadrature model.
for cutoff in [1.25,2.]:
    last=None
    for nodes in [48,96,192,384]:
        zz,ww=leggauss(nodes);hi=cutoff*M[0];en=(hi+emin)/2+(hi-emin)*zz/2;weight=(hi-emin)*ww/2
        cols=[];ener=[]
        for E,dE in zip(en,weight):
            ev,U=eigh(J(E));assert ev.min()>-1e-12
            ok=ev>1e-15;cc=U[:,ok]*np.sqrt(ev[ok]*dE);cols.append(cc);ener.extend([E]*cc.shape[1]);assert np.linalg.norm(cc@cc.T-J(E)*dE)<1e-12
        C=np.concatenate(cols,axis=1);ener=np.array(ener);H=np.diag(np.r_[M,ener]);H[:8,8:]=C;H[8:,:8]=C.T
        ev,U=eigh(H);u=U[:8]
        assert np.linalg.norm((u*ev)@u.T-np.diag(M))<1e-10
        assert np.linalg.norm((u*ev**2)@u.T-(np.diag(M**2)+C@C.T))<1e-9
        z=M[0]+.1j;direct=(u/(z-ev))@u.T;schur=np.linalg.inv(np.diag(z-M)-(C/(z-ener))@C.T);assert np.linalg.norm(direct-schur)<1e-10
        res=[]
        for i in range(2):
            ix=slice(i*4,(i+1)*4)
            for t in [10.,50.,100.]:
                ph=np.exp(-1j*t*ev);parent=(u*ph)@u[ix].T;full=(U*ph)@u[ix].T
                p=[np.linalg.norm(parent[:4])**2/4,np.linalg.norm(parent[4:])**2/4];norm=np.linalg.norm(full)**2/4
                energy=np.sum(ev[:,None]*abs(ph[:,None]*u[ix].T)**2)/4
                assert abs(norm-1)<1e-10 and abs(energy-M[4*i])<1e-10
                res.append(p)
                if nodes==384 or '--verbose' in sys.argv:print(cutoff,nodes,i,t,*p,norm)
        assert np.max(abs(np.array(res)[:3,1]-np.array(res)[3:,0]))<1e-12
        if last is not None:print('refinement discrepancy',cutoff,nodes,float(np.max(abs(np.array(res)-last))))
        last=np.array(res)
print('PASS')
