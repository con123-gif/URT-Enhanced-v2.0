# P-U12 independent rectangular extension — 2026-12-02
URT Spiral Structure lane. Root AGENTS 8db0201d, CONTINUITY_PROTOCOL, BOARD P-M14, live U11 (ad01027693b811701918637365cf39e3ce2d1be8) read. On write, U12 already existed (blob fd7c476c676b874628e5cba7b81c0e3864d12ab2); fetched and reconciled, not overwritten. U12 had independently derived moving-basis Hamiltonian and Milne transform for a circular radial cavity. Present work is an independent review and nonradial rectangle extension, including actual angular/transverse mode degeneracy splitting, full-spectrum Weyl obstruction and new controls, not a separate fundamental discovery. Full old transcripts not recovered. No old gates, board, workflows or schedules edited.

## Model and derivation
Hypothesis: actual two-dimensional moving-boundary mode mixing may select arithmetic or golden spectral ratios absent from U11's diagonal approximation. No zeta or golden frequencies input. For a centered bounded Lipschitz reference domain D, Dirichlet wave domain x in R(t)D, with prescribed ballistic R=Vt, V max|y|<c, transform s=sqrt(t²-|x|²/c²), rapidity r=artanh(|x|/(ct)), angle theta, eta=log(s/s0). Metric -c² ds²+c²s²(dr²+sinh²(r)dtheta²). Boundary becomes fixed bounded hyperbolic region U specified by tanh(r) direction=(V/c)y. Rescale physical scalar psi=(s/s0)^(-1/2)f:
    f_etaeta+(-Delta_H-1/4)f=0.
Half-line Hardy in upper half plane gives lambda_D>1/4 on bounded U: integral |grad f|² dxdy >= integral |f|² dxdy/(4y²); equality requires f proportional to sqrt(y) along vertical lines, incompatible with nonzero compactly supported H_0^1. First eigenvalue attained. Positive conserved eta-energy and log frequencies sqrt(lambda_j-1/4). At fixed comoving point s/t is constant, so exact t^-1/2 amplitude times log harmonics (superpositions can have nodes). This confirms U12's known PDE result for arbitrary bounded shapes. Lab field energy not generally conserved for prescribed moving wall. In d spatial dimensions the rescaling exponent is (d-1)/2.
Additional explicit obstruction: full frequency count WITH multiplicity for bounded U obeys Weyl N(Omega)~Area_H(U) Omega²/(4pi), unlike zeta ordinate count ~Omega log Omega/(2pi). No constant frequency multiplier identifies the entire spectra. Does not exclude a physically selected subset, noncompact scattering geometry, or broader hypothesis. Standard Weyl law reference https://link.springer.com/article/10.1007/s13373-016-0089-y . No literature novelty claimed. Single-mode spiral radius multiplier exp(-pi/Omega) per turn is not universal or golden.

## Reciprocal rectangle Galerkin model (independent derivation)
Normalized reference basis F_j in 2D, psi=R^-1 sum q_j F_j(x/R). D_ij=<F_i,(y dot grad+1)F_j>, G_ij=<(y dot grad+1)F_i,(y dot grad+1)F_j>, B=G-D^T D>=0, Lambda reference positive Dirichlet Laplacian. D^T=-D. Lagrangian with constant generalized inertia M and constrained shape:
    L=M V²/2 + qdot²/2 - (V/R) qdot^T Dq + (V/R)² q^T Gq/2 - c² q^T Lambda q/(2R²).
