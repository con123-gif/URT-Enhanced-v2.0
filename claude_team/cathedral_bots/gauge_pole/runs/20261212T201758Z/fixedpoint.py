from c1_bounds import *
import time
S=1<<40; B=1<<20
Iint=np.eye(N,dtype=np.int64)*S; Zint=np.zeros((N,N),dtype=np.int64)
def ma(a):return int(np.max(np.abs(a)))
def rnd(x):
 n=int(round(float(x.mid)*S));d=x-iv.mpf(n)/S
 assert d.a>=-iv.mpf(1)/S and d.b<=iv.mpf(1)/S
 return n
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,b):
 ah=[x//B for x in a];al=[x%B for x in a];bh=[x//B for x in b];bl=[x%B for x in b]
 def cm(x,y):
  assert 2*N*max(map(ma,x))*max(map(ma,y))<2**62
  return x[0]@y[0]-x[1]@y[1],x[0]@y[1]+x[1]@y[0]
 hh=cm(ah,bh);hl=cm(ah,bl);lh=cm(al,bh);ll=cm(al,bl);ans=[]
 for h,c,d,l in zip(hh,hl,lh,ll):
  assert ma(c)+ma(d)<2**62
  cross=c+d;q=cross//B;rem=cross%B
  assert ma(l)+B*(B-1)+S//2<2**62
  tail=(l+rem*B+S//2)//S
  assert ma(h)+ma(q)+ma(tail)<2**62
  ans.append(h+q+tail)
 return tuple(ans)
def scale(a,s):
 return tuple(np.fromiter(((int(x)*int(s)+S//2)//S for x in y.flat),np.int64,count=N*N).reshape(N,N) for y in a)
def ixmat(k,j):
 arr={};R=iF(r);MM=iF(M)
 def put(a,b,z):arr[a,b]=arr.get((a,b),iv.mpc(0))+z
 def ic(x):return iv.mpc(int(x.real),int(x.imag))
 for i in range(V):
  for h in range(4):put(4*i+h,4*i+h,ic(g5[h,h])*(3*R+1-MM))
 for a,d in enumerate(D):
  for i,x in enumerate(sites):
   y=x+d;sg=-1 if y[0]>=shape[0] else 1;l=np.ravel_multi_index(y%shape,shape)
   p=iv.pi*int(j*int(k[i,a])%24)/12;phase=iv.mpc(iv.cos(p),iv.sin(p))*sg;G=g5@g[a+1 if a<3 else 0]
   for h in range(4):
    for f in range(4):
     if G[h,f]==0 and g5[h,f]==0:continue
     z=(ic(G[h,f])-ic(g5[h,f])*(R if a<3 else 1))/(2 if a<3 else 16)*phase;ii=4*i+h;ll=4*l+f
     put(ii,ll,z);put(ll,ii,iv.mpc(z.real,-z.imag))
 re=Zint.copy();im=Zint.copy();counts=np.zeros(N,int)
 for (a,b),z in arr.items():re[a,b]=rnd(z.real);im[a,b]=rnd(z.imag);counts[a]+=1
 assert np.array_equal(re,re.T) and np.array_equal(im,-im.T)
 return (re,im),F(2*int(max(counts)),S)
def tr(a):return sum(map(int,np.diag(a[0])))
def cert(k,j,mean,K=32,e=F(0)):
 x,ex=ixmat(k,j);y=mul(x,x);E=F(2*N,S);ey=(16+ex)*ex+E
 if e:
  y=add(scale(y,rnd(1+iF(e))),scale((Iint,Zint),rnd(iF(e+e*e))));ey=(1+e)*ey+F(68,S)+2*E
 a=F(1,2);b=F(64);rho=(iv.sqrt(iF(b)+mean)-iv.sqrt(iF(a)+mean))/(iv.sqrt(iF(b)+mean)+iv.sqrt(iF(a)+mean));c=2*iv.ln((iv.sqrt(iF(b)+mean)+iv.sqrt(iF(a)+mean))/2)
 assert (1+e)*(6+6*r-M)**2+e+e*e<b
 lhat=add(scale(y,rnd(-2*rho/iF(b-a))),scale((Iint,Zint),rnd(rho*iF(a+b)/iF(b-a))));el=ey+F(67,S)+2*E
 T=iF((a+b)/(b-a));assert (rho*(T+iv.sqrt(T*T-1))).b<1
 beta=rnd(rho*rho);eps=4*el+3*E+F(2,S);assert K*el+F(K*(K-1),2)*eps<1
 u=(Iint,Zint);v=lhat;total=iv.mpf(N)*(c+2*rho**(K+1)/((K+1)*(1-rho)))-2*iv.mpf(tr(v))/S;err=2*N*el
 for n in range(2,K+1):
  z=mul(lhat,v);h=scale(u,beta);assert 2*max(map(ma,z))+max(map(ma,h))<2**62
  w=tuple(2*x-y for x,y in zip(z,h));total-=2*iv.mpf(tr(w))/(S*n);err+=F(2*N,n)*(n*el+F(n*(n-1),2)*eps);u,v=v,w
 return total+iv.mpf([-1,1])*iF(err),err,ex,ey,el
if __name__=='__main__':
 start=time.monotonic();m,mean,cap=native(sys.argv[1]);_,cu,_=uniform_iv(curved,mean,cap);C=haar(F(1,192),F(1,48));rng=np.random.default_rng(20261212)
 for name,k in [('curved',np.tile(curved,(V,1))),('zero',np.zeros((V,11),int)),('random',rng.integers(0,24,(V,11))),('perturbed',np.tile(curved,(V,1))+rng.integers(-1,2,(V,11)))]:
  e=F(0) if name=='curved' else F(7,1024);action=iv.mpf(0);direct=0.
  for j,c in pairs:
   t,err,ex,ey,el=cert(k,j,mean,32,e);action-=444*c*t
   xx=X(k,j);z=np.linalg.eigvalsh(xx)**2;direct-=.5*c*np.log(z[:,None]+m[None,:]).sum()
   print(name,j,'e',e,'trace interval',t,'trace radius',float(err),'X Y L error',float(ex),float(ey),float(el),flush=True)
  margin=action-cu-C;print(name,'action bound interval',action,'margin',margin.a,'direct',direct,'seconds',time.monotonic()-start,flush=True)
  assert float(action.a)<direct+1e-5
  if name!='curved':assert margin.a>0
