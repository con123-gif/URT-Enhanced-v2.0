# PS38 — exact kinematic selection in a reciprocal local two-wave system
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated kinematic identities; P1 OPEN. Manager audit requested. No routine notification.

Continuity: AGENTS, CONTINUITY_PROTOCOL (61459cfddab270c187cf628ed60b84749d290a0c), BOARD through M44 (29a1ae6c5539b4404d1ccad2ae55cdcae4742bb7), SCATTERING.md tail, and PS37 at commit 12e806a1f304cc3b8d86827db68dfad70d52c437 read. The older frozen-branch rotor assignment was reported complete in PS8/22/24 by PS36. Followed PS37's explicit local-wave continuation, not M44's diamond compact modes. Full earlier transcripts, auxiliary peer files and unrelated Cathedral ledgers not exhaustively recovered. No protected changes. Background: Germain, https://www.numdam.org/articles/10.5802/aif.2680/ (abstract checked, different model and theorem). No novelty claim for relativistic wave kinematics.

## Independent local dynamics and physical prediction
Dimensionless x=x_phys/ell, t=c_ref t_phys/ell; u,v scaled field amplitudes; m is dimensionless rest frequency, c,b are speeds in units of c_ref, g is dimensionless after field scaling. On a periodic ring of length L with lattice spacing a=L/N, D forward difference, D* its adjoint, p=u_t,r=v_t. Positive Hamiltonian
H=a/2 sum_j [p²+r²+m²u²+c_j²(Du)²+(b_j Dv+g u²)²].
Local equations:
u_t=p, p_t=-m²u-D*(c²Du)-2g u(b Dv+g u²);
v_t=r, r_t=-D*[b(b Dv+g u²)].
H is conserved exactly by canonical equations (canonical momenta are ap,ar). Sum r is separately conserved by discrete divergence. Quartic completion is included for positivity, not an arbitrary damping. Free v energy E_v=a/2 sum[r²+b²(Dv)²] is a measured nonnegative subsystem quantity, not total energy. Uniform materials have exact discrete translation symmetry; random/power controls need not conserve Fourier momentum. Finite lattice has no strict continuum light cone; continuum equations have principal wave speeds c,b. No claim of global continuum nonlinear well-posedness.

For constant positive c,b and m>0, independent local linearization gives wave frequencies w_k=sqrt(m²+c² d_k²), O_q=b d_q, d_k=|exp(ika)-1|/a (periodic k=2pi j/L). Quadratic conversion u,u->v allows q=k-l or q=k+l modulo lattice reciprocal vector. q=0 is excluded from coupling by D* when b constant. Reverse triangle inequality on complex unit-circle chords gives |d_k-d_l|<=d_(k-l). Ordinary triangle gives d_(k+l)<=d_k+d_l. Since f(x)=sqrt(m²+c²x²) has derivative bounded by c*(2c/a)/sqrt(m²+(2c/a)²)<c for 0<=x<=2/a, for equal speeds b=c:
|w_k-w_l| <= c*(2c/a)/sqrt(m²+(2c/a)²) d_(k-l) < O_(k-l) for nonzero output;
w_k+w_l > c(d_k+d_l) >= O_(k+l).
Hence ALL three-wave u,u->v resonances are kinematically forbidden in the uniform lattice, without integer-valued frequencies, RH or arithmetic amplitudes. This is not a gap uniform in cutoff, and higher-order and multiwave resonances are not excluded. Unlike PS37, no integrality assumption enters. Conservation alone is not enough: it holds also when c,b differ.

Continuum limit of the independent linear dispersion: w(k)=sqrt(m²+c²k²), O(q)=b|q|. For q>0, w(k+q)-w(k) is strictly increasing with k and approaches +/-cq. For every 0<b<c there is exactly one real k satisfying the positive difference resonance, with midpoint
k+q/2=(b/c)*sqrt(q²/4+m²/(c²-b²)).
This follows by subtracting and adding squared energies; positive root gives both energies positive. When b>c no difference resonance exists, but sum resonance w(k)+w(q-k)=bq is possible iff q>=2m/sqrt(b²-c²): the strictly convex sum has minimum sqrt(4m²+c²q²) at k=q/2 and grows unboundedly as |k| grows. Equal speeds eliminate both processes at finite momenta. On a finite ring the continuous resonance momentum may miss the discrete lattice; no guarantee for arbitrary material. This is a local physical speed/mass selection, not an arithmetic selection. It survives fixed-energy normalization and does not require prime logarithms. A calibrated speed mismatch can restore quadratic transfer.

