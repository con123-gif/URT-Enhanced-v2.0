"""Native paired-model transverse retarded kernel; below pair threshold only."""
import numpy as np,json
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
from scipy.optimize import brentq
from itertools import product
from functools import lru_cache
from pathlib import Path
X=np.load('native.npz'); ORDER=20

def block(H,g,n,gmin):
 m=len(g); K=H@H; G=np.diag(g); I=np.eye(m); T=np.r_[np.ones(m),-np.ones(m)]
 @lru_cache(None)
 def spec(l):
  A=K+l*I; N=np.block([[A,G],[G,-A]]); E,U=eigh(N,driver='evd',check_finite=False)
  assert E[m]>=gmin-1e-8;return E[:m],E[m:],U[:,:m],U[:,m:]
 k=2*np.pi/n;ell=lambda p:round(float(6-2*np.cos(p).sum()),12); w={};u={}
 for a,b,c in product(range(n),repeat=3):
  p=k*np.array([a,b,c]);lp=ell(p);lq=ell(p+np.array([k,0,0]));w[lp,lq]=w.get((lp,lq),0.)+4*np.sin(p[1])**2/n**3;u[lp]=u.get(lp,0.)+2*np.cos(p[1])/n**3
 dia=0.;coeff=np.zeros(ORDER+1);min_transition=np.inf
 for l,d in u.items():
  _,_,Um,_=spec(l);dia+=d*np.sum(T[:,None]*abs(Um)**2)
 for (lp,lq),wt in w.items():
  if wt<1e-15:continue
  em,_,Um,_=spec(lp);_,ep,_,Up=spec(lq);D=ep[:,None]-em[None,:];J=abs(Up.conj().T@(T[:,None]*Um))**2
  f=(2*gmin/D)**2; assert f.max()<1+1e-8
  a=2*wt*J/D; coeff[0]+=a.sum();min_transition=min(min_transition,float(D[J>1e-14].min()) if np.any(J>1e-14) else np.inf)
  for r in range(1,ORDER+1):a*=f;coeff[r]+=a.sum()
 return dia,coeff,min_transition,spec.cache_info().currsize

def run(n,beta):
 g=X['gs'][beta]; gm=min(g);dia=0.;c=np.zeros(ORDER+1);gap=np.inf;calls=0
 for chir in ('R','L'):
  H=X[chir];_,lab=connected_components(csr_matrix(abs(H)>1e-10),directed=False);singles={}
  for j in np.unique(lab):
   ix=np.flatnonzero(lab==j)
   if len(ix)==1:
    key=round(float(g[ix[0]]),12);singles[key]=singles.get(key,0)+1;continue
   d,v,h,b=block(H[np.ix_(ix,ix)],g[ix],n,gm);dia+=d;c+=v;gap=min(gap,h);calls+=b
  for v,count in singles.items():
   d,a,h,b=block(np.zeros((1,1)),np.array([v]),n,gm);dia+=count*d;c+=count*a;gap=min(gap,h);calls+=b
 dia*=8;c*=8
 K0=dia-c[0]; assert K0>0
 def upper(z):return K0-np.polynomial.polynomial.polyval(z,np.r_[0.,c[1:]])
 def lower(z):return upper(z)-c[-1]*z**(ORDER+1)/(1-z)
 zhi=.8
 row=dict(n=n,beta=(0,3)[beta],gmin=float(gm),threshold_bound=float(2*gm),min_active_transition_numeric=gap,diamagnetic=dia,paramagnetic=c[0],static=K0,first_dynamic_coeff=c[1]/(2*gm)**2,eig_calls=calls,coeff_scaled=c.tolist(),at_z08=[lower(zhi),upper(zhi)])
 if upper(zhi)<0:
  zl=brentq(lambda z:lower(z)-1e-10,0,zhi);zu=brentq(lambda z:upper(z)+1e-10,0,zhi);lo,hi=2*gm*np.sqrt([zl,zu]);assert hi>=lo;row.update(pole_omega_bracket=[lo,hi],omega_over_lattice_k=[lo/(2*np.sin(np.pi/n)),hi/(2*np.sin(np.pi/n))],remainder_bound_at_upper=float(c[-1]*zu**(ORDER+1)/(1-zu)))
 print(json.dumps(row),flush=True);return row
if __name__=='__main__':
 rows=[]
 for n,b in ((4,0),(6,0),(8,0),(6,1)):
  rows.append(run(n,b));Path('pole_results.json').write_text(json.dumps(rows,indent=2))
