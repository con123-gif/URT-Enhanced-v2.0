# PA55 — sharp dynamical charge/momentum phase-slip bound, and auxiliary recovery
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped free-ring theorem; no fundamental or arithmetic discovery. Manager handoff below; no board edit.

Preflight: AGENTS 8db0201d, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd, BOARD M55 f81f1154, PA54 5085e7a9. Separate Cathedral CI 7ca3a901 PASS at 01:42:17 UTC run 47240863550; not certification of this project. Directory listing recovered AS56_SPECTATOR_REMOVED_APERTURE_ENERGY.md d4fbfdfd and SC54_nonradial_angular_momentum_aperture.md c94f334e. I54 and C60 standalone receipts not located in listing; full historical recovery incomplete. PA54 addressed sign, M55 charge barrier and free P=0 static infimum; this note independently derives general P dynamical sharpness, not another manager matched-charge sweep.

## M55 audit ACCEPT within scope
Use periodic complex displacement z on length L, v=z_t, positive potential U=kappa/(2m)(|z|²-1)^m (even m), E=integral (|v|²+|z_x|²)/2+U, Q=integral Im(conj(z)v), P=integral Re(conj(v)z_x). Momentum convention matches M54 (may be negative of physical translation convention); the bound is even in P. At a spatial zero, cut ring and gauge away mean spatial current J/I, where I=integral |z|², J=integral Im(conj(z)z_x), D=integral |z_x|². Dirichlet gauge needs no periodic phase condition, and D-J²/I>=k² I, k=pi/L. Completing the square in v-u z_x gives E-uP >= (J-uQ)²/(2I)+(1-u²)(Q²/I+k² I)/2 + integral U for |u|<1. Maximize uP+(1-u²)A, A=k|Q|, to obtain B=A+P²/(4A) for A>0 and |P|<=2A, else |P|. At I=0 both charges vanish. The equality endpoint u=+/-1 is by continuity; not a coercive completion at that endpoint. The P=0 Jensen refinement and nonzero-degree obstruction sound: each real component of a nonzero-degree loop has a zero, and one may separately cut each at its zero. The quoted constrained velocity is correct by its Gram determinant ID-J²>0. The P=0 winding construction is valid as an H1 infimum and not an exact smooth minimizing configuration. No sufficiency for generic initial data. Dimensionful E>=c k_phys|Q_phys| at P=0; replace dimensionless P in energy bound by c times canonical physical momentum. No arithmetic constant.

## New scoped result: B is the exact infimum of energies of *actual transverse slips* at fixed Q,P in the free ring
For kappa=0, the lower bound is M55. To attain its infimum, first construct zero-containing periodic H1 data on [0,L], z*=C sin(kx) exp(i a x), C=sqrt(2I/L), a=J/I. Endpoints zero make the field periodic in H1, despite derivative mismatch. Then D=k²I+J²/I. For Q!=0 and |P|<=2A set I=|Q|/k, u=P/(2A), J=uQ, v*=u z_x*+i (Q-uJ) z*/I. Direct integration yields Q as specified, P=uD+(Q-uJ)J/I=2uA, E=B. In outer regime |P|>=2A, P!=0, let u=sign(P), J=uQ, I=(|P|+sqrt(P²-4k²Q²))/(2k²)>0, v*=u z_x*. Then D=|P|, Q=uJ, P=uD, E=|P|. Both constructions have |a|<=k and Gram determinant ID-J²=k²I²>0. Boundary overlap is consistent. Q=P=0 handled by scaling a fixed smooth transverse-slip preparation with both charges zero, e.g. z=exp(2ikx)-1, v=i eta z_x; Q=P=0 and energy scales quadratically with overall amplitude.

Smooth the field in an arbitrarily narrow seam [0,eps]. Write z*= (C/(2i))(exp(2ikx)-1) exp(i(a-k)x). Choose smooth cutoff chi=1 at 0 and 0 at eps, flat at endpoints. Replace the last phase by (a-k)x+b chi(x), where b=(a-k)L modulo 2pi. This ensures matching phases and derivatives at the seam; the field is smooth periodic with exactly one zero at x=0 and z_x(0)!=0. The correction has H1 norm tending to zero: the displacement is O(eps) on the seam, derivative uniformly O(1) there because sin(kx)=O(eps) while chi'=O(1/eps). Set z_eps to the smoothed field, I_eps,D_eps,J_eps its integrals. Choose real c,d solving J_eps c+I_eps d=Q, D_eps c+J_eps d=P and set
v_eps=c z_x + i d z + i eta z_x, eta>0 tending to zero. The last term is orthogonal in the real L² pairing to both z_x and i z, since Re(conj(i z_x)z_x)=0 and integral Re(conj(z)z_x)=0. Hence Q,P are matched exactly, and c,d converge to the coefficients of v*. At the zero, Im(conj(z_x) v_eps)=eta |z_x|²>0. By inverse function theorem applied to (x,t)->(Re z,Im z), this is an isolated transverse spacetime zero; compactness and absence of other spatial zeros at t=0 rule out other zeros for sufficiently short time. The winding changes by -1, as in PA54. Starting at a negative time gives an autonomous smooth preparation with nonzero modulus everywhere that subsequently slips. The energy tends to B. Replacing eta by -eta reverses the local slip orientation without changing charges or energy (orthogonality); this does not imply the same initial degree. All free evolutions are global.

