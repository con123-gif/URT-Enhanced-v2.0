# Independent direct Gaussian twist check on the actual native Hbits hidden bands and all active portals.
from pathlib import Path
exec(Path(__file__).with_name('multi.py').read_text().split('# Exact Gaussian slab chain')[0])
from scipy.linalg import solve
rng=np.random.default_rng(92);L=5;d=1/5;J=L+1;D=J*N;w=np.full(J,d);w[[0,-1]]=d/2;W=w.copy();W[[0,-1]]=0
G=rng.normal(size=(J,N));ts=np.arange(J)[:,None]*N+np.arange(N);nxt=np.roll(ts,-1,axis=1);i=np.arange(L*N);P0=np.zeros((D,D),complex);P0[i,i]+=1/d;P0[i+N,i+N]+=1/d;P0[i,i+N]=-1/d;P0[i+N,i]=-1/d;P0[ts[0],ts[0]]+=1;P0[ts[-1],ts[-1]]+=1
x=(rng.normal(size=(len(m),J,N))+1j*rng.normal(size=(len(m),J,N)))/4;f=(R@x.reshape(len(m),-1)).reshape(20,J,N)**2
for v,F in zip((18.,16.),V):
 P=P0.copy();P[ts,ts]+=(v+2*r*r)*w[:,None];P[nxt,ts]-=r*r*w[:,None]*np.exp(2j*G);P[ts,nxt]-=r*r*w[:,None]*np.exp(-2j*G)
 b=(np.einsum('fa,fji->aji',F,f)*W[None,:,None]).reshape(4,D).T;cut=(L//2+1)*N;bl=b.copy();bl[cut:]=0;br=b-bl;c=np.vdot(br,solve(P,bl,assume_a='pos'));base=np.vdot(b,solve(P,b,assume_a='pos')).real/2;err=[]
 def direct(a):
  M=P.copy();k=np.arange(cut-N,cut);M[k+N,k]*=np.exp(1j*a);M[k,k+N]*=np.exp(-1j*a);assert abs(np.linalg.slogdet(M)[1]-np.linalg.slogdet(P)[1])<1e-10
  return np.exp(np.vdot(b,solve(M,b,assume_a='pos')).real/2-base)
 for a in (.31,-.51,np.pi):err.append(abs(direct(a)-np.exp((np.exp(1j*a)*c).real-c.real)))
 eps=.002;fd=-(direct(eps)+direct(-eps)-2)/eps**2;pred=c.real-c.imag**2
 assert max(err)<1e-10 and abs(fd-pred)<1e-6
 print('mass',v,'cross',c,'direct twist max error',max(err),'FD variance',fd,'analytic',pred,'difference',abs(fd-pred))
print('TWIST ASSERTIONS PASSED')
