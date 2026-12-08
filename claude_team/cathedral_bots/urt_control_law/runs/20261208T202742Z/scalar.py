"""Exact within lowest degenerate contact band; analytic infinite-chain binding and rotor response.
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u scalar.py ROOT
"""
from certificate import *

def modes(N,w,a):
 k=2*np.pi*np.arange(N)/N;d=4*r*r*(1-np.cos(a-k));f=4*r*r*np.sin(a-k);g=4*r*r*np.cos(a-k)
 H=np.diag(d)+w/N
 z,U=eigh(H);v=U[:,0];assert np.linalg.norm(H@v-z[0]*v)<1e-10
 return z,U,v,f,g

def linear(N,w,a):
 z,U,v,f,g=modes(N,w,a);gap=z[1:]-z[0];F=U[:,1:].T@(f*v);bare=g@(v*v);curv=bare-2*np.sum(F**2/gap)
 # x= sqrt(Delta/2)*X, dot x = Delta*y, and X''=-Delta^2 X-sqrt(2 Delta) F*a.
 M=np.diag(np.r_[bare,gap**2]);M[0,1:]=M[1:,0]=np.sqrt(2*gap)*F;z2,O=eigh(M);p=O[0]**2
 assert abs(p.sum()-1)<1e-12
 assert abs(np.dot(z2,p)-bare)<1e-10
 assert abs(np.sum(F**2)-np.sum((f*v)**2)+(f@(v*v))**2)<1e-10
 eps=1e-6;fd=(modes(N,w,a+eps)[0][0]+modes(N,w,a-eps)[0][0]-2*z[0])/eps**2
 assert abs(curv-fd)<.15*max(1,abs(curv)) # near avoided crossing FD step sensitivity
 # sign of Schur complement decides stability, since other block >0.
 assert np.sign(z2[0])==np.sign(curv) or abs(z2[0])<1e-11
 t=np.linspace(0,100,2001);keep=z2>=0
 if np.all(keep):
  at=p@np.cos(np.sqrt(z2)[:,None]*t);tail=np.sqrt(np.mean(at[-401:]**2))
 else:tail=None
 order=np.argsort(p)[::-1][:4];print('LINEAR',dict(N=N,w=w,a=a,E=z[0],contact=float(abs(v.sum())**2/N),bare=bare,curv=curv,fd=fd,minfreq2=z2[0],largest_rotor_weights=list(zip(z2[order].tolist(),p[order].tolist())),tail_rms=tail),flush=True)
 return z[0],curv

def run_scalar(N,w,a0,p0,tf,tol):
 z,U,v,_,_=modes(N,w,a0);k=2*np.pi*np.arange(N)/N
 def pack(v,a,p):return np.r_[v.real,v.imag,a,p]
 def unpack(x):return x[:N]+1j*x[N:2*N],x[-2],x[-1]
 def calc(v,a):
  d=4*r*r*(1-np.cos(a-k));f=4*r*r*np.sin(a-k);return d*v+w*v.sum()/N,float(f@abs(v)**2)
 def rhs(t,x):
  v,a,p=unpack(x);h,f=calc(v,a);return pack(-1j*h,p,-f)
 def obs(x):
  v,a,p=unpack(x);h,f=calc(v,a);en=np.vdot(v,h).real;return en+p*p/2,np.vdot(v,v).real,a,p,en,abs(v.sum())**2/N
 sol=solve_ivp(rhs,(0,tf),pack(v,a0,p0),method='DOP853',rtol=tol,atol=tol/20,t_eval=np.linspace(0,tf,1001));assert sol.success
 m=np.array([obs(x) for x in sol.y.T]);err=max(abs(m[:,0]-m[0,0]));ne=max(abs(m[:,1]-1));assert err<1e-6 and ne<1e-6
 ef=modes(N,w,m[-1,2])[0][0];ex=m[-1,4]-ef;assert ex>-1e-6
 print('TRAJECTORY',dict(N=N,w=w,a0=a0,p0=p0,tf=tf,tol=tol,phase_end=m[-1,2],p_end=m[-1,3],p_tail_rms=np.sqrt(np.mean(m[-201:,3]**2)),phase_tail_std=m[-201:,2].std(),excitation=ex,pair_energy_gain=m[-1,4]-m[0,4],contact_start_end=m[[0,-1],5].tolist(),energy_error=err,norm_error=ne),flush=True)
 return m[-1,2:]