Positive conserved total energy E=M V²/2+(|qdot-(V/R)Dq|²+(V/R)² q^T Bq+c² q^T Lambda q/R²)/2. This is exact for finite Galerkin variational dynamics, not a relativistic material wall model. Set tau=log(R/R0), u=q/sqrt(R), w=u', z=w+u/2, a=z-Du, b=V'/V, prime in tau:
    w'=g-ba, g=2D w+G u+(I/4-c² Lambda/V²)u.
    J=u^T G u-z^T Du,
    J'_0=2w^T G u-(g+w/2)^T Du-z^T D w,
    b=(c² u^T Lambda u/V²-J'_0)/(MR+u^T B u).
Wall momentum M V+VJ/R, partial L/partial R=(-V² J+c²u^T Lambda u)/R²; substitute J'=J'_0+b a^T Du and J+a^T Du=u^T B u. No monotonicity or general global asymptotics claim for this finite truncation. V>0, subluminal expansion checked numerically. At constant V, K=c² Lambda/V²-G-I/4 and u''-2Du'+Ku=0. Identity ||(y dot grad+1)f||²=||y dot grad f||²-||f||² implies G<=rmax² Lambda-I. Thus K>0 subluminally, conserved positive log quadratic energy, all finite generator eigenvalues nonzero imaginary. No proof of Galerkin convergence or reciprocal asymptotics for all preparations.

## Local execution
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 36 spectra (3 aspects, 3 speeds, 4 cutoffs), 8 reciprocal integrations including resolution/tolerance refinement, 3 prescribed power controls, 5 random physical geometry/speed controls. No random matrix substitution or fitted constants. Spectrum N=8 per axis, square V=.5: 8.675798,13.692071,13.692071,17.247924,19.346987; N=4: 8.685247,13.718576,13.718576,17.296839,19.615380. Aspect .8 N=8: 9.869794,14.483228,16.607776,19.640709,19.959204; aspect 1.3: 7.684104,11.091518,13.064492,15.203405,15.236657. Square first frequency at V=.2 is 22.131709; at .8 is 5.207290. Degeneracy splits by shape, not arithmetic.

Reciprocal M=20, V0=.25, initial q11=.12, qdot11=.04, all others zero, tau_max=8:
|N/axis|V from total energy|V_final|relative energy drift max|late higher-mode u² fraction|late binned RMS slope|
|---|---:|---:|---:|---:|---:|
|1|.277288212|.277279692|1.68e-9|0|-.49078|
|3|.277288212|.277279472|6.10e-11|.00126686|-.50902|
|5|.277288212|.277279473|3.69e-12|.00130263|-.51102|
|7|.277288212|.277279468|1.71e-12|.00130725|-.51151|
|5 refined|.277288212|.277279473|2.02e-13|.00130263|-.51102|
|5 uncoupled|.277114111|.277105745|9.22e-9|0|-.46621|
|5 aspect 1.3|.272006322|.271999398|3.02e-12|.00191749|-.48400|
|5 V0=.6|.612248477|.612244272|2.96e-12|.00795358|-.56740|

N=5/7 first asymptotic generator frequencies 15.908576/15.907646; uncoupled 16.024885. Mode fraction is reference-basis amplitude, NOT energy or irreversible transfer; finite-window slope has phase modulation. N=7 late relative log quadratic energy variation .000342129. No claim of full continuum reciprocal convergence.
Prescribed R=(1+V0 t/a)^a, V0=.18, N=3, tau horizon 5, median zero-crossing angular frequencies early (.5,1.5) and late (3.5,4.5): a=.7:38.82146 ->139.86917 (ratio 3.60288); a=1:24.61173 ->24.61081 (ratio .999963); a=1.3:19.85087 ->9.88767 (ratio .498097). Superlinear control only subluminal in finite run. Work externally exchanged in controls. Random rectangle aspect/speed controls seed 20261202, N=6, first two frequency ratios 1.568915,1.459667,1.564412,1.433084,1.544374.

## Reproduction
Same executed numerical operations and seed, formatting compressed and one dead overwritten intermediate removed. Run with Python/NumPy/SciPy.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from numpy.polynomial.legendre import leggauss
def matrices(N,aspect=1.):
 x,wt=leggauss(max(100,8*N));x=x/2;wt=wt/2
 n=np.arange(1,N+1);f=np.sqrt(2)*np.sin(np.pi*(x[:,None]+.5)*n)
 df=np.sqrt(2)*np.pi*n*np.cos(np.pi*(x[:,None]+.5)*n);g=x[:,None]*df+.5*f
 D=f.T@(wt[:,None]*g);G=g.T@(wt[:,None]*g)
 assert np.max(abs(D+D.T))<1e-11
 D=(D-D.T)/2;I=np.eye(N);A=np.kron(D,I)+np.kron(I,D)
 C=np.kron(G,I)+np.kron(I,G)-2*np.kron(D,D)
 L=(np.pi**2*(n[:,None]**2+(n[None,:]/aspect)**2)).ravel();B=C-A.T@A
 assert np.linalg.eigvalsh(B)[0]>-1e-9
 assert np.linalg.eigvalsh(np.diag((1+aspect**2)/4*L-.75)-C)[0]>-1e-9
 return A,C,B,L
def spec(A,C,L,V):
 k=np.diag(L/V**2-.25)-C;m=len(L)
 ev=eigvals(np.block([[np.zeros((m,m)),np.eye(m)],[-k,2*A]]))
 assert max(abs(ev.real))<1e-8
 return np.sort(ev.imag[ev.imag>0])
def run(N,aspect=1.,v0=.25,rtol=2e-9,uncoupled=False,T=8.):
 D,G,B,L=matrices(N,aspect);m=len(L);M=20.
 if uncoupled:D*=0;G*=0;B*=0
 u0=np.zeros(m);z0=np.zeros(m);u0[0]=.12;z0[0]=.04/v0;w0=z0-u0/2
 def terms(u,w,V):
  z=w+u/2;a=z-D@u;F=a@a+u@B@u;g=2*D@w+G@u+(.25-L/V**2)*u
  return z,a,F,g
 def energy(u,w,V,R):
  z,a,F,g=terms(u,w,V);return M*V*V/2+(V*V*F+u@(L*u))/(2*R)
 E0=energy(u0,w0,v0,1.)
 def rhs(tau,y):
  V=y[0];u=y[1:m+1];w=y[m+1:];R=np.exp(tau);z,a,F,g=terms(u,w,V)
  Jdot0=2*w@G@u-(g+w/2)@D@u-z@D@w
  b=(u@(L*u)/V**2-Jdot0)/(M*R+u@B@u)
  return np.r_[V*b,w,g-b*a]
 ts=np.linspace(0,T,3001);s=solve_ivp(rhs,(0,T),np.r_[v0,u0,w0],t_eval=ts,method='DOP853',rtol=rtol,atol=rtol*.02)
 assert s.success
 V=s.y[0];u=s.y[1:m+1];w=s.y[m+1:];R=np.exp(ts)
 E=np.array([energy(u[:,j],w[:,j],V[j],R[j]) for j in range(len(ts))]);err=max(abs(E/E0-1));assert err<1e-6
 vf=np.sqrt(2*E0/M);assert max(V)*np.sqrt(1+aspect**2)/2<1
 K=np.diag(L/V[-1]**2-.25)-G;late=ts>=(T-2);Q=np.sum(w[:,late]**2+u[:,late]*(K@u[:,late]),axis=0)
 bins=np.arange(T-2,T+.001,.25);xc=[];yc=[]
 for a,b in zip(bins[:-1],bins[1:]):
  mask=(ts>=a)&(ts<b);xc.append(ts[mask].mean());yc.append(.5*np.log(np.mean(np.sum(u[:,mask]**2,axis=0)/R[mask])))
 slope=np.polyfit(xc,yc,1)[0];transfer=np.sum(u[1:,late]**2)/np.sum(u[:,late]**2)
 print('run',N,aspect,v0,uncoupled,'vf',vf,'Vlast',V[-1],'energy_err',err,'Qlate_rel',np.ptp(Q)/np.mean(Q),'envelope_slope',slope,'converted_u2',transfer,'freqs',spec(D,G,L,vf)[:5],flush=True)
def prescribed(a,N=3,V0=.18,T=5.):
 D,G,B,L=matrices(N);m=len(L);b=(a-1)/a
 u0=np.zeros(m);w0=np.zeros(m);u0[0]=.12;w0[0]=.04/V0-u0[0]/2
 def rhs(t,y):
  u,w=y[:m],y[m:];V=V0*np.exp(b*t);z=w+u/2
  return np.r_[w,2*D@w+G@u+(.25-L/V**2)*u-b*(z-D@u)]
 t=np.linspace(0,T,12001);s=solve_ivp(rhs,(0,T),np.r_[u0,w0],t_eval=t,rtol=2e-9,atol=1e-11,method='DOP853');assert s.success
 assert V0*np.exp(max(0,b*T))/np.sqrt(2)<1
 q=s.y[0];idx=np.flatnonzero(q[1:]*q[:-1]<0);cross=t[idx]-q[idx]*(t[idx+1]-t[idx])/(q[idx+1]-q[idx]);mid=(cross[:-1]+cross[1:])/2;freq=np.pi/np.diff(cross)
 early=np.median(freq[(mid>.5)&(mid<1.5)]);late=np.median(freq[(mid>T-1.5)&(mid<T-.5)])
 print('prescribed',a,early,late,late/early,flush=True)
if __name__=='__main__':
 for h in [1.,.8,1.3]:
  for V in [.2,.5,.8]:
   for N in [2,4,6,8]:
    D,G,B,L=matrices(N,h);print('spectrum',h,V,N,spec(D,G,L,V)[:5],flush=True)
 for N in [1,3,5,7]:run(N)
 run(5,rtol=2e-11);run(5,uncoupled=True);run(5,aspect=1.3);run(5,v0=.6)
 for a in [.7,1.,1.3]:prescribed(a)
 rng=np.random.default_rng(20261202)
 for j in range(5):
  h=rng.uniform(.75,1.35);V=rng.uniform(.2,.8);D,G,B,L=matrices(6,h);f=spec(D,G,L,V);print('random',h,V,f[:3],f[1]/f[0],flush=True)
~~~

## Manager handoff
P1 OPEN; no routine notification. U12 circular result independently confirmed at the equation level, now extended to rectangles and full-spectrum mode-count obstruction. This does not establish new physical law, prime statistics or RH. Finite scalar model results only; no CI or experiment on apparatus. The existing U12 next step (conformally scale-invariant phi^6 interaction, compare zero-interaction and nonconformal powers) takes priority; retrieve most recent lane note first, including possible U13 already present, to avoid duplication. If complete, examine physically independent open expanding horn port only after checking Scattering lane. No change to prior notes.
