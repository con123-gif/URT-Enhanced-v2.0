"""Exact spatial two-edge Wilson loop concentration, no trace determinant evaluation needed."""
from c1_bounds import *
mean=4*(16896+4608*iv.sqrt(5))/(256**2*888);cap=F(11,1000)
_,cu,_=uniform_iv(curved,mean,cap);C=haar(F(1,192),F(1,48))
base=(3*iF(r)+1-iF(M))**2+iF(F(1,8))+3*(1+iF(r)**2)/2
h=(1-iF(r)**2)/2
v3=6/(base+mean);v2=18/(base+3*h+mean)
G0=-444*N*(24*iv.ln(base+mean)+18*iv.ln(base+3*h+mean))
coef=444*N*2*h/V
threshold=(cu+C-G0+100)/coef
print('base',base,'h',h,'v2',v2,'v3',v3,'G0',G0,'coef',coef,'threshold for exp(-100)',threshold,flush=True)
assert (2*v2-4*v3).a>0
# choose rational threshold 76, which is not a physical parameter.
Q=76; margin=G0+coef*Q-cu-C
print('P>=76 probability exponent',margin,flush=True);assert margin.a>100
# Exact normalized Haar bound on retained set P<76 via Markov exp(-sP).
# Use interval upper quadrature on uniform theta and 4096 cells; pi cancels in normalized weight.
for s in [F(1,2),F(1),F(2)]:
 integral=iv.mpf(0);n=4096
 for i in range(n):
  x=iv.cos(2*iv.pi*iv.mpf([i,i+1])/n);p=x*x*(2*v2+4*v3*x)
  integral+=iv.exp(-iF(s)*p)/n
 logbound=iF(s)*Q+72*iv.ln(integral)
 print('s',s,'single-loop interval',integral,'log Haar upper',logbound.b,flush=True)
# Independent matrix test including all 528 links, not just uniform backgrounds.
rng=np.random.default_rng(20261212);r0=float(r);M0=float(M);b0=float(base.mid);h0=float(h.mid);a0=float(v2.mid);a1=float(v3.mid)
for name,k in [('curved',np.tile(curved,(V,1))),('flat',np.tile(flat,(V,1))),('random',rng.integers(0,24,(V,11))),('zero',np.zeros((V,11),int))]:
 theta=[]
 for a,d in enumerate(D[:3]):
  for i,x in enumerate(sites):
   l=np.ravel_multi_index((x+d)%shape,shape)
   if i<l:theta.append((k[i,a]+k[l,a])*np.pi/12)
 assert len(theta)==72
 theta=np.array(theta);p=np.cos(theta)**2*(2*a0+4*a1*np.cos(theta));trerr=0.;exactJ=0.
 for j,c in pairs:
  xx=X(k,j);actual=np.trace(xx@xx).real/N;pred=b0-h0*2/V*np.cos(j*theta).sum();trerr=max(trerr,abs(actual-pred));z=np.linalg.eigvalsh(xx)**2;exactJ-=444*c*np.log(z+float(mean.mid)).sum()
 lower=float(G0.mid)+float(coef.mid)*p.sum();print(name,'P',p.sum(),'trace error',trerr,'global tangent action lower',lower,'mass-Jensen action',exactJ,flush=True);assert trerr<1e-12 and lower<=exactJ+1e-7