def source(lab,shared):
 # derive both source intensities in the normalized minimum-W eigenspace.
 # use exact same geometry and static diagonal energy as build().
 H=Hs[lab][np.ix_(c,c)];e,U=eigh(H);K=(U*abs(e))@U.conj().T;V=np.zeros(len(c));Gs=[];coeff=[]
 for h,om2 in [(h3[c],18),(h5[c],16)]:
  _,_,vt=np.linalg.svd(h,full_matrices=False);g=h@vt[:4].T;a=.25-.5/om2;V+=a*np.sum(g*g,axis=1);Gs.append(g);coeff.append(2*a if shared else -1/om2)
 e,U=eigh(K+np.diag(V));n=np.searchsorted(e,e[0]+1e-8);U=U[:,:n];I=np.eye(n);W=0.;S=[]
 for g,b in zip(Gs,coeff):
  cross=0.;sq=0.
  for h in g.T:
   A=U.conj().T@(h[:,None]*U);cross+=np.kron(A,A.conj());B=U.conj().T@((h*h)[:,None]*U);sq+=np.kron(B,I)+np.kron(I,B.conj())
  W=W+b*cross;S.append(sq+2*cross)
 ww,Q=eigh(W);m=np.searchsorted(ww,ww[0]+1e-9);Q=Q[:,:m];s=np.array([np.trace(Q.conj().T@A@Q).real/m for A in S]);assert min(s)>-1e-10
 e0,W0,n0=build(lab,1,shared);assert n0==n and np.linalg.norm(W-W0)<1e-10
 # Conditional displacement squared norm, not probability. static source response.
 d=s/np.array([18.,16.])**2;print('CHANNEL',lab,shared,'single band dim',n,'pair lowest cross multiplicity',m,'w',ww[0],'source norm squares',s,'static displaced P5 fraction',d[1]/d.sum(),flush=True)
 return float(ww[0])

if __name__=='__main__':
 for lab in [0,1]:
  for sh in [False,True]:
   w=source(lab,sh);assert w<0
   # Infinite scalar tight-binding attractive delta, dispersion 4r^2(1-cos k).
   J=2*r*r;lam=(np.sqrt(w*w+4*J*J)+w)/(2*J);Einf=-w*w/(np.sqrt(w*w+4*J*J)+2*J);xi=-1/np.log(lam);contact=(1-lam**2)/(1+lam**2)
   assert 0<lam<1 and abs(Einf-(2*J+w-2*J*lam))<1e-12
   print('INFINITE',dict(lab=lab,shared=sh,w=w,binding=-Einf,localization_length=xi,contact=contact),flush=True)
   for N in [24,96,384]:
    E,c0=linear(N,w,0.);assert E<=Einf+1e-10
    if N==24:
     Epi,cpi=linear(N,w,np.pi/N);assert c0>0 and cpi<0
     assert abs(modes(N,w,theta)[0][0]-modes(N,w,theta+2*np.pi/N)[0][0])<1e-11
   if lab==1 and sh:
    for N in [24,96]:
     for p0 in [0.,.2,1.]:run_scalar(N,w,theta,p0,60,2e-10)
    a=run_scalar(24,w,theta,.2,60,2e-11);b=run_scalar(24,w,theta,.2,60,2e-10);assert max(abs(a-b))<1e-6
    # free control has exactly fixed momentum probabilities and no excitation in that mode.
    run_scalar(24,0.,theta,.2,60,2e-10)
 print('ALL SCALAR ASSERTIONS PASSED')
