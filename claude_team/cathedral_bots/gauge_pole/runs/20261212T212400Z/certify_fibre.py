"""Interval compact temporal fibre, using only exact mean and support of all 888 masses."""
import mpmath as mp
from itertools import product
iv=mp.iv;iv.dps=35
r=iv.mpf(355508034923519)/10**15;M=iv.mpf(790940592107124)/10**15
mu=4*(16896+4608*iv.sqrt(5))/(256**2*888);cap=iv.mpf(11)/1000
# uniform polished template, theta/pi = (1/4,1/4,1/4,-1/6,-5/12,-5/12,-1/6,-5/12,-1/6,-1/6,-5/12)
from fractions import Fraction as F
th=[F(1,4)]*3+[F(x,12) for x in (-2,-5,-5,-2,-5,-2,-2,-5)]
D=list(product((0,-1),repeat=3));terms=[];err=iv.mpf(0)
def angle(f):return iv.pi*f.numerator/f.denominator
def cis(f):p=angle(f);return iv.mpc(iv.cos(p),iv.sin(p))
for j,c in [(1,18),(2,18),(3,6)]:
 for p in product(range(2),repeat=3):
  x=[angle(F(p[i])+j*th[i]) for i in range(3)];B=3*r+1-M-r*sum(iv.cos(a) for a in x);s2=sum(iv.sin(a)**2 for a in x)
  t=sum((cis(sum(F(p[i]*d[i]) for i in range(3))+j*th[k+3]) for k,d in enumerate(D)),iv.mpc(0))/8
  t2=t.real**2+t.imag**2;a0=B*B+s2+t2;d0=iv.sqrt(a0*a0-4*B*B*t2);L0=(a0+d0)/2;R0=(B*B*t2/L0**2)**3
  assert d0.a>0 and R0.b<1
  a=a0+mu;d=iv.sqrt(a*a-4*B*B*t2);L=(a+d)/2;h=(B*t/L)**6
  # derivative bounds on log|1+w^6 e^(ij alpha)| in m, worst at m=0.
  rp=6*R0/d0;rpp=36*R0/d0**2+6*R0*a0/d0**3
  bound=rpp/(1-R0)+rp**2/(1-R0)**2
  err+=2*c*888*mu*(cap-mu)*bound
  terms.append((j,c,h))
print('uniform total mass Jensen-Taylor absolute action error',err,flush=True)
# A(alpha)=-2 sum c *888 log|1+w^6 e^(ij alpha)|^2; ignore constant. Center at A(0).
def act(x):
 total=iv.mpf(0);co={j:iv.mpc(iv.cos(j*x),iv.sin(j*x)) for j in (1,2,3)}
 for j,c,h in terms:
  z=h*co[j];total-=2*c*888*iv.ln(1+2*z.real+z.real**2+z.imag**2)
 return total
A0=act(iv.mpf(0));print('mean mass A(0)',A0,flush=True)
# Actual relative potential error <=2err; density ratio from normalized mean-mass fibre <=exp(2err), since uncentered action error <=err.
# Charge-one loop phase at template = -3pi, hence W=-exp(i3alpha).
for n in (512,2048):
 Z=iv.mpf(0);re=iv.mpf(0);im=iv.mpf(0)
 for k in range(n):
  x=2*iv.pi*iv.mpf([k,k+1])/n;w=iv.exp(-(act(x)-A0));Z+=w/n;re-=w*iv.cos(3*x)/n;im-=w*iv.sin(3*x)/n
 zr=re/Z;zi=im/Z;tv=iv.exp(2*err)-1
 print('n',n,'Z',Z,'mean-mass Wilson re',zr,'im',zi,'all-mass error per component <=',tv,'all-mass Wilson re',zr+iv.mpf([-1,1])*tv,'im',zi+iv.mpf([-1,1])*tv,flush=True)
