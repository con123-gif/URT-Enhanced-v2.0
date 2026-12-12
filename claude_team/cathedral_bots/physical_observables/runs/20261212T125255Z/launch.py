"""Reproduce both manager launch settings and measure interface angular mixing."""
import runpy
from pathlib import Path
globals().update(runpy.run_path(str(Path(__file__).with_name('vacuum.py'))))
def solid_embed(name,v):
    x=np.zeros(50);i=g['geom'][name]['v_offset'];x[i:i+len(v)]=v/np.linalg.norm(v);return x
vD=(solid_embed('tetrahedron',g['geom']['tetrahedron']['points'][:,0])-solid_embed('octahedron',g['geom']['octahedron']['points'][:,0]))/np.sqrt(2)
d=g['Plinear']@vD; Dp=g['Iico'][:,:3]@g['Iico'][:,:3].T; Qp=g['Iico'][:,3:]@g['Iico'][:,3:].T
print('\nmanager physical launch input norms D,Q',np.linalg.norm(Dp@d),np.linalg.norm(Qp@d),'mode residual',np.linalg.norm(K@vD-(vD@K@vD)*vD))
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3]:
    x,y,z=g['geom']['dodecahedron']['points'].T; vQ=solid_embed('dodecahedron',x*x-y*y+c*(x*x+y*y-2*z*z));q=g['Plinear']@vQ
    m=2*(C@d)*(C@q);print('c',c,'Q launch D,Q',np.linalg.norm(Dp@q),np.linalg.norm(Qp@q),'half diff norms',np.linalg.norm(P3@m),np.linalg.norm(P5@m),'quadrupole mode residual',np.linalg.norm(K@vQ-(vQ@K@vQ)*vQ))