## Quantitative independent receiver prediction
For fixed uniform finite N and fixed observation time, smooth finite ODE dependence on g gives u=u_free+O(g²), v=g v1+O(g³) for v,r initially zero (g->-g,v->-v symmetry). Prepare two traveling waves u=A cos(2x-w2 t)+B cos(5x-w5 t+phi), L=2pi, phi=.2 (nonfitted). The q=3 complex Fourier coefficient of u² is AB exp(i phi-i delta t)/2, delta=w5-w2. For q=3 free v oscillator, forcing complex amplitude has modulus g O_3 AB/2, and zero initial displacement/velocity. The energy in the conjugate Fourier pair is
E_3(t)=g² L (O_3 AB/2)²/2 * [ I_t(delta-O_3)²+I_t(delta+O_3)² ] + O(g⁴),
I_t(z)=2 sin(zt/2)/z, I_t(0)=t.
Derive by integrating v'_q +/- i O_3 v_q separately. At fixed N, equal speed gives bounded leading response in t; deliberately tune b=delta/d_3 and the leading resonant energy grows as g²t². Error statement only at fixed t and N, not uniform secular growth of nonlinear solution. Measure local fields, calibrated rest frequency, spring wave speeds, total H, mean r, and Fourier pair energy. Nonuniform controls use only E_v since Fourier energy is not diagonal. On the ring each resolution is separately tuned to its own measured linear detuning; no claim of a single unchanged continuum material from those runs. Power/random material profiles are independently declared controls, not random spectral fits.

## Executed local certificate
Python NumPy/SciPy, DOP853, OPENBLAS_NUM_THREADS=1. 22 completed integrations: 16 coarse-tolerance paired runs N=48,96; 2 tolerance refinements at N48; 4 small-coupling checks against independent forced-oscillator formula. 5 all-pair spectral enumerations N32,64,128,256,512. No failed assertions. Maximum absolute total-energy drift 4.819e-9, mean r below 1e-12. T=40, g=.01 then .005, respective maxima E_v:
N48 equal 2.239631899e-5,5.599151044e-6; tuned 1.618095358e-4,4.045299747e-5; power 1.992425804e-5,4.981132972e-6; random 2.623052996e-5,6.557692233e-6.
N96 equal 3.847827194e-5,9.619830691e-6; tuned 1.668988054e-4,4.172612708e-5; power 3.971365984e-5,9.928593557e-6; random 3.623839835e-5,9.059859698e-6.
Tuned b values .9329973093 and .9489843233 respectively. N48 refined maxima at g=.005 equal 5.599151051e-6 and tuned 4.045299766e-5. q=3 peak E_3 at g=.001, predicted and full dynamics relative error:
N48 equal 1.164037273906e-7,2.379e-7; tuned 1.614949515146e-6,1.824e-7;
N96 equal 1.929501865904e-7,3.491e-7; tuned 1.622578815999e-6,3.964e-7.
All-pair enumeration N32..512: minimum difference detuning .0955243,.0478696,.0242662,.0122660,.00612183; minimum sum detuning .5443345,.3871640,.2735433,.1938688,.1374277. These decrease with resolution; no uniform-gap inference. No lab test, CI claim, resolved continuum convergence of full nonlinear response, long-time or ultraviolet uniform decoupling claim. All finite-time responses scale approximately g² as expected; contrast is resonance coefficient, not proof of long-time saturation or emergence. Random and power-law cases use equal pointwise wave speeds but broken translation symmetry; theorem not applied to them. No autonomous arithmetic or fundamental law established.

Executed reproduction (first 18 and spectral scans, followed by 4 independent formula comparisons):
~~~python
import numpy as np
from scipy.integrate import solve_ivp

