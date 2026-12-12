import numpy as np, sys
from pathlib import Path
from scipy.linalg import eigh
src=Path(sys.argv[1]).read_text().split('# For any 50-component')[0]
exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))))
K=Cbridge.copy(); vi=[]
for g in geom.values():
 o,V,E,F=[g[k] for k in ('offset','V','E','F')]; b1,b2=g['b1'],g['b2']; vi.extend(range(o,o+V))
 K[o:o+V,o:o+V]+=b1@b1.T; K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T; K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
U=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]])
B=Uh@U; R=C@Plinear; H=np.array([18.]*4+[16.]*4)
assert np.linalg.norm(B.T@B-np.eye(8))<1e-12
opp=np.argmin(np.linalg.norm(points[:,None]+points[None,:],axis=2),axis=1)
axes=[i for i in range(12) if i<opp[i]]
def effects(directed):
 vals=[C[:,i] if directed else C[:,i]+C[:,opp[i]] for i in (range(12) if directed else axes)]
 out=[]
 for v in vals:
  E=U.T@(v[:,None]*U)/3; w,V=eigh(E);out.append((V*np.sqrt(np.maximum(w,0)))@V.T)
 out=np.array(out);assert np.linalg.norm(np.einsum('fij,fjk->ik',out,out)-np.eye(8))<1e-12
 return out
def pair(a,b):return np.sum(np.conj(a)*b,axis=tuple(range(1,a.ndim)))
def links(a,t,q):
 p=np.exp(1j*q*t).reshape((24,)+(1,)*(a.ndim-1)); nxt=np.roll(a,-1,axis=0); cov=nxt-p*a
 grad=r*r*(2*a-np.conj(p)*nxt-np.roll(p*a,1,axis=0))
 return grad,q*r*r*pair(nxt,p*a).imag,.5*r*r*np.vdot(cov,cov).real
def calc(s,M):
 z,v,y,u,d,w,t,e,res=s; x=z[:,vi]@R.T; f=x*x; h=f@U; a=y@B
 ma=np.einsum('ni,fij->nfj',a,M); diff=d-ma
 gz=z@K; gz[:,vi]+=2*(np.conj(x)*((h/2-a)@U.T))@R
 gy=y@Hbits-h@B.T-np.einsum('nfj,fji->ni',diff,M)@B.T
 gd=d*H+diff
 gZ,jZ,VZ=links(z,t,1);gY,jY,VY=links(y,t,2);gD,jD,VD=links(d,t,2)
 J=jZ+jY+jD; VR=0.; gRes=[]
 for b,p in res:
  g,j,V=links(b,t,2);J+=j;VR+=V+.5*(np.sum(abs(p)**2)+np.sum(abs(b)**2*H));gRes.append(g+b*H)
 energy=np.array([.5*np.vdot(v,v).real,.5*np.vdot(z,z@K).real+VZ,.5*np.vdot(u,u).real,.5*np.vdot(y,y@Hbits).real+VY,.25*np.vdot(h,h).real,-np.vdot(a,h).real,.5*(np.vdot(w,w).real+np.sum(abs(d)**2*H))+VD,.5*np.vdot(diff,diff).real,.5*np.dot(e,e),VR])
 face_current=2*np.imag(np.conj(a@U.T)*f);src_current=2*pair(a,h).imag
 assert np.max(abs(face_current.sum(axis=1)-src_current))<2e-12
 det_current=2*np.imag(np.sum(np.conj(d)*ma,axis=2))
 return energy,(gz+gZ,gy+gY,gd+gD,J,gRes),src_current,face_current,det_current
def gauss(s):
 z,v,y,u,d,w,t,e,res=s
 Q=pair(z,v).imag+2*pair(y,u).imag+2*pair(d,w).imag
 for b,p in res:Q+=2*pair(b,p).imag
 return Q-e+np.roll(e,1),Q
def step(s,M,dt):
 z,v,y,u,d,w,t,e,res=s
 def kick(dt):
  gz,gy,gd,J,gr=calc(s,M)[1];v[:]-=dt*gz;u[:]-=dt*gy;w[:]-=dt*gd;e[:]-=dt*J
  for (b,p),g in zip(res,gr):p[:]-=dt*g
 kick(dt/2);z[:]+=dt*v;y[:]+=dt*u;d[:]+=dt*w;t[:]+=dt*e
 for b,p in res:b[:]+=dt*p
 kick(dt/2)
