import numpy as np
from pathlib import Path
from scipy.linalg import eigh
import hashlib,sys
p=Path(sys.argv[1]); assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
source=p.read_text().split('# For any 50-component')[0];source='\n'.join(x for x in source.splitlines() if not x.startswith(('Delta=','eta=')))
ns={};exec(compile(source,'nov7_prefix','exec'),ns)
C,P3,P5,D,Cbridge,Plinear,geom,N,r,theta=(ns[x] for x in ['C','P3','P5','D','Cbridge','Plinear','geom','N','r','theta'])
P=P3+P5;R=C@Plinear; G=R@R.T
inds=np.concatenate([np.arange(d['offset'],d['offset']+d['V']) for d in geom.values()]);K=(D@D+Cbridge)[np.ix_(inds,inds)]
lam,V=eigh(K); assert lam.min()>-1e-10
# exact active support is orthogonal to per-solid constants.
Ksource=R@V
print('K support eigenvalue range',lam[np.linalg.norm(Ksource,axis=0)>1e-9].min(),lam.max())
M=np.zeros((20,20))
for j in range(N):
    eig=lam+r*r*(2-2*np.cos(2*np.pi*j/N-theta));assert eig.min()>0
    M+=(Ksource/np.sqrt(eig))@Ksource.T/N
W=P*M
DD=np.zeros(50)
for key,sign in [('tetrahedron',1),('octahedron',-1)]:
    d=geom[key]; i=d['v_offset'];DD[i:i+d['V']]=sign*d['Pdip'][:,0]/np.sqrt(2)
print('D stiffness residual',np.linalg.norm(K@DD-9*DD))
u=R@DD
for label,ps,c in [('P5',P5,(2+np.sqrt(5))/3),('P3',P3,np.sqrt(5)-8/3)]:
    QQ=np.zeros(50);d=geom['dodecahedron']; x,y,z=d['points'].T; q=x*x-y*y+c*(x*x+y*y-2*z*z); i=d['v_offset'];QQ[i:i+len(q)]=q/np.linalg.norm(q);v=R@QQ
    print(label,'Q stiffness residual',np.linalg.norm(K@QQ-2*QQ),'mixed null',np.linalg.norm(ps@(2*u*v)))
    def calc(mu):
        h=P@(mu*mu)
        classical=mu*(G@(mu*h))
        wick=(G*M)@h+2*mu*(G@(W@mu))
        # Independent direct contraction of <X_f X_a* X_b^2>.
        direct=np.einsum('fa,ab,fa,b->f',G,P,M,mu**2)+2*np.einsum('fa,ab,ba,f,b->f',G,P,M,mu,mu)
        assert np.linalg.norm(wick-direct)<1e-12
        return classical,wick
    def half(a,b):
        plus=calc(a*u+b*v);minus=calc(-a*u+b*v)
        return [ps@(x-y)/24 for x,y in zip(plus,minus)]
    cc,ww=half(1,1); cc2,ww2=half(.5,1);cc3,ww3=half(1,.5)
    print('coefficient norms',np.linalg.norm(cc),np.linalg.norm(ww),np.linalg.norm(cc+ww))
    print('halving D residuals',np.linalg.norm(cc2-cc/8),np.linalg.norm(ww2-ww/2))
    print('halving Q residuals',np.linalg.norm(cc3-cc/2),np.linalg.norm(ww3-ww/2))