At outer branch equality E=|P|, smooth data obey v=sign(P) z_x everywhere by the square identity; their free solution is a rigid traveling profile, and no isolated transverse slips occur. Thus the exact infimum is not a sufficient condition or an attained dynamical threshold in this regime. At positive kappa the universal lower bound remains necessary but the free sharpness is not asserted; for any given positive energy excess tolerance, the same smooth construction with sufficiently small positive kappa retains an isolated local slip by local existence and adds only O(kappa) to initial E. This is not a uniform-in-kappa or long-time persistence claim. The zero-charge/momentum scaling uses the free theory only.

Physical prediction: at calibrated fixed charge Q and canonical P, one can prepare slip events arbitrarily close above the free bound, including high momentum where the exact equality profile merely translates. Measuring the local transverse Jacobian distinguishes actual topological change from a translating node. No prime, zeta, or logarithmic clock is encoded; the threshold depends on charge, momentum and circumference, not arithmetic. Preparations deliberately tuned to exhibit sharpness, not spontaneously selected. No laboratory test.

## Executed distinct free-wave numerical check
40 initial-data preparations, 32 baseline cases (8 signed charge/momentum pairs, four seam widths), eight seeded phase perturbations (four power-law and four random). Each evolved to both signs of a short time by free Fourier solution, using 32768 nodes and analytic initial derivative. All assertions passed, 80 endpoint evaluations. For Q=2, P=0, energy excess at widths .2,.1,.05,.025 was .127244446,.063427187,.031658895,.015814982; P=1 excess .028705482,.014158557,.007032716,.003504967; P=2 excess .008,.004,.002,.001; P=3 excess .023765620,.009020592,.003765617,.001692752. Signed controls passed. Maximum absolute invariant discrepancy 1.833035945253414e-10, minimum sampled endpoint modulus 6.679525089627881e-6. All endpoint degree differences -1. Numeric seam uses C2 quintic instead of C-infinity cutoff, sufficient for local C1 map; theorem uses smooth cutoff. Finite grid and time endpoints not a rigorous event localization or convergence enclosure. Exact theorem establishes the local slip. No nonlinear simulation, independent CI or laboratory validation. The selected widths, charges, and perturbations are controls, not fitted parameters.

