# P-U130 — screened vortex pair force, phase-matched null controls
2026-12-07. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model result only. P1/G1 open. Prior U129 beb1e676476a7d24051be540ef1c66df5786a760 (commit note read), U128 angular instability and U125 flux (live notes read). Read AGENTS, excerpts of state/log/protocol/continuity/BOARD and latest unrelated CI PASS 8ff35a0 run 47898059077. Historical retrieval incomplete. Independent RH physics lane, no native Cathedral operator or gate change. Do not claim priority.

Hypothesis: interacting spiral-bearing wave packets might select an intrinsic geometric separation. Test the force law before attempting long-time orbit simulations. Extend U125 to two distinguishable matter components sharing one finite-speed real field: i psi_j,t=-Delta psi_j/2-u psi_j, u_tt=c²(Delta u-u+rho1+rho2), rho_j=|psi_j|². Units screening length a and time ma²/hbar as in U125. Set g=0. Separate self-mediators with identical initial profiles provide the no-cross-interaction control. This is a selected physical model, not a derivation from URT or RH. No prime or zeta data. Matter is nonrelativistic; mediator only is finite speed.

Exact independently testable force: initial u=(1-Delta)^(-1)(rho1+rho2), u_t=0. In R² the Green function is K0(r)/(2pi). For a compact radial density of support radius A, the exterior field is Q K0(r)/(2pi), Q=2pi integral_0^A rho(r) I0(r) r dr, by angular averaging of the modified Bessel Green function. For disjoint circular supports (d>A1+A2), averaging once more gives cross energy -Q1 Q2 K0(d)/(2pi) and attractive force magnitude Q1 Q2 K1(d)/(2pi). The force on the left component follows directly from d P_j/dt=integral rho_j grad u, P_j=integral Im(conj(psi_j) grad psi_j); self force vanishes initially by oddness of the Green gradient. This force is independent of initial phase and c at static field preparation, not necessarily later. Total momentum sum_j P_j - integral u_t grad u/c² is conserved by translation symmetry, and E=sum_j integral |grad psi_j|²/2 + integral (|grad u|²+u²+u_t²/c²)/2 - integral u(rho1+rho2) is conserved. Separate-field control sums field contributions. K1(d)>0, strictly decreasing (derivative -K0-K1/d), with exponential tail sqrt(pi/(2d)) exp(-d). Thus this static mechanism has no preferred nonzero separation or discrete golden/logarithmic hierarchy; no general prohibition on dynamic rotating bound states or other interactions. A different result requires a different mechanism, e.g. currents, interference in the same species, or retarded radiation.

Executed NumPy/SciPy in local container. Twelve final static measurements at d=4.5,6,8,10 and three grids/domains. Each charge ±1 vortex has compact radius 2, mass 5; radial density proportional to (r/A)^2 exp(-2(r/A)^2/(1-(r/A)^2)) inside A. Q=6.703489029231667. Prediction and measured finest enlarged grid N320,L40:
d | prediction | measurement | relative deviation
4.5 | .0506218857458564 | .0506217316785991 | -3.04e-6
6 | .00961159058726564 | .0096115646973360 | -2.69e-6
8 | .00111118635587258 | .00111118317416684 | -2.86e-6
10 | .000133374317697238 | .000133373650903224 | -5.00e-6
Coarse N128,L32 error at d10 was .0037972 relative, refinement necessary. This is verification of a standard screened-force mechanism, not a new fundamental force.

