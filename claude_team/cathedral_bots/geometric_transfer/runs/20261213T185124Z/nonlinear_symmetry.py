"""Full nonlinear antiunitary clock reflection, independent of Gaussian expansion.
The bare equal-gain NOV7 model is used, with no target rail or entropy reference.
"""
from return_replay import *
from itertools import combinations
pts=g['points'];faces=g['faces'];C=g['C'];cen=C@pts;W=np.zeros((20,20))
for k in range(12):
    for i,j in combinations(range(20),2):
        if k in faces[i] and k in faces[j] and len(set(faces[i])&set(faces[j]))==1:
            W[i,j]+=np.sign(pts[k]@np.cross(cen[i],cen[j]));W[j,i]=-W[i,j]
J=W/np.sqrt(15);assert np.linalg.norm(J@J+g['Ph'])<1e-12
R=g['C']@g['Plinear'];iv=np.array(iv);P=g['Ph'];Uh=g['Uh'];N=g['N'];rev=(-np.arange(N))%N;linkrev=(-np.arange(N)-1)%N
def direct(z,y,t):
    h=((z[:,iv]@R.T)**2)@P;yh=y@Uh
    d1=np.roll(z,-1,axis=0)-np.exp(1j*t)[:,None]*z;d2=np.roll(y,-1,axis=0)-np.exp(2j*t)[:,None]*y
    e=.5*np.vdot(z,z@K).real+.5*g['r']**2*np.vdot(d1,d1).real+.5*np.vdot(y,y@g['Hbits']).real+.5*g['r']**2*np.vdot(d2,d2).real+.25*np.vdot(h,h).real-np.vdot(yh,h).real
    o=np.einsum('ni,ij,nj->n',yh.conj(),-1j*J,yh).real
    oh=np.einsum('ni,ij,nj->n',h.conj(),-1j*J,h).real
    return float(e),o,oh
rng=np.random.default_rng(185124);errors=[]
for scale in [.01,.1,1.,3.]:
    for k in range(12):
        z=scale*(rng.normal(size=(N,190))+1j*rng.normal(size=(N,190)));y=scale*(rng.normal(size=(N,64))+1j*rng.normal(size=(N,64)))
        t=rng.uniform(-np.pi,np.pi,N) if k%2 else np.full(N,g['theta'])
        e,o,oh=direct(z,y,t);ep,op,ohp=direct(z[rev].conj(),y[rev].conj(),t[linkrev]);errs=(abs(e-ep)/max(1,abs(e)),np.max(abs(op+o[rev]))/max(1,np.max(abs(o))),np.max(abs(ohp+oh[rev]))/max(1,np.max(abs(oh))))
        assert max(errs)<1e-12;errors.append(errs)
        if k%2==0:
            origin=k%N;rx=(2*origin-np.arange(N))%N;tl=(2*origin-np.arange(N)-1)%N
            e2,o2,oh2=direct(z[rx].conj(),y[rx].conj(),t[tl]);assert abs(e2-e)<1e-11*max(1,e) and abs(o2[origin]+o[origin])<1e-10*max(1,abs(o[origin]))
print('48 independent full nonlinear samples: max relative action, history J, source J residual',np.max(errors,axis=0))
print('Antiunitary reflection preserves total holonomy, reverses equal-time J; proof extends to any finite invariant measure (not just Gaussian).')
