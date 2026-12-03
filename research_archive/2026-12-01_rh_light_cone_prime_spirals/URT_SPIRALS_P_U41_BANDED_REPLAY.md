# U41 independent banded replay — 2026-12-03
Manager handoff; P1/G1 OPEN. Read U40 commit 3861a614c786c2084f6b3344d94e47cea031a26b, root protocol/state/log/continuity, M46 board tail. While completing this calculation, the primary U41 file appeared on branch (blob dec671e157970bdfae329fe8641ae5c1f2533a00); create this independent replay rather than overwrite. Separate Cathedral CI FAIL at 400abbb, run 47143591328, not a test of this independent lane; left untouched. No schedules changed. Historical archive search incomplete.

Hypothesis: reciprocal screened triplet/singlet defect resists angular instability. Independently derived the same vector-harmonic polar block as U41: angular matrix [[L+2,-2sqrt(L)],[-2sqrt(L),L]]/r² for radial/poloidal triplet, L=j(j+1), scalar angular L/r². Potential diagonal a+2h²,a,c and radial/scalar cross 2khs with a=h²-1+ks²,c=k(h²-1)+3bs²+5ds⁴. Toroidal L/r²+a. j0 drops tangent. Translation derivative z=(r h',sqrt(2)h,-r s') after scalar sign reversal solves j1 at zero in interior. Cooperative ground state transform gives Q=integral sum z_i² f_i'^2 + sum_{i<j}(-H_ij) z_i z_j(f_i-f_j)² for test perturbation z*f. Conditional on strictly monotone profiles, no negative j1; translation violates fixed wall. Higher j comparison PSD since L-2-2(sqrt(L)-sqrt(2))>=0. Radial positive-solution transform with residual potential [[2h²,2khs],[2khs,2bs²+4ds⁴]] and toroidal ground state rh agree with U41. Not a proof of continuum monotonicity.

Executed local independent banded eigensolver (U41 uses sparse iterative eigsh and Schur pivots). 14 stationary parameter/grid configurations; base AND screened full radial/polar j1,j2,j3/toroidal j1 minima, 140 eigenvalue calculations. All code assertions passed and all screened minima positive in stdout. Agree with U41 on shared grids to absolute <5e-12 for reported common refined modes (rounded U41 values); no new physical discovery. Additional controls at R64 rather than R32 and j3; R64 dx=.05 base j0=-.0129857760461, screened j0=.00308196892760, j1=.000648219412909, j2=.00661932584521, j3=.0107048225377, t1=.00241852424796. Max stationary residual 5.45e-12. R32,64,128 at dx=.2 j1 values .00277398755715,.000647859836496,.000156188710681. R² lambda1 ~2.84,2.65,2.56, consistent with boundary-dependent soft mode, not a universal nonzero gap. Null k=0 and .2 at R64 remain uncondensed and positive. Three seeded k,b controls and sextic control stable. Physical prediction: independently calibrate material parameters and excite weak dipole/quadrupole modes; changing cavity radius changes measured frequency. No time-domain nonradial stability, continuum error enclosure, direct RH/golden spiral interaction, arithmetic spectrum or empirical evidence. Investigator selected action, cavity, topology, material controls and discretization. Related known ordinary monopole stability: Achucarro & Urrestilla PRL 85,3091 (2000), https://doi.org/10.1103/PhysRevLett.85.3091 . No literature novelty claim.

Reproduction (actual local code; OPENBLAS_NUM_THREADS=1 python u41_banded.py):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eig_banded
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve
from scipy.optimize import minimize

