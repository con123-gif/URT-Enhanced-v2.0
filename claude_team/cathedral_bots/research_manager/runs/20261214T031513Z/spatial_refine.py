"""Refine the sharp spatial conditional orbit; whole-circle MH correction."""
import sys,time
from itertools import product
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import minimize_scalar
from scipy.stats import norm
from numpy.polynomial.legendre import leggauss
from compact import Compact
from sheets import fermi
from orbit_transport import scalar
from center_fold import seams

def run(seed=313):
 c=Compact(6,2);st=np.load(f'compact_6_2_{seed}.npz');a,b=st['a'],st['b'];U,W=seams(c);d=U[:,1];Z=np.array(list(product(range(3),repeat=3)));S=(2*np.pi/3)*(Z@U[:,[0,2,3]].T);z=scalar(c,a,b=b)[3]
 f0=fermi(c,a,(1,2,3));base,v,*_=scalar(c,a,z=z);s0=base+v
 def ls(h,j=None):
  aa=a+h*d;bs,p,*_=scalar(c,aa,z=z);q3=fermi(c,aa,(3,));return (np.array([fermi(c,aa+sh,(1,2)) for sh in S]) if j is None else fermi(c,aa+S[j],(1,2)))+q3-f0-bs-p+s0
 for n in (() if '--mh-only' in sys.argv else (12,24,48)):
  x,w=leggauss(n);h=x*.012;logw=np.log(w*.012);l=np.array([ls(t) for t in h]).T+logw
  L=logsumexp(l);p=np.exp(l-L);m=p.sum(0);marg=p.sum(1);mu=m@h;sd=np.sqrt(m@((h-mu)**2));print('ARC',n,'logZ normalized',L-np.log(2*np.pi*27),'mean',mu,'sd',sd,'logOther',logsumexp(l[1:])-L,'mean cos',m@np.cos(h),flush=True)
 co=minimize_scalar(lambda h:-ls(h,0),bounds=(-.012,.012),method='bounded',options={'xatol':1e-9});mu=float(co.x);eps=1e-4;curv=-(ls(mu+eps,0)+ls(mu-eps,0)-2*ls(mu,0))/eps**2;sd=float(1/np.sqrt(curv));print('LOCAL PROPOSAL',mu,sd,curv,flush=True)
 rng=np.random.default_rng(seed+9);T=2*np.pi;floor=.02;grid=np.load(f'fold_{seed}_1_96.npz');l0=-grid['f'][:,0]-grid['s'][0,0];pi=np.exp(l0-logsumexp(l0));zz=norm.cdf((np.pi-mu)/sd)-norm.cdf((-np.pi-mu)/sd)
 def q(h,j):return np.logaddexp(np.log(floor)-np.log(T*27),np.log1p(-floor)+(-np.inf if pi[j]==0 else np.log(pi[j]))+norm.logpdf(h,mu,sd)-np.log(zz))
 h=0.;j=0;log=ls(h,j);acc=0;hist=[]
 for i in range(400):
  if rng.random()<floor:hn=rng.uniform(-np.pi,np.pi);jn=rng.integers(27)
  else:
   hn=rng.normal(mu,sd)
   while abs(hn)>=np.pi:hn=rng.normal(mu,sd)
   jn=rng.choice(27,p=pi)
  ln=ls(hn,jn)
  if np.log(rng.random())<ln-log+q(h,j)-q(hn,jn):h,j,log=hn,jn,ln;acc+=1
  if i>=50:hist.append((h,j))
 hist=np.array(hist);means=np.array([a[:,0].mean() for a in np.array_split(hist,7)]);print('MH400',acc/400,'mean',hist[:,0].mean(),'blockSE',means.std(ddof=1)/np.sqrt(7),'sd',hist[:,0].std(),'outside central',np.count_nonzero(abs(hist[:,0])>.012),'other center',np.count_nonzero(hist[:,1]),flush=True)
if __name__=='__main__':run()
