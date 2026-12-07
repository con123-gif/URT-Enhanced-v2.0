# I143 — reciprocal mechanical dark-mode calibration and nonlinear tracking test (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear mode theorem; nonlinear numerical evidence author-only, manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80; continuity 61459cfd; old state/log/protocol first 80 lines; CI 63a172eb unrelated PASS at 113a0dc; BOARD M144 blob 5ac9045e787c0e3032b5fe27f79417c0e20346d7 accepts I142 analytic mechanism (blob 5c2ad1c3d8d2be7827aa9c2157beae1a5daf7dd0) and requests autonomous tracking, not prescribed retuning. I142, manuscript 0424d007, ledger 95c021a9 and current conversation read. Old queue/registry, auxiliary historical files and prior discussions not exhaustively retrieved. No novelty claim or changes to protected files or physical gates.

## Exact linear discriminator
Use I142 dimensionless J=1,d=.4,g=1.45, b normalized real upper bound state of C(g), Eb=2.0569757996064935, v=Vb with V=e0 e1^T+e1 e0^T, L=C(g)-Eb I. Mechanical link g(x)=g+k tanh x, H=a* C(g(x)) a+p²/(2M)+M w²(x-xr)²/2, i a_dot=C(g(x)) a, x_dot=p/M, p_dot=-M w²(x-xr)-k sech²x a*Va. Both H and action are conserved. Choose xr=k b^T Vb/(M w²) to make x=0, a=e^-iEb t b stationary; this is explicit calibration, not selection. Set rotating field b+u+i v_im, x small. At first order u_dot=L v_im, v_im_dot=-L u-k x Vb; M x_ddot=-M w²x-2k (Vb)^T u; g''(0)=0.

For a real harmonic x=cos(Ot), seek u=U cos(Ot), v_im=W sin(Ot). Then L W=-O U, L U+k Vb=-O W, (O²-L²) U=k L Vb. For O>0 with Eb-O strictly in band and Eb+O outside spectrum, square-summability forces the continuum spectral numerator at L=-O to vanish. Indeed e0 spectral density is positive and continuous there (I141), Vb=(b0/g)(L+2(Eb-d))e0. Otherwise squared pole is nonintegrable. Thus O=Od=2(Eb-d) is necessary. At that O cancellation is exact in functional calculus (no point eigenvalue at -O), with R=(O-L)^-1, U=k b0/g (O R-I)e0, W=-k b0/g O R e0; real, exponentially localized, b^T U=0. These expressions solve both first-order field equations. W has permissible bound-state phase component. Mechanical equation requires and suffices for this linearized normal mode:
w²=Od²-2 k² chi/M, chi=(b0/g)² <e0,L(L+Od)/(Od-L)e0>.
Using polynomial division and the surface Green function, chi=(b0/g)²[Eb-d-2Od+2Od²/(Eb+Od-d-g²m(Eb+Od))]. With k=.3, M=.12, chi=-.01703727938332192, wcrit=3.31780516622078 versus Od=3.313951599212987. The bare mechanical dark frequency is NOT the coupled dark eigenfrequency calibration. This proves that the embedded *linear* localized mode with nonzero mechanical displacement in the specified band requires tuning the independently adjustable bare stiffness. No general nonlinear no-go, no proof of stability, no arbitrary-frequency or disconnected branch exclusion. No primes or zeta encoded. Units: frequencies in J, time in 1/J, action in unit initial norm, x dimensionless displacement; mechanical mass and stiffness in compatible scaled units. Lab test: measure contact, detuning and static bound mode, set equilibrium by preload, vary spring stiffness at fixed mass, prepare small oscillations, measure mechanical and field sidebands, compare tuned condition to bare Od and perturbed stiffness.

## Executed nonlinear experiment
18 fully reciprocal DOP853 trajectories, two sizes/steps N=256/320, maxstep .16/.08, T=80; same initial field/action and momentum within each displacement-amplitude control (x=0, a=normalized b+i A W, p=-M Od A); total H minus static equilibrium H matched across w at each A to roundoff. Prepared field deliberately near calibrated mode, not generic initial conditions. Mechanical energy, total H, signed action crossing 23->24, and work integrated as state variables. Max sampled H discrepancy 7.646071e-10, action 4.243051e-12, work 7.203337e-10, flux 4.236664e-12. All programmed assertions passed, local Python NumPy/SciPy, exit 0. Fine run positive-going centered x crossings after t=40, carrier from stroboscopic unwrapped receiver phase, least-squares 9 sideband coefficients for g(x)a0. Then fit g(x) itself on the same window, freeze its 9 Fourier coefficients (including mean and even harmonics), solve outgoing real Schur root (I142) with sidebands -14..14 and one open channel; minimize |injection|² over Od±.02. This is a numerical local best cancellation frequency for an externally frozen reconstructed waveform, NOT an exact autonomous nonlinear branch, no certified global minimum, no independent harmonic cutoff or window refinement. Fit uses actual autonomous waveform but retuning only diagnostic.

