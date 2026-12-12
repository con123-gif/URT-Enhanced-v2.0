"""Alternative: stationary-toron repair and volume effect. No target input."""
from response import *
from scipy.optimize import minimize_scalar
F=ns['F'];B=ns['B'];g5=ns['g5'];r=ns['r'];M=ns['M'];I=np.eye(4);mass(1/256)

def prep(shape):
    sh=np.array(shape); p=2*np.pi*(np.array(list(product(*[range(n) for n in sh])))+np.array([.5,0,0,0]))/sh
    return sh,p@D.T

def eval_action(prep,theta,der=False):
    sh,phase=prep;A=D@(np.array(theta)/sh);s=0.;grad=np.zeros(11)
    for q,c in ns['pairs']:
        eu=np.exp(1j*(phase+q*A));X=g5@((3*r+1-M)*I+np.einsum('jab,pj->pab',F,eu)+np.einsum('jab,pj->pab',B,eu.conj()));e=np.einsum('pab,pba->p',X,X).real/4
        s-=2*c*np.sum(np.log(e[:,None]+ns['masses'])@ns['weights'])/len(phase)
        if der:
            J=1j*q*np.einsum('ab,pjbc->pjac',g5,F[None]*eu[:,:,None,None]-B[None]*eu.conj()[:,:,None,None]);gamma=(1/(e[:,None]+ns['masses']))@ns['weights'];grad-=c*np.einsum('p,pab,pjba->j',gamma,X,J).real/len(phase)
    return s,grad

sh=[12,12,12,8];pr=prep(sh);base=np.pi*np.array([0,1.5,1.5,1.5]);s0,_=eval_action(pr,base)
H,_=Hfn(np.array(sh),(0,0,0,0),base);ev,U=np.linalg.eigh(H);v=U[:,0].real;v/=np.linalg.norm(v);print('negative uniform eigenvector',v.tolist(),'directional eigenvalue',ev[0],flush=True)
def gradA(A):
    sh,phase=pr;grad=np.zeros(11)
    for q,c in ns['pairs']:
        eu=np.exp(1j*(phase+q*A));X=g5@((3*r+1-M)*I+np.einsum('jab,pj->pab',F,eu)+np.einsum('jab,pj->pab',B,eu.conj()));e=np.einsum('pab,pba->p',X,X).real/4
        J=1j*q*np.einsum('ab,pjbc->pjac',g5,F[None]*eu[:,:,None,None]-B[None]*eu.conj()[:,:,None,None]);gamma=(1/(e[:,None]+ns['masses']))@ns['weights'];grad-=c*np.einsum('p,pab,pjba->j',gamma,X,J).real/len(phase)
    return grad
A0=D@(base/np.array(sh))
for h in [.01,.005,.002,.001]:
    dh=v@(gradA(A0+h*v)-gradA(A0-h*v))/(2*h);print('negative eigen FD',h,dh,flush=True)
rows=[]
for t in np.linspace(0,3*np.pi,13):
    tt=base.copy();tt[0]=t;S,G=eval_action(pr,tt,True);rows.append((S,t));print('toron scan theta0/pi',t/np.pi,'delta action density',S-s0,'toron derivative',G@D[:,0]/sh[0],flush=True)
S,t=min(rows);tlo=max(0,t-np.pi/4);thi=min(3*np.pi,t+np.pi/4)
fn=lambda t:eval_action(pr,np.r_[t,base[1:]])[0];res=minimize_scalar(fn,bounds=(tlo,thi),method='bounded',options={'xatol':1e-7});best=min([(S,t),(res.fun,res.x),(fn(tlo),tlo),(fn(thi),thi)])
tt=np.r_[best[1],base[1:]];SS,G=eval_action(pr,tt,True);HH,_=Hfn(np.array(sh),(0,0,0,0),tt);print('candidate time toron',tt[0]/np.pi,'delta action',SS-s0,'gradient',np.linalg.norm(G),'uniform min',np.linalg.eigvalsh(HH)[0],flush=True)
for m in [1,2,3]:response(sh,(m,m,m,0),tt)
print('PASS alternative toron test, seconds',time.monotonic()-start,flush=True)