Twenty final short nonlinear trajectories (10 initial runs, 10 paired refined runs), T=.2, d=6, c=1 except one c=.25. Golden winding multiplies radius by phi per turn outside regularized core; generic power phase and two random smooth phase masks each add exactly .1 kinetic energy per species. Density unchanged initially. Refined N192,L32,dt=.005 cross-minus-self momentum increments:
plain +.0019541054691, -.0019541905735
golden +.0019549795972, -.0019530925027
power +.0019365588969, -.0019721107496
random17 +.0019287739096, -.0019794723951
random18 +.0019738181287, -.0019354816250
At coarse resolution raw random17 increment on left was +.0045607, random18 -.00008146; matched self-controls show these are misleading as cross-attraction measurements. The mean inward cross-induced impulse of all five preparations differs by less than .04% of plain, and the golden versus plain difference is below the refined golden impulse-balance error. No evidence of preferential golden attraction. At coarse dt .01 c=.25 changes left raw impulse by only 2.34e-8 vs c=1; this is not a causal signal-onset test, because the static mediator is already present. At refined plain run max global energy drift 2.735e-6, momentum drift 1.315e-7, norm drift 1.590e-13, impulse balance residual 2.483e-7. Refined paired golden max impulse balance error 3.440e-6; coarse golden total momentum error .0001179, hence reject tiny coarse phase differences. All final programmed guards passed. Same dx domain enlargement plain changed impulse ~1.3e-7. Initial short simulation block was executed twice, second replay includes paired controls; counts above refer only to final run.

Limitations: selected g, c, masses, radii, separation and initial masks; distinguishable components exclude coherent cross interference by construction. Compact packets not stationary equilibria. Finite periodic square, non-dealiased split step, short interval, static initial mediator, unequal phase moments despite energy matching, two random seeds. No direct golden tunnel, arithmetic spectrum, RH spiral or independent CI/lab validation. No discovery meeting notification threshold. Next distinct test: causal onset with initially absent cross mediator and independently predicted retarded response, or same-field interference forces from localized stationary packets (must explicitly control relative phase and overlap), not more static Yukawa scans. Manager audit before promotion.

## Reproducibility
Extract Python fenced source as u130.py and run OPENBLAS_NUM_THREADS=1 python u130.py. Numerical operations exactly as locally executed.
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.integrate import quad
from scipy.special import i0,k1
from scipy.optimize import brentq
A=2.; mass=5.
def shape(r):
 z=np.minimum((r/A)**2,1);return z*np.exp(-2*z/np.maximum(1-z,1e-100))