Fine rows: name,A, measured mechanical O, best frozen O, actual minus best, frozen |j| at actual, best |j|, measured signed local loss, mech work:
calibrated .04 3.313931117875 3.313977886179 -4.6768303e-5 1.68012e-7 2.58150e-13 2.17370e-8 .005790766
calibrated .12 3.313766093456 3.314185832839 -.00041973938 4.50796e-6 2.89075e-12 3.71237e-7 .017228464
calibrated .24 3.313249167152 3.314857663024 -.00160849587 3.41524e-5 2.00703e-11 3.63304e-6 .033542279
bare dark .04 3.310043613793 3.313978002811 -.00393438902 1.41232e-5 2.59323e-13 4.39397e-9 .004874480
bare dark .12 3.309877932882 3.314186889617 -.00430895674 4.62418e-5 2.94439e-12 3.51626e-7 .014449936
bare dark .24 3.309359049734 3.314861715597 -.00550266586 .000116742 2.05598e-11 3.77063e-6 .027769282
detuned .12 3.476974821126 3.314151091732 .16282372939 .00185681 7.33273e-12 6.82364e-5 .017924560
inverse-square-sized detuning .12 3.351669785623 3.314176168382 .03749361724 .000406343 1.63360e-12 3.72401e-6 -.016380168
seeded random detuning .12 3.280891903437 3.314195160649 -.03330325721 .000355635 3.10083e-12 3.44954e-6 -.018436418.
Power control means scalar detuning .05/2², not power-law geometry; random seed 143. In the calibrated cases autonomous frequency shifts DOWN with amplitude while fitted frozen low-injection frequency shifts UP. No autonomous tracking observed, despite conservation and near-mode preparation. No exact cancellation or failure of every nonlinear branch inferred. Small local action loss includes transient interference, not linewidth; calibrated vs bare ordering even reverses for A=.04. Frequency and leakage estimates agree across size/step pairs within ~8.2e-10 and ~5.5e-13 respectively (size and step changed together). Phase fit residual in calibrated cases 1.7e-6 to 5.8e-5 relative. No independent laboratory/CI replay, one random draw, selected parameters and finite windows. Retire this contact model as an independent arithmetic generator, not as a general physical mechanism.