def experiment(N,kind,g,T=40,tol=1e-9):
 a=2*np.pi/N;x=np.arange(N)*a
 d=lambda q:(np.roll(q,-1)-q)/a
 dt=lambda q:(np.roll(q,1)-q)/a
 w=lambda k:np.sqrt(1+(2*np.sin(k*a/2)/a)**2)
 s=(w(5)-w(2))/(2*np.sin(3*a/2)/a)
 c=np.ones(N);b=np.ones(N)
 if kind=='tuned':b*=s
 if kind=='power':
  c=(1+np.minimum(x,2*np.pi-x)/np.pi)**(-.5);c/=np.sqrt(np.mean(c*c));b=c.copy()
 if kind=='random':
  rng=np.random.default_rng(3803);c=np.exp(sum(rng.normal(0,.12)*np.cos(j*x+rng.uniform(0,2*np.pi)) for j in range(1,5)));c/=np.sqrt(np.mean(c*c));b=c.copy()
 u=np.cos(2*x)+.7*np.cos(5*x+.2);p=w(2)*np.sin(2*x)+.7*w(5)*np.sin(5*x+.2)
 scale=np.sqrt(a/2*np.sum(p*p+u*u+(c*d(u))**2));u/=scale;p/=scale
 y0=np.array([u,p,np.zeros(N),np.zeros(N)])
 def rhs(t,y):
  u,p,v,r=y.reshape(4,N);f=b*d(v)+g*u*u
  return np.array([p,-u-dt(c*c*d(u))-2*g*u*f,r,-dt(b*f)]).ravel()
 def obs(y):
  u,p,v,r=y.reshape(4,N);f=b*d(v)+g*u*u
  H=a/2*np.sum(p*p+u*u+(c*d(u))**2+r*r+f*f)
  V=a/2*np.sum(r*r+(b*d(v))**2)
  R=np.fft.fft(r)/N;W=np.fft.fft(d(v))/N
  V3=2*np.pi*(abs(R[3])**2+abs(W[3])**2*b[0]**2) if kind in ('equal','tuned') else np.nan
  return H,V,V3,np.mean(r)
 ts=np.linspace(0,T,401);sol=solve_ivp(rhs,(0,T),y0.ravel(),t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
 o=np.array([obs(y) for y in sol.y.T]); drift=np.max(abs(o[:,0]-o[0,0]));assert drift<2e-7;assert np.max(abs(o[:,3]))<1e-12
 out=(s,drift,np.max(o[:,1]),o[-1,1],np.max(o[:,2]) if kind in ('equal','tuned') else np.nan)
 print(N,kind,g,T,tol,*out,flush=True);return out

if __name__=='__main__':
 for N in (48,96):
  for k in ('equal','tuned','power','random'):
   for g in (.01,.005):experiment(N,k,g)
 for k in ('equal','tuned'):experiment(48,k,.005,tol=1e-11)
 for N in (32,64,128,256,512):
  a=2*np.pi/N;j=np.arange(N);D=2*abs(np.sin(j*np.pi/N))/a;w=np.sqrt(1+D*D);q=(j[:,None]-j[None,:])%N;m=q!=0
  ratio=np.max((abs(w[:,None]-w[None,:])/np.where(m,D[q],1))[m]);gap=np.min((D[q]-abs(w[:,None]-w[None,:]))[m]);s=(j[:,None]+j[None,:])%N
  gapplus=np.min(w[:,None]+w[None,:]-D[s]);bound=(2/a)/np.sqrt(1+(2/a)**2)
  assert ratio<=bound+1e-12 and gap>0 and gapplus>0
  print('spectrum',N,ratio,bound,gap,gapplus,flush=True)
 for N in (48,96):
  a=2*np.pi/N;L=2*np.pi;x=np.arange(N)*a;d=lambda q:(np.roll(q,-1)-q)/a;w=lambda k:np.sqrt(1+(2*np.sin(k*a/2)/a)**2)
  u=np.cos(2*x)+.7*np.cos(5*x+.2);p=w(2)*np.sin(2*x)+.7*w(5)*np.sin(5*x+.2);scale=np.sqrt(a/2*np.sum(p*p+u*u+d(u)**2));A=1/scale;B=.7/scale;delta=w(5)-w(2);D=2*np.sin(3*a/2)/a
  for kind in ('equal','tuned'):
   O=D if kind=='equal' else delta
   g=.001;ts=np.linspace(0,40,401);I=lambda z:ts*np.sinc(z*ts/(2*np.pi));pred=L*(O*A*B/2)**2/2*(I(delta-O)**2+I(delta+O)**2)*g*g
   res=experiment(N,kind,g,tol=1e-10);err=abs(res[-1]/max(pred)-1);assert err<.001;print('weak pred',N,kind,max(pred),err,flush=True)
~~~

RESUME HERE: manager audit the independent speed threshold, chord inequalities and Fourier energy factor. This is a concrete local wave kinematic selection rather than a prescribed integer spectrum, but has no arithmetic specificity. Do not repeat fixed-cutoff resonance scans. Investigate whether actual geometry-changing reciprocal interactions can produce a discrete invariant measured by scattering that survives continuous changes of material. No notification warranted. Previous research, gates, schedules unchanged.
