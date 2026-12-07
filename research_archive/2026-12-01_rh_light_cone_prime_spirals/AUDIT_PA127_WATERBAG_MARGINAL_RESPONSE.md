# PA127 — independent M127 audit and density-visible secular response at the stable-side threshold
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped derivation and executed local numerical checks); P1/G1 OPEN.

## Preflight and scope
Read root AGENTS a45bff80, state 91e1c96f (opening), log 4fccb595 (opening), protocol ca67d897 (opening), continuity 61459cfd (opening), manager BOARD blob 33edf684 (M127 tail), AUDIT e667c91f (tail), previous PA126 a5364c6f, CERTIFICATION 70b71074 and OBLIGATIONS 80ed023a (tails and waterbag/Jordan keyword checks). Previous PA126 spin trimer has different constraints; M127 introduced waterbag contour model; certification is assigned smooth distributions, not this marginal response. Earlier full transcripts and all auxiliary records not recovered; no novelty claim. No native gates or CI claim. User explicitly redirects this lane to separate physics project. One new audit file only.

## Audit of M127
ACCEPT analytic claims within smooth pre-overturning graph-contour, periodic neutralized Vlasov-Poisson assumptions. Electron acceleration sign A_x=n-1 follows q_e=-e twice in force and charge. Signed edge coefficients s correctly integrate the sum of positive overlapping waterbags. Continuity gives A_t=-j+mean(j). For K=s dot v^3/6, integrated K_t=mean(Aj), so H conserved; momentum derivative mean(n A)=0. No coercivity of perturbation energy follows. Physical normalization omega_p, ell and energy n0 m (ell omega_p)^2 consistent. For k nonzero and distinct edges, determinant via rank-one identity is product_j(lambda+ikV_j) times [1-sum_j s_j/((ik)(lambda+ikV_j))], extended polynomially at apparent poles. At lambda=-i omega and distinct edges, each denominator pole has nonzero residue; none is a root. Pairing gives manager dispersion and polynomial y^2-Sy+D(D-1). Discriminant 16a^2 b^2+8a^2+1>0, y_+>0, sign y_- equals sign D(D-1). Correct 0<D<1 instability; D=0 corresponds coincident edges and was excluded; D=1 is not covered by distinct imaginary spectrum assertion. At fixed nonzero widths and k, D approaching 1 yields square-root unstable growth. Manager's numerical runs not independently rerun. Instead test a different non-eigenmode physical excitation and the marginal/stable side, as below.

## PA127.1 — a stable eigenfrequency list does not bound a calibrated electric response uniformly
Fix w>0, k>0 integer, vary u=sqrt(w²+D/k²). Use M, s, V from M127. At t=0 apply a sinusoidal velocity shift common to all four contours v_j=V_j+2 epsilon cos(kx), not a prepared eigenvector. Exactly zero density perturbation initially, zero net momentum and unchanged mass, excess total energy epsilon² in normalized units (local shift adds kinetic energy shift²/2; spatial mean shift=0). Linearized +k Fourier initial vector epsilon*1. Set R(t)=s^T exp(Mt)1, so density Fourier coefficient to first order epsilon R, acceleration coefficient epsilon R/(ik). Units: t in omega_p^-1, physical acceleration scale ell omega_p², D=k_phys²(U²-W²)/omega_p². No time rescaling per preparation.