def run(R,dx,k,b,d=0):
 n=round(R/dx)-1;dx=R/(n+1);r=dx*np.arange(1,n+1);off=np.full(n-1,-1/dx**2)
 def D(u,right):return (2*u-np.r_[0,u[:-1]]-np.r_[u[1:],right])/dx**2
 def mat(a):return diags([off,2/dx**2+a,off],[-1,0,1],format='csc')
 def F(x):
  u,w=x;h=u/r;s=w/r;a=h*h-1
  return -np.array([D(u,R)+(2/r**2+a+k*s*s)*u,D(w,0)+(k*a+b*s*s+d*s**4)*w])
 def E(x):
  u,w=x;h=u/r;s=w/r
  return dx*(.5*np.sum(np.diff(np.column_stack([np.zeros(2),x,[R,0]]),axis=1)**2)/dx**2+sum(h*h+r*r*((h*h-1)**2/4+k*(h*h-1)*s*s/2+b*s**4/4+d*s**6/6)))
 def H(x):
  h,s=x/r;C=diags(2*k*h*s)
  return bmat([[mat(2/r**2+3*h*h-1+k*s*s),C],[C,mat(k*(h*h-1)+3*b*s*s+5*d*s**4)]],format='csc')
 u=r*r/np.sqrt(r*r+2)
 for _ in range(15):u+=spsolve(mat(2/r**2+3*(u/r)**2-1),F(np.array([u,np.zeros(n)]))[0])
 base=np.array([u,np.zeros(n)]);lam,z=eigh_tridiagonal(2/dx**2+k*((u/r)**2-1),off,select='i',select_range=(0,0));z=z[:,0];z*=np.sign(sum(z));z/=max(abs(z/r))
 st=base.copy()
 if lam[0]<0:
  def fg(y):
   x=y.reshape(2,n);return E(x),-dx*F(x).ravel()
  st=minimize(fg,np.array([u,.35*z]).ravel(),jac=True,method='L-BFGS-B',options=dict(gtol=1e-9,ftol=1e-14,maxiter=16000,maxcor=30)).x.reshape(2,n)
  for _ in range(8):st+=spsolve(H(st),F(st).ravel()).reshape(2,n)
  assert np.min(st[1])>0
 def spec(x):
  h,s=x/r;a=h*h-1+k*s*s;c=k*(h*h-1)+3*b*s*s+5*d*s**4
  def low(j):
   L=j*(j+1);m=3 if j else 2;ab=np.zeros((m+1,n*m));ab[0,0::m]=2/dx**2+(L+2)/r**2+a+2*h*h;ab[0,m-1::m]=2/dx**2+L/r**2+c
   ab[m,:-m]=-1/dx**2;ab[m-1,0::m]=2*k*h*s
   if j:
    ab[0,1::m]=2/dx**2+L/r**2+a;ab[1,0::m]=-2*np.sqrt(L)/r**2
   return eig_banded(ab,lower=True,eigvals_only=True,select='i',select_range=(0,0))[0]
  tor=eigh_tridiagonal(2/dx**2+2/r**2+a,off,select='i',select_range=(0,0),eigvals_only=True)[0]
  return np.array([low(0),low(1),low(2),low(3),tor])
 A=spec(base);B=spec(st);res=max(abs(F(st).ravel()));h=np.r_[0,st[0]/r,1];s=np.r_[st[1,0]/r[0],st[1]/r,0]
 print(f'R={R} dx={dx} k={k:.6f} b={b:.6f} d={d} residual={res:.3g} base={A.tolist()} screened={B.tolist()} dhmin={min(np.diff(h))/dx:.4g} dsmax={max(np.diff(s))/dx:.4g}',flush=True)
 assert res<1e-8 and B[2]>B[1] and B[3]>B[2] and B[4]>0
 return A,B
if __name__=='__main__':
 for R,dx in [(32,.2),(64,.2),(64,.1),(64,.05),(128,.2),(128,.1)]:run(R,dx,.5,1)
 for k,b,d in [(0,1,0),(.2,1,0),(.5,2,0),(.5,1,4),(.7,1,0)]:run(64,.1,k,b,d)
 rng=np.random.default_rng(41)
 for _ in range(3):run(64,.1,rng.uniform(.45,.7),rng.uniform(1,2))
~~~
Rounded receipt R,dx,k,b,d,base j0,screened j0,j1,j2,j3,t1:
~~~text
32 .2 .5 1 0 -.0128654016 .00977069697 .00277398756 .0262742631 .0426502790 .00976913375
64 .2 .5 1 0 -.0129853131 .00308144918 .000647859836 .00661926731 .0107047216 .00241850500
64 .1 .5 1 0 -.0129856769 .00308186492 .000648156521 .00661931414 .0107048024 .00241852040
64 .05 .5 1 0 -.0129857760 .00308196893 .000648219413 .00661932585 .0107048225 .00241852425
128 .2 .5 1 0 -.0129854056 .000830779786 .000156188711 .00165798159 .00267888171 .000602981258
128 .1 .5 1 0 -.0129857694 .000830829255 .000156309199 .00165798458 .00267888680 .000602982198
64 .1 0 1 0 .00240956655 .00240956655 .000646637688 .00662129648 .0107063020 .00241707853
64 .1 .2 1 0 .00115809890 .00115809890 .000646637688 .00662129648 .0107063020 .00241707853
64 .1 .5 2 0 -.0129856769 .00309228308 .000647300347 .00662044311 .0107056567 .00241770182
64 .1 .5 1 4 -.0129856769 .00301717269 .000648018385 .00661943636 .0107048757 .00241839303
64 .1 .7 1 0 -.0442215449 .00370227931 .000653712102 .00661326602 .0106998141 .00242234636
64 .1 .688538 1.767932 0 -.0419593371 .00369552221 .000649459708 .00661825298 .0107038541 .00241911447
64 .1 .481493 1.826988 0 -.0110389496 .00300442275 .000647256665 .00662047337 .0107056835 .00241768512
64 .1 .662268 1.349783 0 -.0369785774 .00362295683 .000650115668 .00661743214 .0107032179 .00241968239
~~~

RESUME HERE: U41 independently corroborated by distinct solver; same action and radial construction, not an independent physical model. Next evolve j1/j2 perturbations on U40 time-dependent radial screening with frozen-background controls and wall-return comparison, unless another specialist already completed this. No routine user notification. Manager can audit both notes.
