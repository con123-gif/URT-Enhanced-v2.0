"""Native v61 triangular strip, new slice-local NOV7 scalar hypothesis.
Run strip.py PATH_TO_NOV7_SOURCE. Uses solver.py's original geometry prefix."""
from solver import *
from scipy.special import iv, ive
from scipy.linalg import eigh
# Four spatial vertices, shifted top square. Every edge is an actual native link.
bottom=np.array([[0,0,0,0],[0,1,0,0],[0,1,1,0],[0,0,1,0]],float)
top=bottom+np.array([1,.5,.5,.5]); pts=np.vstack([bottom,top]); triangles=[]
for i in range(4):
 j=(i+1)%4
 if np.allclose(abs(pts[j+4]-pts[i]),[1,.5,.5,.5]):
    triangles.extend([(i,j,j+4),(i,j+4,i+4)])
 else:
    triangles.extend([(i,j,i+4),(j,j+4,i+4)])
from collections import Counter
edges=Counter()
for tri in triangles:
 for i,j in zip(tri,tri[1:]+tri[:1]):
    d=abs(pts[i]-pts[j]); assert np.array_equal(d,[1,.5,.5,.5]) or (d[0]==0 and d[1:].sum()==1)
    edges[tuple(sorted((i,j)))]+=1
assert len(triangles)==8 and Counter(edges.values())=={1:8,2:8}
print('native strip triangles',triangles, 'boundary/internal edges',Counter(edges.values()))
# Matter ray is fixed equal superposition of original dipole and quadrupole.
# Onsite history integrated exactly; no hidden hopping, no entropy term.
m=(V1.T@K@V1).item(); g2=np.array([np.linalg.norm(p@(F@V1)**2)**2 for p in [P3,P5]])
b=float(g2@np.array([.25-.5/18,.25-.5/16])); print('matter mass, g^2, quartic',m,g2,b)
# Explicit hypotheses: unit Wilson action (1-cos), a=d=1/2 endpoint,
# spatial scalar hopping same coefficient r^2 as NOV7 clock, static hidden and matter.
a=d=.5

def matter_coeff(order,interacting, L=12):
    u,w=roots_laguerre(order); R=np.sqrt(2*u/(m+2*r*r)); arg=r*r*np.outer(R,R)
    # onsite radial exp(-u); quartic on each vertex. I_l(arg) includes exp(arg).
    logw=np.log(np.maximum(w,1e-300))-(b*R**4 if interacting else 0)
    fac=np.exp(.5*(logw[:,None]+logw[None,:])+arg)
    c=[]
    for l in range(L+1):
        M=fac*ive(l,arg); M2=M@M; c.append(np.sum(M2*M2))
    return np.array(c)/c[0]

def rotor(order,grid,L,interaction):
    phi=2*np.pi*np.arange(grid)/grid
    coeff=np.zeros(13);coeff[0]=1
    if interaction is not None: coeff=matter_coeff(order,interaction)
    Wm=coeff[0]+2*(np.cos(np.outer(phi,np.arange(1,len(coeff))))@coeff[1:]); assert Wm.min()>0
    W=np.exp(a*np.cos(phi))*Wm
    # oriented strip character convolution, exact coefficients normalized by I0^8
    l=np.arange(-L,L+1); c=(iv(abs(l),d)/iv(0,d))**8
    B=(np.sqrt(W/grid)[:,None]*np.exp(1j*np.outer(phi,l)))*np.sqrt(c)[None,:]
    val,vec=eigh(B.conj().T@B); idx=np.argsort(val)[::-1];val=val[idx];vec=vec[:,idx]
    keep=val>val[0]*1e-18; val=val[keep];vec=vec[:,keep]
    psi=B@vec/np.sqrt(val)[None,:]; assert np.linalg.norm(psi[:,:3].conj().T@psi[:,:3]-np.eye(3))<1e-7
    O=np.sin(phi); p=psi[:,0]; avg=np.vdot(p,O*p).real; weights=abs(psi.conj().T@((O-avg)*p))**2;weights[0]=0
    gap=-np.log(val[np.flatnonzero(weights>1e-8*weights.sum())[0]]/val[0]);
    # Direct apply transfer without diagonalization as independent current-correlation check.
    v=(O-avg)*p;cs=[np.vdot(v,v).real];z=v.copy()
    for j in range(3):z=B@(B.conj().T@z)/val[0];cs.append(np.vdot(v,z).real)
    gap2=-np.log(cs[3]/cs[2]); assert abs(gap-gap2)<1e-4
    stiffness=a+2*np.sum(np.arange(1,len(coeff))**2*coeff[1:])/(1+2*coeff[1:].sum())
    return np.array([coeff[1],stiffness,gap,gap2,np.vdot(p,np.cos(phi)*p).real,avg,cs[0],cs[1]])

print('columns matter winding ratio1, potential curvature, sin flux pole, direct pole, Wilson mean, current mean, variance, C1')
for inter in [None,False,True]:
 prev=None
 for o,g,L in [(12,64,3),(24,128,4),(40,256,5),(64,512,6)]:
    v=rotor(o,g,L,inter); print(inter,o,g,L,v,flush=True)
    if prev is not None and o==64: assert np.max(abs(prev-v))<2e-6
    prev=v