s^T1=0, s^TV=1, s^TV²=0, s^TV³=3u²+w². Hence R(0)=R''(0)=0, R'(0)=-ik, R'''(0)=ik C, C=1+k²(3u²+w²). Cayley-Hamilton gives R''''+S R''+D(D-1)R=0. Put y_± as in M127 and F_y(t)=sin(sqrt(y)t)/sqrt(y), continuously F_0=t, for negative y real sinh form. Then
R(t)=-ik [a F_{y_-}(t)+(1-a) F_{y_+}(t)], a=(y_+-C)/(y_+-y_-).
No arbitrary fitted constants. This is the exact density-visible linear response.

At D=1, y_-=0, y_+=S, C=S+1, a=-1/S:
R(t)=ik t/S-ik(1+1/S) sin(sqrt(S)t)/sqrt(S).
The linear-in-time term is nonzero for every allowed w,k; zero eigenvalue algebraic multiplicity two and geometric multiplicity one (M is invertible diagonal plus rank one; its nullity is at most one, determinant zero). Thus neutral eigenvalues at marginality do not imply bounded response even for a physical velocity kick with no initial field.

Approach D=1 from D>1, fixed w,k. Both eigenfrequencies real and distinct, all linear solutions bounded for each fixed D. But at t*=pi/(2 sqrt(y_-)), y_-~(D-1)/S_c, a->-1/S_c, fast contribution bounded, so
abs(R(t*)) ~ k/[sqrt(S_c)*sqrt(D-1)], S_c=3+4k²w².
Consequently no D-uniform bound on density/electric susceptibility of this conservative stable family. Also sup over t has same leading asymptotic by the triangle upper bound. This is algebraic soft-mode response, not logarithmic recurrence, a zeta mode, or evidence for a universal half-line. Order of limits essential: take epsilon->0 at each fixed D and observation time first, then D->1; finite-amplitude nonlinear response at diverging t* is not proved. Exact nonlinear H conservation does not force positive quadratic perturbation energy or uniform linear response.

Physical discriminator: prepare measured separated streams with fixed independently measured widths, vary separation around k_phys²(U²-W²)=omega_p² and weakly kick both streams by same sinusoidal velocity field. Measure initial zero density, subsequent electric field quadratures and density amplitude; near stable side predict first slow quarter-cycle gain and time as above, at marginal predict secular component plus a bounded fast oscillation. Compare separated unstable side, three widths (fixed, inverse-power-selected, seeded random), two wavelengths, and amplitudes approaching zero. Check conservation, contour crossing, finite velocity spread, ion dynamics and collisions. No laboratory measurement, no smooth-distribution prediction. This complements rather than duplicates the matched-bulk-moment manager experiment.

## Executed local certificate
Python/NumPy/SciPy local container /tmp/pa127.py, exit 0. 330 independent matrix exponential evaluations (3 widths x 2 k x 5 D x 11 times), six nonlinear pseudospectral contour integrations (3 widths x 2 amplitudes) at marginality, 4000 RK4 steps per integration, N=96, dt=.005. D=.9,1,1.01,1.0001,1.000001. Widths .5, 2^-1.5, .2812332838666866 (seed 127). Max relative-or-absolute matrix response discrepancy 2.4317783934450593e-9; max normalized nonlinear density error 6.45097768279111e-7; max sampled invariant drift 1.149566453225125e-15. At D=1+1e-6 six gain/asymptotic ratios range .9990932768296407 to 1.0000036221969124. Example w=.5,k=1: D=1.000001, t*=3141.591770146788, gain 500.0005421703993. At marginal t=20 gain 4.534304274700407. Halving epsilon reduces normalized nonlinear discrepancy roughly fourfold in these tests; no nonlinear convergence theorem asserted. All programmed assertions passed. No independent CI/lab validation, no timestep refinement of nonlinear integration this cycle, width profiles and D values investigator-selected, not broadband power-law/random frequency ensembles. This is conventional two-stream physics; no priority claim.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(127)
widths=[.5,2**(-1.5),rng.uniform(.25,.75)]
maxerr=0.; maxode=0.; maxinv=0.; counts=0; slopes=[]
for w in widths:
 for k in [1,2]:
  for D in [.9,1.,1.01,1.0001,1.000001]:
   u=np.sqrt(w*w+D/k**2);v=np.array([-u-w,-u+w,u-w,u+w]);s=np.array([-1,1,-1,1])/(4*w)
   M=-1j*k*np.diag(v)+np.ones((4,1))*s[None,:]/(1j*k)
   S=2*k*k*(u*u+w*w)+1; C=1+k*k*(3*u*u+w*w)
   yp=(S+np.sqrt(S*S-4*D*(D-1)))/2;ym=D*(D-1)/yp
   A=(yp-C)/(yp-ym);B=1-A
   f=lambda y,t: t if y==0 else np.sin(np.sqrt(y+0j)*t)/np.sqrt(y+0j)
   pred=lambda t:-1j*k*(A*f(ym,t)+B*f(yp,t))
   T=20 if ym<=0 else np.pi/(2*np.sqrt(ym)); ts=np.linspace(0,T,11)
   err=max(abs(s@expm(M*t)@np.ones(4)-pred(t))/max(1,abs(pred(t))) for t in ts);maxerr=max(maxerr,err);counts+=len(ts);assert err<2e-6,(w,k,D,err)
   if D==1:
    assert abs(A+1/S)<1e-12
    assert abs(np.linalg.det(M))<1e-12
    assert np.linalg.matrix_rank(M,tol=1e-10)==3
   if D>1:
    asym=k/np.sqrt(S*(D-1)); gain=abs(pred(T))
    if D==1.000001: slopes.append(gain/asym);assert abs(gain/asym-1)<.015
   print('linear',w,k,D,'t',T,'gain',abs(pred(T)),'error',err)
for w in widths:
 k=1; D=1.;u=np.sqrt(w*w+D);v=np.array([-u-w,-u+w,u-w,u+w]);s=np.array([-1,1,-1,1])/(4*w)
 S=2*(u*u+w*w)+1; A=-1/S; B=1-A
 for amp in [1e-5,5e-6]:
  N=96; x=np.arange(N)*2*np.pi/N;q=np.fft.fftfreq(N,1/N);inv=np.zeros(N,complex);inv[q!=0]=1/(1j*q[q!=0]);keep=abs(q)<=N//3
  def acc(z):return np.fft.ifft(np.fft.fft(s@z)*inv).real
  def rhs(z):
   F=np.fft.fft(z*z/2,axis=1);F[:,~keep]=0
   return -np.fft.ifft(1j*q*F,axis=1).real+acc(z)
  def conserved(z):return np.array([np.mean(s@z),np.mean(s@(z*z/2)),np.mean(s@(z**3/6))+np.mean(acc(z)**2)/2])
  z=v[:,None]+2*amp*np.cos(x);I=conserved(z);err=drift=0.;dt=.005
  assert abs(I[2]-(u*u+w*w/3)/2-amp**2)<1e-12
  for j in range(4001):
   if j%100==0:
    t=j*dt; exact=-1j*(A*t+B*np.sin(np.sqrt(S)*t)/np.sqrt(S));mode=np.fft.fft(s@z)[1]/N/amp
    err=max(err,abs(mode-exact));drift=max(drift,max(abs(conserved(z)-I)));assert np.min(z[1]-z[0])>0 and np.min(z[3]-z[2])>0
   if j==4000:break
   a=rhs(z);b=rhs(z+dt*a/2);c=rhs(z+dt*b/2);d=rhs(z+dt*c);z+=dt*(a+2*b+2*c+d)/6
  assert err<.002 and drift<1e-9,(w,amp,err,drift)
  maxode=max(maxode,err);maxinv=max(maxinv,drift); print('nonlinear',w,amp,err,drift)
print('summary',counts,maxerr,maxode,maxinv,min(slopes),max(slopes))
~~~

Manager handoff / RESUME HERE: M127 scoped analytic results accepted. Distinguish imaginary eigenvalues, semisimple neutral stability, observable spectral weights and uniform susceptibility. Stable-side inverse-square-root amplification can occur without arithmetic or nonconservation. Next seek a physical collective spectral measure robust under perturbation of preparation and independently measured coupling rather than another threshold sweep. No fundamental discovery or broad decisive falsification; no user notification. Preserve existing schedules, old research, board and protected workflows.
