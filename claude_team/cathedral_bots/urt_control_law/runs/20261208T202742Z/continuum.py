"""Infinite-line linear pair-radiation response: no external damping inserted.
Uses geometry-derived scalar channels from scalar.py. New infinite clock
extension, unit inertia and static mediator projection, not native selection.
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u continuum.py ROOT
"""
from scalar import *
from scipy.integrate import quad
from scipy.optimize import root
A=4*r*r

def response(w):
 h=np.hypot(A,w);B=w*w/(h+A);lo=B;hi=h+A;C=abs(w)**3/h;bare=A*A/h
 # R(z)=integral semicircle(u)/(u-z) du, with correct analytic sheet.
 def R(z,second=False):
  z=complex(z);s=np.sqrt(z-h-A+0j)*np.sqrt(z-h+A+0j)
  if second:s=-s
  # cancellation-safe form of h-z+s via product (h-z+s)(h-z-s)=A^2
  return A*A/(h-z-s)
 R0=A*A/(h+abs(w))
 def S(z,second=False):return C*(R(z,second)+R(-z)-2*R0)/(z*z)
 def den(z,second=False):return bare-z*z-S(z,second)
 def rho(u):return C*np.sqrt(max(0.,(u-lo)*(hi-u)))/(np.pi*u*u) if lo<u<hi else 0.
 # Independent positive quadrature in k of bare and zero-mode sum rule.
 def psi2(k):return C/(B+2*A*np.sin(k/2)**2)**2
 norm=quad(lambda k:psi2(k),0,np.pi,epsabs=1e-10,epsrel=1e-10,limit=300)[0]/np.pi
 bq=A*quad(lambda k:np.cos(k)*psi2(k),0,np.pi,epsabs=1e-9,limit=300)[0]/np.pi
 sq=2*A*A*quad(lambda k:np.sin(k)**2*psi2(k)/(B+2*A*np.sin(k/2)**2),0,np.pi,epsabs=1e-8,limit=300)[0]/np.pi
 inertia=1+A*A*(4*h*h+A*A)/(4*h*w**4);p0=1/inertia
 iq=1+2*A*A*quad(lambda k:np.sin(k)**2*psi2(k)/(B+2*A*np.sin(k/2)**2)**3,0,np.pi,epsrel=1e-9,limit=300)[0]/np.pi
 assert abs(norm-1)<1e-8 and abs(bq-bare)<1e-8 and abs(sq-bare)<1e-8 and abs(iq/inertia-1)<1e-8
 # R(lo),R(hi) real at thresholds; numerical imaginary tiny due rounding.
 dlo=den(lo+0j).real;dhi=den(hi+0j).real
 # avoid cancellation at lower threshold by monotonicity: den(lo)<0 exactly from S'(x)>0.
 assert dhi<0
 O=np.sqrt(bare);golden_rule=np.pi*rho(O)/(2*O)
 # Solve on analytically continued sheet. Scale unknown shift by golden-rule width.
 def fun(x):
  z=O+golden_rule*(x[0]+1j*x[1]);d=den(z,True)/(2*O*golden_rule);return [d.real,d.imag]
 sol=root(fun,[0.,-1.],tol=1e-10);assert np.linalg.norm(fun(sol.x))<1e-6
 pole=O+golden_rule*(sol.x[0]+1j*sol.x[1]);gamma=-pole.imag;assert gamma>0 and lo<pole.real<hi
 # Direct continuum measure from retarded D. Near lo cancellation is mitigated by exact sum rule
 # and integration in split intervals around narrow resonance and threshold.
 def density(u):
  if not lo<u<hi:return 0.
  # Real R(u) = h-u within band, imaginary positive. R(-u) real.
  sreal=C*(h-u+R(-u).real-2*R0)/(u*u);im=np.pi*rho(u);re=bare-u*u-sreal
  return 2*u*rho(u)/(re*re+im*im)
 # Partition near resonance widths and lower edge. Stable high precision cross-check
 # for the integral; no dependence on measured data.
 cuts=sorted(set([lo,hi]+[lo+(hi-lo)*q for q in [1e-8,1e-6,1e-4,.01,.1,.5,.9]]+[pole.real+m*gamma for m in [-10000,-100,-10,-1,0,1,10,100,10000] if lo<pole.real+m*gamma<hi]))
 mass=sum(quad(density,a,b,epsabs=1e-9,epsrel=1e-7,limit=300)[0] for a,b in zip(cuts[:-1],cuts[1:]))
 moment=sum(quad(lambda u:u*u*density(u),a,b,epsabs=1e-8,epsrel=1e-7,limit=300)[0] for a,b in zip(cuts[:-1],cuts[1:]))
 assert abs(mass+p0-1)<3e-5 and abs(moment/bare-1)<3e-5
 print('CONTINUUM',dict(w=w,threshold=lo,bandtop=hi,normalization=norm,bare=bare,static_counterterm=sq,zero_weight=p0,renormalized_inertia=inertia,lower_D=dlo,upper_D=dhi,force_spectral_density=rho(O),golden_rule=golden_rule,pole_real=pole.real,pole_decay=gamma,decay_time=1/gamma,relative_width=gamma/O,continuum_weight=mass,second_moment=moment,root_res=np.linalg.norm(fun(sol.x))),flush=True)
 return gamma
if __name__=='__main__':
 for lab in [0,1]:
  for shared in [False,True]:response(source(lab,shared))
 print('ALL CONTINUUM ASSERTIONS PASSED')