Z=2*np.pi*quad(lambda r:r*shape(r),0,A,epsabs=1e-12)[0]
Q=2*np.pi*mass/Z*quad(lambda r:r*shape(r)*i0(r),0,A,epsabs=1e-12)[0]
def run(N,L,d,c=1.,dt=.01,T=0.,kind='plain',cross=True):
 dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*fftfreq(N,dx);kx=k[:,None];ky=k[None,:];K=kx*kx+ky*ky
 def I(a):return float(np.sum(a)*dx*dx)
 def grad(p):f=fft2(p);return ifft2(1j*kx*f),ifft2(1j*ky*f)
 def KE(p):a,b=grad(p);return I(abs(a)**2+abs(b)**2)/2
 def profile(s):
  xx=X-s*d/2;r=np.hypot(xx,Y);z=np.minimum((r/A)**2,1);p=(xx+1j*s*Y)/A*np.exp(-z/np.maximum(1-z,1e-100));p*=np.sqrt(mass/I(abs(p)**2))
  if kind!='plain':
   h=np.sqrt(r*r+.2**2);th=np.arctan2(Y,xx);env=r/h
   if kind=='golden':f=env*np.cos(th-2*np.pi/np.log((1+np.sqrt(5))/2)*np.log(h))
   elif kind=='power':f=env*np.cos(th-h**1.4)
   else:
    rng=np.random.default_rng(int(kind[6:]));f=env*sum(np.cos(th-j*h+rng.uniform(0,2*np.pi))/j for j in range(1,6))
   e=KE(p);a=brentq(lambda a:KE(p*np.exp(1j*a*f))-e-.1,0,4);p*=np.exp(1j*a*f)
  return p
 p=np.array([profile(-1),profile(1)]);r=abs(p)**2
 def solve(r):return ifft2(fft2(r)/(1+K)).real
 # Static force on left from right, independent of its phase.
 force=I(r[0]*grad(solve(r[1]))[0].real);pred=Q*Q/(2*np.pi)*k1(d)
 if T==0:return force,pred
 # Independent species; shared field or independent self-fields.
 source=lambda r:np.sum(r,axis=0,keepdims=True) if cross else r
 u=solve(source(r));v=np.zeros_like(u);om=c*np.sqrt(1+K);co=np.cos(om*dt/2);si=np.sin(om*dt/2);ph=np.exp(-1j*dt*K/4)
 def obs():
  r=abs(p)**2;px,py=grad(p);ux,uy=grad(u)
  P=np.array([I((p[j].conj()*px[j]).imag) for j in range(2)])
  E=I(np.sum(abs(px)**2+abs(py)**2,axis=0)/2)+I(np.sum((abs(ux)**2+abs(uy)**2+u*u+v*v/c**2)/2,axis=0))-I(np.sum(u*r,axis=0))
  F=np.array([I(r[j]*ux[0 if cross else j].real) for j in range(2)])
  # mediator momentum is - integral u_t grad u / c^2
  Ptot=P.sum()-I(np.sum(v*ux.real,axis=0))/c**2
  return P,E,F,Ptot,np.array([I(a) for a in r])
 def free():
  nonlocal p,u,v
  p=ifft2(fft2(p)*ph);U=fft2(u);V=fft2(v);u=ifft2(co*U+si/om*V).real;v=ifft2(co*V-om*si*U).real
 p0,e0,f0,pt0,m0=obs();prev=f0;imp=np.zeros(2);em=pm=mm=0.;steps=round(T/dt)
 for j in range(steps):
  free();r=abs(p)**2;p*=np.exp(1j*dt*u);v+=dt*c*c*source(r);free()
  pp,ee,ff,pt,mmass=obs();imp+=dt*(prev+ff)/2;prev=ff;em=max(em,abs(ee-e0));pm=max(pm,abs(pt-pt0));mm=max(mm,max(abs(mmass-m0)))
 err=max(abs(pp-p0-imp));return dict(N=N,L=L,d=d,c=c,dt=dt,T=T,kind=kind,cross=cross,force=force,pred=pred,dp=(pp-p0).tolist(),imp=imp.tolist(),imp_error=err,E_error=em,P_error=pm,M_error=mm)
if __name__=='__main__':
 print('Q',Q)
 for N,L in [(128,32),(256,32),(320,40)]:
  for d in [4.5,6,8,10]:
   f,p=run(N,L,d); print('static',N,L,d,f,p,f/p-1);assert abs(f/p-1)<.01
 for kw in [dict(),dict(c=.25),dict(cross=False),dict(kind='golden'),dict(kind='power'),dict(kind='random17'),dict(kind='random18'),dict(N=192,dt=.005),dict(N=192,L=48),dict(N=192,dt=.005,kind='golden')]:
  args=dict(N=128,L=32,d=6.,T=.2);args.update(kw);out=run(**args);print(out,flush=True);assert out['M_error']<1e-10 and out['E_error']<.03 and out['P_error']<.003 and out['imp_error']<.003
 for kind in ['plain','golden','power','random17','random18']:
  a=run(192,32,6.,dt=.005,T=.2,kind=kind);b=run(192,32,6.,dt=.005,T=.2,kind=kind,cross=False)
  diff=np.array(a['dp'])-np.array(b['dp']);print('paired',kind,diff.tolist(),'impulse_error',a['imp_error'],b['imp_error'],'energy_error',a['E_error'],b['E_error'],flush=True)
  assert min(diff[0],-diff[1])>.001 and max(a['imp_error'],b['imp_error'])<1e-5 and max(a['M_error'],b['M_error'])<1e-10 and max(a['E_error'],b['E_error'])<1e-5
~~~
