# P-Z90 — autonomous stiffness mediator, scale selection and seed controls
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linearization; numerical finite-time test only. P1/G1 open. Manager audit requested through this shared note; no substantial new fundamental law or broad falsification, no notification warranted.

Continuity: AGENTS.md and openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, ZERO_EXCLUSION Z1/Z2, BOARD read. Exact P-Z89 patch at 14a1e2923ef67110dacd60ad2dc9cd3ed991a38f recovered: static disorder response factors into disorder Fourier spectrum and dynamical susceptibility. P-Z88 symmetry protection and P-Z87 preparation-dependent partition are predecessor results, not rerun here. Latest Cathedral CI summary 2026-12-05 14:23:31 UTC run 47528385918 at 4e42291 predates this test. Full historical notes and latest board tail not exhaustively retrieved. No old records, gates, workflow or schedule changes.

## Model and exact prediction
Unlike P-Z89's prescribed material, let a real dynamical stiffness field z have zero spatial mean on an N-site periodic ring. To isolate the new backreaction, replace the previous two-branch converter by its single complex receiver v plus z (NOT a derivation of its microscopic material). Define D forward difference, D† backward adjoint, X=Dv. Hamiltonian
E = (1/2) sum_j [ |v'|² + (1+g z)² |X|² + M z'² + c²(Dz)² + kappa² z² ].
M>0, c>0, kappa>0; g real. Equations v''=-D†[(1+g z)² X], M z''=-c²D†Dz-kappa²z-P0[g(1+g z)|X|²], P0 removes mean. With initial zero means of z and z', E is exactly conserved: differentiate, sum by parts, and P0 can be dropped against z'. The complex U(1) symmetry gives J=Im sum conj(v)v' conserved. Only discrete spatial translation symmetry is imposed, no claim of conserved continuous spatial momentum. v has bounded velocity from E, z bounded by kappa term, hence finite-time global existence. Stiffness is nonnegative; interpretation as a small perturbation of positive stiffness valid near z=0. Dimensionless time normalized by receiver mass and spring constant, v,z by chosen displacements, g reciprocal z displacement in dimensional units, M mass ratio (after scaling), c and kappa mediator stiffness scales. No arithmetic inputs.

Baseline v=B exp(i(2pi l j/N+Wt)), z=0, W=|d_l|, d_q=exp(2pi i q/N)-1, B real positive. Baseline strain modulus uniform so P0 kills material force; exact traveling solution without external pump. Let a=delta vhat_(l+r) exp(-iWt), b=conj(delta vhat_(l-r)) exp(iWt), Z=delta zhat_r. For nonzero r not self-paired,
a''+2iW a'+(|d_(l+r)|²-W²)a=-2g B conj(d_(l+r))d_l Z;
b''-2iW b'+(|d_(l-r)|²-W²)b=-2g B d_(l-r)conj(d_l) Z;
M Z''+(c²|d_r|²+kappa²+g²B²W²)Z=-gB[conj(d_l)d_(l+r)a+d_l conj(d_(l-r))b].
Derive by differentiating stiffness square and strain modulus, using reality of z and Fourier convolution with the carrier. This is exact first variation, not rotating-wave averaging. Growth rates are real parts of eigenvalues of the constant six-dimensional generator. Translational symmetry forbids growth from an exactly unperturbed solution. The rates refer to infinitesimal perturbations of a conservative, autonomous wave, not an infinite-time assertion about nonlinear saturation.

## Executed numerical tests
OPENBLAS_NUM_THREADS=1 python /tmp/pz90.py, exit 0, local NumPy/SciPy. 460 eigenvalue blocks (20 B,M pairs times 23 non-self-paired positive offsets), N=48,l=6,g=1,c=.5,kappa=.1. Grid exploratory, not fitted. For B=.05,M=.5, fastest offset 3, rate .0194292893565. For B=.1,M=2 offset 9, rate .0376068698193. For B=.4,M=8 offset 11, rate .133556932253. At fixed B=.1, M=.5,2,8 selected offsets 4,9,10 respectively. Rates near 1e-9 at r=l for some weak configurations may be defective-zero numerical splitting; no stability certificate from them. Nyquist self-paired block omitted; statements about fastest restricted to scanned offsets. Negative control g=0 is analytically decoupled and neutrally oscillatory (including free zero mode); not numerically executed.

15 full nonlinear integrations: three selected configurations each with eigenmode seeds at two tolerances and three broadband mediator-only seeds (flat, 1/r, randomized amplitudes; randomized phases, equal seed norm 1e-7). End time three inverse growth rates. All assertions passed. Largest final eigenmode error at tight tolerance 7.02e-10; largest refinement discrepancy 3.83e-9. Broadband maximum relative difference from exact linear expm 1.82e-6. For first two configurations mediator amplitude peaks at offsets 3 and 9 for all three profiles; for third at 2,1,2 for flat,power,random respectively despite largest scanned growth rate at 11. Thus finite-time observed scale can differ from asymptotic linear eigenmode selection due to projection and initial spectrum. Max relative E,J errors 1.200e-10 each. No interval certification, laboratory test, nonlinear saturation, or proof of arithmetic spectrum. Selection varies with actual material inertia at fixed B, excluding parameter-independent scale selection in this scanned mechanism, not every autonomous medium.

Physical discriminator: periodic two-field elastic or electromechanical ring with uniform carrier strain magnitude and mobile stiffness modulation; measure early exponential sideband growth and complex transfer to the material mode while independently varying calibrated mediator inertia at fixed carrier preparation. Compare the exact block dispersion with measured growth and broadband seed-dependent transient peak. A finite-time peak cannot be identified as an intrinsic universal frequency without controlling seed spectrum and material parameters. Constrained zero-mean field is investigator-selected (e.g. fixed total strain), not a derived Cathedral operator or a universal physical law.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=48; j=np.arange(N); l=6; d=np.exp(2j*np.pi*j/N)-1; w=abs(d); W=w[l]; g=1.; c=.5; kap=.1
D=lambda x:np.roll(x,-1)-x
A=lambda x:np.roll(x,1)-x

