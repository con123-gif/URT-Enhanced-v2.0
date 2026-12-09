#!/usr/bin/env python3
"""Exact compact single-link determinant ratios, using archived native operators.
Run OPENBLAS_NUM_THREADS=1 python lowrank.py (6x2^3). Requires previous bundle
vacuum.py, native.npz, results.json. Same provenance as certificate.py.
This is a computational repair for large volume, not a derived physical coupling.

For one changed link with distinct endpoints x,y, h'=h+U C U^dagger with U
selecting 8 endpoint spinor coordinates and C=[[0,B],[B^dagger,0]],
B=sign*exp(i*q*A)*expm1(i*q*angle)*F_l. The formula holds even on the
2-period lattice with other parallel links; only one original oriented link
and its adjoint are changed. For m>=0, h Hermitian,
det(h^2+m)=|det(h+i sqrt(m) I)|^2. If the base shifted matrix is invertible,
the determinant lemma gives exact S(h')-S(h) = -sum_(q,m) c_q w_m
log|det(I_8+C U^dagger(h+i sqrt(m) I)^(-1) U)|.
No seagull omission, Gaussian expansion, or change of compact charge.
If shifted inverse singular, use dense action or limiting ratio. Update the
full resolvent after an accepted change by G'=G-GU (I+C U^dagger G U)^(-1)
C U^dagger G. This identity does not require C to be invertible. The latter
is the next implementation task; the present certificate only tests ratios
at fixed base. Sparse selected inverse or reusable local blocks needed to
avoid full storage at 8x4 and beyond. No speed or mixing claim yet.

Executed 16 trial link updates per kappa at 0 and .005, original spectrum,
all 32 passed dense comparison <2e-7. Largest discrepancy
1.2567307194899513e-09. Random seed fixed, both small and full-circle
increments; not a fitted model. For .005, 43 compressed mass values.
Last 3 output rows:
0.005 13 26 5 5.4462891447132336 828.8333682512649 828.8333682511002 1.6473222785862163e-10
0.005 14 19 9 -0.09546660992681844 0.5038072446714716 0.5038072438910604 7.804112911458105e-10
0.005 15 44 8 -6.790372770527049 765.3785878496169 765.3785878494382 1.787157088983804e-10
kappa 0.005 compressed masses 43 max_abs_error 1.2567307194899513e-09
all 32 exact-ratio numerical checks passed; max 1.2567307194899513e-09
Full log in private checkpoint. Independent manager reproduction requested.
"""
import numpy as np
from scipy.linalg import eigh,eigvalsh
from vacuum import grid,D,F,onsite,pairs,compressed,obj
from pathlib import Path
import json,time
shape,ids,p=grid(6,2);V=len(ids);dst=np.ravel_multi_index(((ids[:,None,:]+D)%shape).transpose(2,0,1),shape);signs=np.where(ids[:,None,0]+D[:,0]>=shape[0],-1,1)
ix=np.broadcast_to(4*np.arange(V)[:,None,None,None]+np.arange(4)[None,None,:,None],(V,11,4,4));iy=np.broadcast_to(4*dst[:,:,None,None]+np.arange(4)[None,None,None,:],(V,11,4,4));H0=np.kron(np.eye(V),onsite)
def build(a,q):
 H=H0.copy();hop=signs[:,:,None,None]*np.exp(1j*q*a)[:,:,None,None]*F;np.add.at(H,(ix,iy),hop);np.add.at(H,(iy,ix),hop.conj());return H
def action(a,mm,w):
 return -sum(c*.5*np.sum(np.log(eigvalsh(build(a,q))[:,None]**2+mm)@w) for q,c in pairs)
rng=np.random.default_rng(24731);results=json.loads(Path(__file__).with_name('results.json').read_text());errs=[]
for kap,idx in [(0,2),(.005,0)]:
 mm,w=compressed(kap);assert w.sum()==888
 a=np.tile(results[idx]['candidates'][0]['A'],(V,1))+.02*rng.normal(size=(V,11));old=action(a,mm,w)
 spectral=[]
 for q,c in pairs:
  e,U=eigh(build(a,q));spectral.append((q,c,e,U));assert min(abs(e))>1e-5
 for trial in range(16):
  v=int(rng.integers(V));l=int(rng.integers(11));u=int(dst[v,l]);assert v!=u
  angle=float(rng.normal(scale=.05) if trial<8 else rng.uniform(-3*np.pi,3*np.pi));y=a.copy();y[v,l]+=angle
  support=np.r_[4*v+np.arange(4),4*u+np.arange(4)];pred=0.
  for q,c,e,U in spectral:
   B=signs[v,l]*np.exp(1j*q*a[v,l])*np.expm1(1j*q*angle)*F[l];C=np.block([[np.zeros((4,4)),B],[B.conj().T,np.zeros((4,4))]])
   sub=U[support];G=np.einsum('ij,mj,kj->mik',sub,1/(e[None,:]+1j*np.sqrt(mm[:,None])),sub.conj(),optimize=True)
   _,logabs=np.linalg.slogdet(np.eye(8)[None]+C@G);pred-=c*(logabs@w)
   assert np.linalg.norm(build(y,q)-build(a,q)-np.eye(4*V)[:,support]@C@np.eye(4*V)[support,:])<1e-12
  true=action(y,mm,w)-old;err=abs(pred-true);errs.append(err);assert err<2e-7,(kap,v,l,angle,pred,true,err)
  print(kap,trial,v,l,angle,pred,true,err)
 print('kappa',kap,'compressed masses',len(mm),'max_abs_error',max(errs[-16:]))
print('all 32 exact-ratio numerical checks passed; max',max(errs))