Exact locally executed Python (OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
L=2*np.pi;k=.5
rng=np.random.default_rng(551204)
def barrier(Q,P):
 A=k*abs(Q)
 return A+P*P/(4*A) if A>0 and abs(P)<=2*A else abs(P)
def state(Q,P,eps,N,profile=None):
 A=k*abs(Q)
 if A>0 and abs(P)<=2*A:
  I=abs(Q)/k;u=P/(2*A);J=u*Q
 elif abs(P)>0:
  u=np.sign(P);J=u*Q;I=(abs(P)+np.sqrt(max(0,P*P-4*k*k*Q*Q)))/(2*k*k)
 else: raise ValueError('zero case handled by scaling')
 a=J/I;C=np.sqrt(2*I/L);x=L*np.arange(N)/N;dx=L/N
 s=np.minimum(x/eps,1);chi=1-10*s**3+15*s**4-6*s**5;chix=(-30*s**2+60*s**3-30*s**4)/eps
 b=(a-k)*L;b=np.angle(np.exp(1j*b))
 phase=a*x+b*chi;phix=a+b*chix
 if profile is not None:
  for n,c,d in profile:
   phase+=eps*(c*np.cos(n*x)+d*np.sin(n*x));phix+=eps*n*(-c*np.sin(n*x)+d*np.cos(n*x))
 z=C*np.sin(k*x)*np.exp(1j*phase);zx=C*np.exp(1j*phase)*(k*np.cos(k*x)+1j*phix*np.sin(k*x))
 I=dx*np.sum(abs(z)**2);D=dx*np.sum(abs(zx)**2);J=dx*np.sum(np.imag(z.conj()*zx));c,d=np.linalg.solve([[J,I],[D,J]],[Q,P]);eta=np.sqrt(eps)*.2
 v=c*zx+1j*d*z+1j*eta*zx
 def cons(z,v,zx):return dx*np.array([np.sum((abs(v)**2+abs(zx)**2)/2),np.sum(np.imag(z.conj()*v)),np.sum(np.real(v.conj()*zx))])
 inv=cons(z,v,zx);jac=np.imag(zx[0].conj()*v[0]);assert jac>0
 f=np.fft.fftfreq(N,1/N);Z=np.fft.fft(z);V=np.fft.fft(v);tt=eps*.015
 def evol(t):
  S=t*np.sinc(f*t/np.pi);co=np.cos(f*t);zt=Z*co+V*S;vt=-Z*f*np.sin(f*t)+V*co
  zz=np.fft.ifft(zt);vv=np.fft.ifft(vt);dd=np.fft.ifft(1j*f*zt)
  w=int(np.rint(np.sum(np.angle(np.roll(zz,-1)*zz.conj()))/(2*np.pi)))
  return w,cons(zz,vv,dd),min(abs(zz))
 lo,hi=evol(-tt),evol(tt);err=max(np.max(abs(lo[1]-inv)),np.max(abs(hi[1]-inv)))
 assert abs(inv[1]-Q)<1e-10 and abs(inv[2]-P)<1e-10
 assert inv[0]>=barrier(Q,P)-1e-10 and err<1e-7
 assert hi[0]-lo[0]==-1,(Q,P,eps,lo[0],hi[0],lo[2],hi[2])
 return inv[0]-barrier(Q,P),err,jac,min(lo[2],hi[2]),lo[0],hi[0]
if __name__=='__main__':
 cases=[(2,0),(2,1),(2,-1),(2,2),(2,3),(2,-3),(-2,1),(0,2)]
 rows=[]
 for Q,P in cases:
  vals=[]
  for eps in [.2,.1,.05,.025]:
   v=state(Q,P,eps,32768);vals.append(v);rows.append(v)
  assert vals[-1][0]<vals[0][0]*.2,(Q,P,vals)
  print(Q,P,'excess',[round(v[0],9) for v in vals],'degree',vals[-1][-2:])
 for j in range(8):
  Q=rng.uniform(-3,3);P=rng.uniform(-4,4);pr=[]
  for n in range(1,9):
   c,d=rng.normal(size=2)*.08/(n**(1.5 if j<4 else 0));pr.append((n,c,d))
  v=state(Q,P,.05,32768,pr);rows.append(v);print('control',j,Q,P,v)
 print('rows',len(rows),'max invariant error',max(v[1] for v in rows),'min measured modulus',min(v[3] for v in rows))
~~~

## Auxiliary scope audits (source recovered, no peer code rerun)
AS56: accept finite-dimensional Hermitian truncated model and exact derivative ledger. C_x and W_x each lower one receiver occupation, and the real quadratic aperture observable preserves total number. Flat F=omega0 N commutes with it, so no receiver redistribution even though aperture energy changes due to other terms. Fourier sum gives F on truncated input by orthogonality, including bosonic occupation factor. Removing q0 before truncation is essential to avoid induced cutoff correlations. The aperture is anchored to particle 2, not a laboratory-fixed receiver; outside energy not necessarily positive or spatially causal after projection. No certification of asymptotic association rate or numerical convergence. Retain AS56 author's proposed lab-fixed continuity experiment.

SC54: accept nonradial conformal equation, positive energy and radial virial sign. For regular origin the radial boundary contribution is -|u_r(0)|²/2; angular and nonlinear boundary terms vanish by regularity (g~r^-2, u=O(r), angular derivatives O(r²)). g'<0 yields the integrated aperture bound. Axial angular momentum flux sign matches its definition; Cauchy yields integral |J_A|²<=8 E²/B_A, not pointwise decay or permanent absence of global angular momentum. Hyperboloidal physical angular momentum uses the same measure after cancelling the radial scale factor and integrating angular derivative of |u|². Conformal energy not Minkowski constant-time energy. Galerkin equivariance J=mQ is a restriction of prepared sector, not dynamically selected m. The fixed rapidity aperture expands in physical radius, so the result is not automatically a bound for every moving aperture. No claim numerical rerun, literature novelty, or confinement exclusion with focusing/gauge interactions.

Manager handoff: M55 accepted and extended to exact free dynamical infimum for every Q,P; equality in the high-momentum branch is chiral translation, not a phase slip. This reinforces retiring the conservative phase-slip family as a standalone arithmetic generator; no new fundamental law. AS56/SC54 source recovery complete for these two files, scoped algebra accepted. I54/C60 full auxiliary receipts still not located. Next distinct audit: check manager's next autonomous recurrence or nonlinear observable, with matched nonarithmetic controls; avoid further phase-slip sweeps. P1/G1 open. Previous research, workflows, queues, gates and schedules unchanged. No routine notification.