def setup(case,M):
 rng=np.random.default_rng(919+case);z=np.zeros((24,190),complex);v=z.copy();y=np.zeros((24,64),complex);u=y.copy();d=np.zeros((24,len(M),8),complex);w=d.copy();t=np.full(24,theta);e=np.zeros(24)
 if case==0:z[0,vi]=rng.normal(size=50)
 elif case==1:z[:,vi]=rng.normal(size=(24,50))
 elif case==2:z[:,vi]=rng.normal(size=(24,50))+1j*rng.normal(size=(24,50))
 elif case==3:z[0,vi]=Eglobal[:,3]+Eglobal[:,0]
 elif case==4:z[0,vi]=Eglobal[:,3]+1j*Eglobal[:,0]
 z/=np.linalg.norm(z)
 return z,v,y,u,d,w,t,e,[]
def reset(s,M):
 z,v,y,u,d,w,t,e,res=s;before=calc(s,M)[0].sum();a=y@B;ma=np.einsum('ni,fij->nfj',a,M)
 work=np.vdot(d,ma).real-.5*np.vdot(d,d).real
 charge=2*pair(d,w).imag;free=.5*(np.vdot(w,w).real+np.sum(abs(d)**2*H))+links(d,t,2)[2]
 res.append((d.copy(),w.copy()));d[:]=0;w[:]=0;after=calc(s,M)[0].sum()
 assert abs(after-before-work)<1e-11
 return work,free,float(np.max(abs(charge))),float(np.sum(charge))
def run(case,directed,dt,T=8,do_reset=False):
 M=effects(directed);s=setup(case,M);ini=calc(s,M)[0].sum();maxE=maxG=0.;work=0.;rec=[];sym=0.;curr=[];clocks=[];flux=0.
 for k in range(round(T/dt)):
  step(s,M,dt)
  if do_reset and (k+1) in [round(2/dt),round(4/dt),round(6/dt)]:
   rr=reset(s,M);work+=rr[0];rec.append(rr)
  if (k+1)%max(1,round(.1/dt))==0:
   en,_,j,jf,jd=calc(s,M);maxE=max(maxE,abs(en.sum()-ini-work));maxG=max(maxG,np.max(abs(gauss(s)[0])));curr.append([np.linalg.norm(j),np.linalg.norm(jf),np.linalg.norm(jd)])
   sym=max(sym,np.max(abs(j+j[(-np.arange(24))%24])),np.max(abs(jd+jd[(-np.arange(24))%24])))
   flux=max(flux,np.max(abs(s[7])));a=s[2]@B;h=(s[0][:,vi]@R.T)**2@U
   den=np.linalg.norm(a)*np.linalg.norm(h);clocks.append(np.vdot(a,h)/den if den>1e-15 else 0j)
 en,_,j,jf,jd=calc(s,M);tag=np.sum(abs(s[4])**2,axis=(0,2));tag/=max(tag.sum(),1e-30)
 return dict(case=case,directed=directed,dt=dt,energy=ini,energy_err=maxE,gauss=maxG,reflection_err=sym,max_current=np.max(curr,axis=0).tolist(),max_flux=flux,final_phase=[clocks[-1].real,clocks[-1].imag],phase_range=[min(np.angle(clocks)),max(np.angle(clocks))],tag=tag.round(8).tolist(),resets=rec,net_work=work),s
if __name__=='__main__':
 import json
 for dr in [False,True]:
  for case in range(5):
   for dt in [.04,.02,.01]:
    ans,s=run(case,dr,dt,do_reset=True);print(json.dumps(ans),flush=True)
 M=effects(True);s=setup(2,M);rng=np.random.default_rng(28)
 for a in s[:6]:a[:]+=0.003*(rng.normal(size=a.shape)+1j*rng.normal(size=a.shape))
 a=rng.normal(size=24);p=np.exp(1j*a);ss=tuple(x.copy() if isinstance(x,np.ndarray) else [] for x in s)
 for k,q in enumerate([1,1,2,2,2,2]):ss[k][:]*=(p**q).reshape((24,)+(1,)*(ss[k].ndim-1))
 ss[6][:]+=np.roll(a,-1)-a
 E0=calc(s,M)[0].sum();E1=calc(ss,M)[0].sum();g0=gauss(s)[0].copy();g1=gauss(ss)[0].copy()
 step(s,M,.013);step(ss,M,.013)
 err=max(np.max(abs(ss[k]-s[k]*(p**q).reshape((24,)+(1,)*(s[k].ndim-1)))) for k,q in enumerate([1,1,2,2,2,2]))
 print('covariance',abs(E1-E0),np.max(abs(g1-g0)),err,'kick-drift invariant',np.max(abs(gauss(s)[0]-g0)))
