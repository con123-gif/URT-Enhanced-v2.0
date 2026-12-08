import hashlib, sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
p=Path(sys.argv[1]); raw=p.read_bytes()
sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
# Strip unused rail assignments; build actual native operators, not target tests.
s=raw.decode().split('def history_source_solve')[0]
s='\n'.join(x for x in s.splitlines() if not x.startswith(('Delta=','eta=')))
g={}; exec(compile(s,str(p),'exec'),g)
N,r=g['N'],g['r']; clock=g['clock_laplacian']; H=g['Hbits']; U=g['Uh']
assert np.linalg.norm(U.T@U-g['Ph'])<1e-10
assert np.linalg.norm(H@U@ g['P3']-18*U@g['P3'])<1e-10
assert np.linalg.norm(H@U@ g['P5']-16*U@g['P5'])<1e-10
# Actual on-site geometry stiffness (edge block b2 b2^T, not D^2).
K=g['Cbridge'].copy()
for item in g['geom'].values():
    o,V,E,F=[item[x] for x in ('offset','V','E','F')]; b1,b2=item['b1'],item['b2']
    K[o:o+V,o:o+V]+=b1@b1.T
    K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T
    K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
assert eigvalsh(K)[0]>-1e-10
assert np.count_nonzero(abs(eigvalsh(K))<1e-9)==47
assert np.count_nonzero(abs(eigvalsh(H))<1e-9)==2
print('native blob',sha,'nulls 47,2')
# Gauge-distributed exact clock spectrum, and analytic sin^2 lower envelope.
b=2*r*r/(np.pi*N)**2
maxerr=0.; slack=1e10
for phi in np.linspace(-np.pi,np.pi,97):
    links=np.full(N,phi/N)+0.37*np.sin(2*np.pi*np.arange(N)/N)
    for q in [1,2]:
        ev=eigvalsh(clock(links,q)); d=abs((q*phi+np.pi)%(2*np.pi)-np.pi)
        exact=4*np.sin(d/(2*N))**2
        maxerr=max(maxerr,abs(ev[0]-exact))
        slack=min(slack,.5*r*r*ev[0]-b*np.sin(phi)**2)
assert maxerr<1e-12 and slack>-1e-12
print('194 native clock checks; max spectrum error %.3e; min slack %.3e'%(maxerr,slack))
# Fourier Ritz solution of comparison rotor, NOT full many-body ground state.
# a=1 merely a dimensionless control, not a derived inertia.
a=1.; print('R, rotor energy at cutoff 80, analytic lower bound, free-static minimum')
for R in [1,10,100,1000]:
    def energy(cut):
        m=np.arange(-cut,cut+1,dtype=float); v=b*R*R
        A=diags([np.full(len(m)-2,-v/4),a*m*m+v/2,np.full(len(m)-2,-v/4)],[-2,0,2],format='csc')
        return eigsh(A,k=1,which='SA',tol=1e-11,v0=np.ones(len(m)))[0][0]
    e1,e2=energy(60),energy(80)
    lb=np.sqrt(a*b)*R/(1+2*np.sqrt(a/b)/R)
    assert abs(e1-e2)<1e-7 and e2>=lb-1e-9
    print('%4d %.10f %.10f 0'%(R,e2,lb))
print('All local assertions passed; comparison only, no physical inertia or population derived.')
