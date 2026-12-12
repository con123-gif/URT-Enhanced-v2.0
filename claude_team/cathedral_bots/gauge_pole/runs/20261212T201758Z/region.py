from fixedpoint import *
mean=4*(16896+4608*iv.sqrt(5))/(256**2*888);cap=F(11,1000)
_,cu,_=uniform_iv(curved,mean,cap);C=haar(F(1,192),F(1,48));rng=np.random.default_rng(20261212)
cases={'zero':np.zeros((V,11),int),'random':rng.integers(0,24,(V,11)),'perturbed':np.tile(curved,(V,1))+rng.integers(-1,2,(V,11))}
start=time.monotonic()
for name in sys.argv[1:]:
 k=cases[name];action=iv.mpf(0);e=F(7,1024)
 for j,c in pairs:
  t,err,ex,ey,el=cert(k,j,mean,16,e);action-=444*c*t
  print(name,j,'trace interval',t,'trace radius',float(err),'X Y L error',float(ex),float(ey),float(el),flush=True)
  xx=X(k,j);y=xx@xx;Y=(1+float(e))*y+float(e+e*e)*np.eye(N);val,_=majorant(Y,float(mean.mid),16);assert t.a<=val<=t.b
 margin=action-cu-C;print(name,'action bound interval',action,'margin',margin.a,'seconds',time.monotonic()-start,flush=True);assert margin.a>0
