import sys, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.special import beta
raw=Path(sys.argv[1] if len(sys.argv)>1 else 'nov7.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in raw.decode().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
G=ns['Cbridge'].copy(); idx=[]; edge_null=0
for g in ns['geom'].values():
 o,nv,ne,nf=(g[a] for a in ('offset','V','E','F'));b1,b2=g['b1'],g['b2'];idx.extend(range(o,o+nv))
 G[o:o+nv,o:o+nv]+=b1@b1.T;G[o+nv:o+nv+ne,o+nv:o+nv+ne]+=b2@b2.T;G[o+nv+ne:o+nv+ne+nf,o+nv+ne:o+nv+ne+nf]+=b2.T@b2
 rank=np.linalg.matrix_rank(b2); assert rank==nf-1 and np.linalg.matrix_rank(b1)==nv-1
 edge_null+=ne-rank;assert np.max(abs(b1@b2))<1e-12
kg,V=eigh(G);kh,U=eigh(ns['Hbits']);fg=V[:,abs(kg)<1e-9];fh=U[:,abs(kh)<1e-9]
source=ns['Plinear']@fg[idx,:];hproj=ns['Uh'].T@fh
print('edge null, cochain null, history null',edge_null,fg.shape[1],fh.shape[1]);print('source-null residuals',np.linalg.norm(source),np.linalg.norm(hproj));assert edge_null==45 and fg.shape[1]==47 and fh.shape[1]==2 and max(np.linalg.norm(source),np.linalg.norm(hproj))<1e-12
# Verify two explicit history null vectors, uniform on each parity class.
par=np.array([i.bit_count()%2 for i in range(64)]);P=np.stack([par==0,par==1],axis=1)/np.sqrt(32);assert np.linalg.norm(ns['Hbits']@P)<1e-12
r=ns['r'];N=24;E=lambda k:2*np.arcsinh(np.sqrt(k)/(2*r));pos=[(1,kg[kg>1e-9]),(2,kh[kh>1e-9])]
# Stable normalized twisted trace relative to holonomy zero.
def weight(phi,t,a=47,b=2,positive=True):
 s=np.sinh(t/2);val=-a*np.log1p((np.sin(phi/2)/s)**2)-b*np.log1p((np.sin(phi)/s)**2)
 if positive:
  for q,k in pos:val-=np.log1p((np.sin(q*phi/2)/np.sinh(N*E(k)/2))**2).sum()
 return np.exp(val)
w=lambda u:(1+u*u)**-47*(1+4*u*u)**-2
z=quad(w,0,np.inf,epsabs=1e-13)[0];mu=quad(lambda u:u*u*w(u),0,np.inf,epsabs=1e-13)[0]/z
print('limiting scaled holonomy variance',format(mu,'.12g'))
for eps in [.1,.03,.01,.003,.001]:
 t=N*E(eps**2)
 bounds=sorted(set([0,min(1,np.pi/t),min(4,np.pi/t),min(16,np.pi/t),np.pi/t]))
 def integ(fun):return sum(quad(fun,a,b,epsabs=1e-13,epsrel=1e-10)[0] for a,b in zip(bounds,bounds[1:]))
 norm=integ(lambda u:weight(t*u,t));vals=[]
 for q in [1,2]:
  coeff=integ(lambda u:weight(t*u,t)*2*(np.sin(q*t*u/2)/t)**2)/norm
  vals.append(coeff)
 print('mass',eps,'t',format(t,'.8g'),'scaled norm',format(norm,'.10g'),'scaled deficits q1 q2',*[format(v,'.10g') for v in vals])
 if eps==.001:assert max(abs(norm/z-1),abs(vals[0]/(mu/2)-1),abs(vals[1]/(2*mu)-1))<.0002
for q in [1,2]:
 dist=np.array([1.]);center=0
 for ch,k in pos:
  for f in np.exp(-N*E(k)):
   a=np.zeros(4*ch+1);a[::ch]=f**np.abs(np.arange(-2,3));dist=np.convolve(dist,a);center+=2*ch
 print('free positive-only temporal Wilson',q,format(dist[center+q]/dist[center],'.12g'))
# Open-chain invariant regulated ground.
a,b=47,2
c=(a+b)*quad(lambda p:p**a*(1-p)**b/(p+4*(1-p))/beta(a,b),0,1,epsabs=1e-12)[0]
print('flat gamma inertia coefficient',format(c,'.12g'),'epsilon times I limit',format(r*c,'.12g'))
for eps in [.1,.01,.001]:
 d=1/(r*r*np.sinh(E(eps**2)));print('mass',eps,'exact flat-only mean inertia',format(r*r*d*c,'.12g'),'scaled',format(eps*r*r*d*c,'.12g'))
rng=np.random.default_rng(20261209);A=rng.gamma(a,size=400000);B=rng.gamma(b,size=len(A));obs=A*B/(A+4*B);se=obs.std(ddof=1)/np.sqrt(len(A));print('gamma MC',obs.mean(),se);assert abs(obs.mean()-c)<5*se
X=rng.exponential(size=len(A));Y=rng.exponential(size=len(A));F=lambda x,y:x*y/(x+4*y);delta=F(A+X,B+Y)-F(A,B);assert np.min(delta)>-1e-13 and np.max(delta-X/4-Y)<1e-13
print('all assertions passed')
# Free positive-mode thermal control: hidden projector.
import mpmath as mp
mp.mp.dps=80
ff=lambda k:mp.exp(-2*N*mp.asinh(mp.sqrt(float(k))/(2*mp.mpf(r))))
all_modes=[(q,ff(k)) for q,ks in pos for k in ks]
rest=list(all_modes);hidden=[]
for k0 in [18,16]:
 for _ in range(4):
  ix=min((i for i,(q,f) in enumerate(rest) if q==2),key=lambda i:abs(rest[i][1]-ff(k0)))
  q,f=rest.pop(ix);assert abs(f/ff(k0)-1)<1e-11;hidden.append((q,f))
def z0(modes,cut):
 d={0:mp.mpf(1)}
 for q,f in modes:
  nd={}
  for a,p in d.items():
   for j in range(-cut,cut+1):nd[a+q*j]=nd.get(a+q*j,0)+p*f**abs(j)/(1-f*f)
  d=nd
 return d[0]
thermal=1-mp.fprod((1-f)**2 for q,f in hidden)
for cut in [2,3]:
 projected=1-z0(rest,cut)/z0(all_modes,cut)
 print('free hidden any excitation, cutoff',cut,'unprojected',mp.nstr(thermal,18),'neutral positive-only',mp.nstr(projected,18))
 if cut==2: prev=projected
 else: assert abs(projected-prev)<mp.mpf('1e-35')
assert 0<projected<thermal
h=1e-4
Ax=lambda x,y:-y/(1+x*x+y*y)
Ay=lambda x,y:x/(1+x*x+y*y)
curv=(Ay(h,0)-Ay(-h,0)-Ax(0,h)+Ax(0,-h))/(2*h)
print('horizontal curvature at origin exact 2, finite difference',curv);assert abs(curv-2)<3e-8
print('additional control assertions passed')