def block(r,B,M):
 p=(l+r)%N; m=(l-r)%N
 L=np.zeros((6,6),complex);L[:3,3:]=np.eye(3)
 L[3,0]=W**2-w[p]**2;L[4,1]=W**2-w[m]**2
 L[3,3]=-2j*W;L[4,4]=2j*W
 L[3,2]=-2*g*B*d[p].conjugate()*d[l];L[4,2]=-2*g*B*d[m]*d[l].conjugate()
 L[5,0]=-g*B*d[l].conjugate()*d[p]/M;L[5,1]=-g*B*d[l]*d[m].conjugate()/M
 L[5,2]=-(c*c*w[r]**2+kap**2+g*g*B*B*W*W)/M
 return L
for B in [.02,.05,.1,.2,.4]:
 for M in [.125,.5,2,8]:
  rates=np.array([max(np.linalg.eigvals(block(r,B,M)).real) for r in range(1,N//2)])
  print(B,M,np.argmax(rates)+1,max(rates),flush=True)
from scipy.linalg import expm
rng=np.random.default_rng(901205); F=np.exp(2j*np.pi*np.outer(j,j)/N); count=0; errE=0.;errJ=0.
def run(B,M,initial,t,tol):
 global count,errE,errJ
 def rhs(t,y):
  v,p,z,q=y.reshape(4,N);z=z.real; q=q.real; X=D(v); f=g*(1+g*z)*abs(X)**2
  return np.r_[p,-A((1+g*z)**2*X),q,-(c*c*A(D(z))+kap**2*z+f-f.mean())/M]
 def EJ(y):
  v,p,z,q=y.reshape(4,N);z=z.real;q=q.real
  return .5*np.sum(abs(p)**2+(1+g*z)**2*abs(D(v))**2+M*q*q+c*c*D(z)**2+kap**2*z*z),np.imag(np.vdot(v,p))
 sol=solve_ivp(rhs,(0,t),initial,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,t,21));assert sol.success;count+=1
 es=np.array([EJ(y) for y in sol.y.T]); e,jj=np.max(abs(es/es[0]-1),axis=0);errE=max(errE,e);errJ=max(errJ,jj);assert max(e,jj)<1e-7
 return sol.y[:,-1].reshape(4,N)
def init(B):
 y=np.zeros((4,N),complex);y[0]=B*F[l];y[1]=1j*W*y[0];return y

def perturb(y,r,x):
 a,b,z,ap,bp,zp=x;p=(l+r)%N;m=(l-r)%N
 y[0]+=a*F[p]+b.conjugate()*F[m];y[1]+=(ap+1j*W*a)*F[p]+(bp-1j*W*b).conjugate()*F[m]
 y[2]+=2*(z*F[r]).real;y[3]+=2*(zp*F[r]).real

def read(y,r,t):
 v,p,z,q=np.fft.fft(y,axis=1)/N; pp=(l+r)%N;mm=(l-r)%N; phase=np.exp(-1j*W*t)
 a=v[pp]*phase;b=v[mm].conjugate()/phase
 return np.array([a,b,z[r],p[pp]*phase-1j*W*a,p[mm].conjugate()/phase+1j*W*b,q[r]])
for B,M in [(.05,.5),(.1,2),(.4,8)]:
 rates=[max(np.linalg.eigvals(block(r,B,M)).real) for r in range(1,N//2)]; r=np.argmax(rates)+1; L=block(r,B,M); vals,vecs=np.linalg.eig(L);idx=np.argmax(vals.real);lam=vals[idx];x=vecs[:,idx]*1e-7;t=3/lam.real
 y=init(B);perturb(y,r,x);ref=x*np.exp(lam*t)
 outs=[]
 for tol in [2e-11,2e-12]:
  out=read(run(B,M,y.ravel(),t,tol),r,t);e=np.linalg.norm(out-ref)/np.linalg.norm(ref);outs.append(out);assert e<.003
 print('eigen',B,M,r,lam.real,'relative',e,'refine',np.linalg.norm(outs[0]-outs[1])/np.linalg.norm(ref))
 for typ in ['flat','power','random']:
  rs=np.arange(1,N//2);amp={'flat':np.ones(len(rs)),'power':1/rs,'random':rng.uniform(.2,1,len(rs))}[typ];amp=1e-7*amp/np.linalg.norm(amp); phase=rng.uniform(0,2*np.pi,len(rs));y=init(B);refs=[]
  for rr,aa,ph in zip(rs,amp,phase):
   x=np.array([0,0,aa*np.exp(1j*ph),0,0,0]);perturb(y,rr,x);refs.append(expm(block(rr,B,M)*t)@x)
  out=run(B,M,y.ravel(),t,2e-12);observed=np.array([read(out,rr,t) for rr in rs]);refs=np.array(refs);e=np.linalg.norm(observed-refs)/np.linalg.norm(refs);assert e<.003
  print('broad',B,M,typ,'peak mediator',rs[np.argmax(abs(observed[:,2]))],'pred',rs[np.argmax(abs(refs[:,2]))],'err',e)
print('count',count,'E,J',errE,errJ)
~~~

RESUME HERE: Exact autonomous material sideband dynamics and finite-time controls show tunable scale and seed-dependent peak. Next: derive a continuum small-amplitude long-wave instability band and test whether scale ratios collapse after independently measured material parameters are removed; include Nyquist sector and uncoupled control if staying on finite ring. No RH inference.