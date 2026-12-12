"""Eight sign steps, distinguish a pure dipole reversal from mixed launch reversal."""
import runpy
from pathlib import Path
globals().update(runpy.run_path(str(Path(__file__).with_name('vacuum.py'))))
def solid_embed(name,v):
    x=np.zeros(50);i=g['geom'][name]['v_offset'];x[i:i+len(v)]=v/np.linalg.norm(v);return x
vD=(solid_embed('tetrahedron',g['geom']['tetrahedron']['points'][:,0])-solid_embed('octahedron',g['geom']['octahedron']['points'][:,0]))/np.sqrt(2)
d=g['Plinear']@vD;I=g['Iico'];d1=I[:,:3]@(I[:,:3].T@d);q1=d-d1
print('mixed launch normalized Iico components',I.T@d)
print('quadrupole to dipole norm ratio',np.linalg.norm(q1)/np.linalg.norm(d1))
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3]:
    x,y,z=g['geom']['dodecahedron']['points'].T;q2=g['Plinear']@solid_embed('dodecahedron',x*x-y*y+c*(x*x+y*y-2*z*z))
    print('c',c,'Q2 components',I.T@q2)
    def h(a,b,k,scale=1):return np.array([P@(C@(a*d1+b*q1+k*scale*q2))**2 for P in (P3,P5)])
    signs=list(itertools.product((-1,1),repeat=3))
    for scale in [1,.5]:
        F12=sum((a*k)*h(a,b,k,scale) for a,b,k in signs)/8
        FQ=sum((b*k)*h(a,b,k,scale) for a,b,k in signs)/8
        mixed=(h(1,1,1,scale)-h(-1,-1,1,scale))/2
        pureD=(h(1,1,1,scale)-h(-1,1,1,scale))/2
        assert np.linalg.norm(F12[1])<1e-12 and np.linalg.norm(FQ[0])<1e-12
        np.testing.assert_allclose(F12+FQ,mixed,atol=1e-12)
        print('scale',scale,'D1-Q2 demodulated',np.linalg.norm(F12,axis=1),'Q1-Q2 demodulated',np.linalg.norm(FQ,axis=1),'pure D reversal incl D1-Q1',np.linalg.norm(pureD,axis=1),'mixed reversal',np.linalg.norm(mixed,axis=1))
print('8-step protocol PASS')