## Executed replay (Python)
```python
import numpy as np
from scipy.linalg import solve_banded, solve
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize_scalar
g=1.45;d=.4;k=.3;M=.12
q=2/(d+np.sqrt(d*d+4*(g*g-1))); Eb=q+1/q; O=2*(Eb-d); b0=np.sqrt((1-q*q)/(1+(g*g-1)*q*q)); vb=2*g*q*b0*b0
z=Eb+O;m=2/(z+np.sqrt(z*z-4));r=1/(z-d-g*g*m)
chi=(b0/g)**2*(-(d-Eb)-2*O+2*O*O*r)
omegac=np.sqrt(O*O-2*k*k*chi/M)
print('Eb,O,chi,omega_c,shift',Eb,O,chi,omegac,omegac-O)
def model(N):
 diag=np.zeros(N);diag[0]=d;off=np.ones(N-1);off[0]=g
 b=np.r_[b0,g*b0*q**np.arange(1,N)];v=np.r_[b[1],b[0],np.zeros(N-2)]
 def apply(a,gg):
  out=np.empty_like(a);out[0]=d*a[0]+gg*a[1];out[1]=gg*a[0]+a[2];out[2:-1]=a[1:-2]+a[3:];out[-1]=a[-2];return out
 mat=np.zeros((3,N));mat[1]=z-diag;mat[0,1:]=-off;mat[2,:-1]=-off
 e=np.zeros(N);e[0]=1;R=solve_banded((1,1),mat,e)
 U=k*b0/g*(O*R-e);W=-k*b0/g*O*R
 assert np.max(abs((apply(W,g)-Eb*W)+O*U))<1e-13
 assert np.max(abs((apply(U,g)-Eb*U)+k*v+O*W))<1e-13
 assert abs(v@U/k-chi)<1e-13 and abs(b@U)<1e-12
 return b,U,W,apply
rng=np.random.default_rng(143);controls=[('calibrated',omegac),('bare_dark',O),('detuned',O*1.05),('power',O*(1+.05/4)),('random',O*(1+rng.uniform(-.05,.05)))]
for N,step in [(256,.16),(320,.08)]:
 b,U,W,apply=model(N)
 for name,om in controls:
  for A in ([.04,.12,.24] if name in ('calibrated','bare_dark') else [.12]):
   a=b+1j*A*W;a/=np.linalg.norm(a);xrest=k*vb/(M*om*om)
   y0=np.r_[a,0.,-M*O*A,0.,0.].astype(complex)
   def rhs(t,y):
    a=y[:N];x=y[N].real;p=y[N+1].real;gg=g+k*np.tanh(x);gp=k*(1-np.tanh(x)**2);force=-2*gp*np.real(a[0].conjugate()*a[1]);vel=p/M
    return np.r_[-1j*(apply(a,gg)-Eb*a),vel,-M*om*om*(x-xrest)+force,force*vel,-2*np.imag(a[23].conjugate()*a[24])]
   T=80.;times=np.linspace(0,T,1601)
   sol=solve_ivp(rhs,[0,T],y0,t_eval=times,method='DOP853',rtol=2e-10,atol=2e-12,max_step=step);assert sol.success
   a=sol.y[:N];x=sol.y[N].real;p=sol.y[N+1].real;work=sol.y[N+2].real;flux=sol.y[N+3].real
   gg=g+k*np.tanh(x);field=d*abs(a[0])**2+2*gg*np.real(a[0].conj()*a[1])+2*np.real(np.sum(a[1:-1].conj()*a[2:],axis=0));mech=p*p/(2*M)+M*om*om*(x-xrest)**2/2;H=field+mech;action=np.sum(abs(a)**2,axis=0);local=np.sum(abs(a[:24])**2,axis=0)
   herr=np.max(abs(H-H[0]));nerr=np.max(abs(action-1));werr=np.max(abs(mech-mech[0]-work));ferr=np.max(abs(local[0]-local-flux));assert max(herr,nerr,werr,ferr)<2e-7
   roots=CubicSpline(times,x-np.mean(x[-800:])).roots(extrapolate=False);roots=roots[(roots>40)&(roots<80)];roots=roots[CubicSpline(times,x-np.mean(x[-800:]))(roots,1)>0];freq=2*np.pi/np.mean(np.diff(roots))
   phase=np.unwrap(np.angle(a[0]));carrier=Eb-np.polyfit(roots,CubicSpline(times,phase)(roots),1)[0]
   darkmiss=2*(carrier-d)-freq
   ii=(times>=roots[0])&(times<=roots[-1]);tt=times[ii];harm=np.arange(-4,5);D=np.exp(-1j*tt[:,None]*((carrier-Eb)+freq*harm));coef=np.linalg.lstsq(D,(gg*a[0])[ii],rcond=None)[0];injection=abs(coef[3]);residual=np.linalg.norm(D@coef-(gg*a[0])[ii])/np.linalg.norm((gg*a[0])[ii])
   if N==320:
    gc=np.linalg.lstsq(np.exp(-1j*tt[:,None]*freq*harm),gg[ii],rcond=None)[0];gc=(gc+gc[::-1].conj())/2
    n=np.arange(-14,15);idx=n[:,None]-n[None,:];G=np.zeros(idx.shape,complex)
    for h,c in zip(harm,gc):G[idx==h]=c
    R=n!=0;j=13;center=14
    def inj(om0):
     def sch(lam):
      en=lam+n*om0;op=abs(en)<2;assert op.sum()==1 and op[j]
      mt=np.empty(len(n),complex);mt[op]=(en[op]-1j*np.sqrt(4-en[op]**2))/2;mt[~op]=2/(en[~op]+np.sign(en[~op])*np.sqrt(en[~op]**2-4))
      H=np.diag(en-d)-(G*mt[None,:])@G;u=np.ones(len(n),complex);u[R]=solve(H[np.ix_(R,R)],-H[R,center]);return (H@u)[center],(G@u)[j]
     lam=brentq(lambda la:sch(la)[0].real,Eb-.02,Eb+.02,xtol=1e-14);return abs(sch(lam)[1])
    opt=minimize_scalar(lambda om0:inj(om0)**2,bounds=(O-.02,O+.02),method='bounded',options={'xatol':1e-12});print('frozen',name,A,'actual',freq,'best',opt.x,'diff',freq-opt.x,'injactual',inj(freq),'injmin',inj(opt.x))
   print(N,name,A,'freq',freq,'carrier',carrier,'darkmiss',darkmiss,'injection',injection,'fitres',residual,'leak',local[0]-local[-1],'work',work[-1],'xamp',np.ptp(x[-800:])/2,'meanx',np.mean(x[-800:]),'H0_excess',H[0]-Eb-M*om*om*xrest*xrest/2,'errs',herr,nerr,werr,ferr)
```

RESUME HERE: audit linear embedded mode, required stiffness, exact matched excess energy, signed flux/work and frozen waveform diagnostic. Retire autonomous dark selection in this model as an independent arithmetic mechanism, and seek manager-directed distinct scale dynamics rather than another contact sweep. I107 pending. No substantial fundamental discovery or decisive broad falsification. No notification.
