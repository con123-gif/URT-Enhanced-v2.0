# PS119 — full parity-sector aperture impedance and sign-reversible dark-mode torque
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped distributed-transducer model; P1/G1 OPEN. Manager audit requested; no notification-level fundamental discovery. Continuity: AGENTS read, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 994e336c (PASS at unrelated 145c3d3), board 17477847 tail M130, SCATTERING 9a87e999, PS118 at 7bc78c1d59d6b0da79db1b3b7a6fed6b33cddecf read. M130 assigns metric eigenbranch torque. Prior conversation recovery: Dec 1 golden tunnel rotation was not uniquely optimal; Dec 2 P-Z9 already distinguished dark interference from mechanical equilibrium; Dec 5 P-U87 and P-U88 already found nonuniversal torque and thermodynamic selection; PS118 aperture recurrence and PS117 passive mode mixing are inputs. Full old transcripts and raw historical receipts not recovered. This is a specific multimode extension and sign-switch prediction, not a claim to have discovered generic nonuniversal wave torque. User's separate mission supersedes native queue/registration; no changes to old files, board, physical gates, protected workflows or schedules.

## Exact parity reduction including inter-doublet coupling

Use PS118's finite axisymmetric horn R²(dx²+f²dtheta²), dimensionless time ct/R, core squared-frequency eigenvalues lambda_(j,m) of -d²/dx²+j²/f²+(log f)''/2+((log f)')²/4 with radial Dirichlet walls. Receiver radial profile p normalized in transformed radial L², overlaps r_(j,m). Two angular top hats of FIXED width 2pi alpha, centers -theta/2,+theta/2 (theta here the mechanical angular separation), identical scalar leads and contact h. Rotate ports into sum and difference, and angular modes into parity about midpoint. The even and odd sectors decouple exactly for every theta; each contains all radial and angular indices of the corresponding parity, not independently rotated doublets. Odd port coupling g_(j,m)=sqrt(2/pi) r_(j,m) sinc(j alpha) sin(j theta/2), even analog cos, irrelevant row signs removable by port coordinate convention. Odd sector j>=1; even j=0 separately normalized and not used in torque calculation. For a finite truncation, Hamiltonian for either sector (real wave coordinates) is
 H=(||q_t||²+sum lambda_i q_i²)/2 + integral (u_t²+u_x²+u²/4)/2 dx + h u(0)²/2 + u(0) sum g_i(theta) q_i + P_theta²/(2J).
 J>0 is dimensionless mechanical inertia, theta cyclic only if g independent of it. Positive wave/contact form if h>sum g_i²/lambda_i, by completing the square. Fixed or moving theta: q_tt=-Lambda q-g u(0), u_x(0)=h u(0)+g^T q, u_tt=u_xx-u/4, theta_t=P_theta/J, P_theta,t=-u(0) g'(theta)^T q. Direct differentiation cancels boundary work and mechanical work; total energy conserved on finite lead with Dirichlet end, or on infinite lead counting radiated energy. For two identical ports use sum of parity contributions. A full distributed transducer (L² aperture) gives square summable g by Bessel inequality; in an odd compact-resolvent horn the sums below converge normally locally away from core spectrum. No full open-wall PDE matching asserted. The angular j=0 channel is absent from the odd sector.

For fixed theta eliminate the entire core: B(E)=h+sum_i g_i²/(E-lambda_i). Outgoing lead k=sqrt(E-1/4) gives S=(ik+B)/(ik-B), modulus 1 on real E>1/4. In a neighborhood of an isolated target core lambda_0>1/4 put B_bg(E)=B(E)-g_0²/(E-lambda_0). Exact outgoing pole equation
 (E-lambda_0)[ik-B_bg(E)]=g_0².
 At fixed other couplings and lambda_0, let s=g_0²->0. Implicit derivative at s=0:
 E=lambda_0+s/(ik_0-B_bg(lambda_0))+O(s²),
 Gamma_E=-2 Im E=2s k_0/(k_0²+B_bg(lambda_0)²)+O(s²).
 Thus leading decay coefficient never exceeds 2s/k_0, but may be smaller than single-doublet coefficient if background reactance is large. At exact g_0=0 there is an invisible core eigenmode, not an outgoing S pole. The coefficient is local at fixed spectral gap, NOT a uniform large-j theorem: accumulating near-degeneracies can invalidate the expansion. Along Fibonacci/Pell sequences one must separately bound the background and gap; no claim of full high-j asymptotic or exponential relaxation. For a finite isolated level, tuning theta near a node provides a physical small-s limit, with smooth changes in B_bg leaving the first nonzero coefficient unchanged. Full parity-preserving couplings never fill an exact individual zero. Generic symmetry-breaking perturbations can do so.

## Reciprocal torque sign is not determined by darkness

Close the lead with a fixed Dirichlet wall at dimensionless length ell. The actual conservative eigenvalue branch satisfies
 (E-lambda_0)[-k cot(k ell)-B_bg(E,theta)]=g_0(theta)².
 At theta_0=2pi n/j, g_0=0; assume nonzero sinc and radial overlap, no other odd level at lambda_0, sin(k_0 ell) nonzero and D=-k_0 cot(k_0 ell)-B_bg(lambda_0,theta_0) nonzero. Then g_0(theta_0+delta)=a delta+O(delta³) with a=g_0'(theta_0), and by the implicit theorem E(theta_0+delta)=lambda_0+(a²/D)delta²+O(delta³). Here the other couplings can vary arbitrarily smoothly with theta as given by geometry, no approximation of diagonal-only modes. At fixed positive physical classical wave action I (adiabatic single branch, slow mechanics, no branch crossings), mechanical potential is I Omega(theta) with Omega=(c/R)sqrt(E). Linearized torque is -(I c/R) a²/(sqrt(lambda_0)D) delta. This is restoring if D>0 and anti-restoring if D<0. Sign switch at fixed horn and aperture width by changing ell; exact same dark mode at theta_0, positive total wave energy both sides. Near D=0 the single-branch expansion breaks down (degenerate hybridization), not an infinite force. This is a closed-system wave-action prediction, NOT the real part of a complex open pole treated as mechanical potential. No spontaneous selection or dissipative attraction follows. No prime, zeta zero, RH premise or fitted constant used. h=1, width, mechanical separation, ell and test frequencies investigator-selected geometric/experimental controls. Absolute angle is dimensionless, ell physical length R ell; action has energy*time dimensions, I c/R is energy, torque energy per radian. Lab discriminator: prepare isolated odd cavity mode, slowly release small angular displacement, measure initial torque with calibrated action, compare two independently set lead lengths k_0 ell=pi/4 and 3pi/4. Check stability sign against measured impedance. Separately open lead and measure linewidth, avoiding confusion of resonance decay with restoring torque. Compare golden, silver, rational and randomized apertures and hyperbolic/power/random radial geometry. No lab measurements or full autonomous mechanical simulation.

## Executed numerical experiment
Local Python/NumPy/SciPy /tmp/ps119.py, exit 0. 3 radial profiles x 2 resolutions, each 34 angular sectors x 3 radial modes (102 modes per odd parity), 4 aperture controls. 138 complex pole solves in full truncated odd sector, 276 scalar reflection flux checks (even truncation excludes j=0, so not a complete even-sector calculation), 48 closed eigenbranch curvature comparisons (three offsets each, 144 root solves). Max relative width discrepancy vs full-background weak-coupling coefficient 3.87738145879446e-6; max flux defect 4.440892098500626e-16; max relative curvature discrepancy 2.690009589523257e-7. All programmed assertions passed; 24 restoring and 24 anti-restoring curvatures. Cusp fine grid golden at j=7: coefficient a²/D=-.005007741620788415 (pi/4) vs +.006053881261704631 (3pi/4). Power fine golden -.0038735663364296855 / +.004557246638052839; random radial fine golden -.005288267714935661 / +.006438244798472583. Random alpha .4103728878624141. Roots computed in scaled shift t=(E-lambda_0)/g_0² to avoid subtractive loss for tiny coupling. Numerical residual tested in scaled equation, not an independent direct continuum eigenvalue solve. Radial discretization two resolutions but fixed angular/radial truncation; no certified errors or high-j gap bound. One random draw, no population inference. The sign test is exact within model; no novelty claim for generic adiabatic torque, no arithmetic-specific effect. Independent audit requested. No CI execution of this embedded script claimed.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import root, brentq
rng=np.random.default_rng(119)
angles={'golden':(3-np.sqrt(5))/2,'silver':np.sqrt(2)-1,'rational':1/3,'random':rng.uniform(.2,.42)}
a=rng.uniform(-.08,.08,3);b=np.array([.7,1.3,2.1]);ph=rng.uniform(0,2*np.pi,3)
def core(kind,dx,J=34,M=3):
 L=4.;n=round(L/dx);dx=L/n;x=dx*np.arange(1,n)
 if kind=='cusp':f=np.exp(-x);W=.25
 elif kind=='power':f=(1+x)**-2;W=2/(1+x)**2
 else:
  t=x[:,None]*b+ph;f=np.exp(-x+np.sum(a*(np.sin(t)-np.sin(ph)),axis=1));q1=-1+np.sum(a*b*np.cos(t),axis=1);q2=-np.sum(a*b*b*np.sin(t),axis=1);W=q2/2+q1*q1/4
 p=np.exp(-x)*(x<1);p/=np.linalg.norm(p);out=[]
 for j in range(1,J+1):
  D=2/dx**2+j*j/f**2+W;O=np.full(n-2,-1/dx**2)
  ev,V=eigh_tridiagonal(D,O,select='i',select_range=(0,M-1));out.extend((j,m,e,r) for m,(e,r) in enumerate(zip(ev,V.T@p)))
 return np.array(out).T

def weights(C,alpha,theta):
 j,m,e,r=C; return (2/np.pi)*r*r*np.sinc(j*alpha)**2*np.sin(j*theta/2)**2

def pole(C,w,i):
 j,m,e,r=C;E=e[i];s=w[i];mask=np.arange(len(e))!=i;d=E-e[mask];v=w[mask];k=np.sqrt(E-.25)
 B=1+np.sum(v/d);D=1j*k-B
 def den(t):return 1j*np.sqrt(E-.25+s*t)-1-np.sum(v/(d+s*t))
 def fun(x):
  t=complex(*x);z=t*den(t)-1;return [z.real,z.imag]
 z0=1/D;rr=root(fun,[z0.real,z0.imag],tol=1e-11);t=complex(*rr.x);assert np.linalg.norm(fun(rr.x))<1e-10
 return t,z0,B,np.min(abs(d))

maxerr=maxflux=maxcurv=0.; counts=[0,0,0]; signs=[]
for kind in ['cusp','power','random']:
 for dx in [.02,.01]:
  C=core(kind,dx);j,m,e,r=C
  for name,alpha in angles.items():
   w=weights(C,alpha,2*np.pi*alpha)
   # orthogonal parity sector; sufficient positivity by static trace bound
   assert np.sum(w/e)<1
   for target in [5,7,13,21,29,34]:
    i=np.flatnonzero((j==target)&(m==0))[0];E=e[i];s=w[i]
    if s<1e-25:continue
    t,t0,B,gap=pole(C,w,i);err=abs(t.imag/t0.imag-1);maxerr=max(maxerr,err);counts[0]+=1;assert t.imag<0 and err<.03
    # physical reflection, both parities, background retained
    z=E+.037;k=np.sqrt(z-.25);wp=weights(C,alpha,2*np.pi*alpha);wm=(2/np.pi)*r*r*np.sinc(j*alpha)**2-wp
    for ww in [wp,wm]:
     Bz=1+np.sum(ww/(z-e));S=(1j*k+Bz)/(1j*k-Bz);maxflux=max(maxflux,abs(abs(S)**2-1));counts[1]+=1;assert abs(abs(S)**2-1)<1e-12
   # fixed width, angle moves: parity odd at an exact node, finite lead
   target=7;i=np.flatnonzero((j==target)&(m==0))[0];E=e[i];k=np.sqrt(E-.25);theta0=6*np.pi/7
   mask=np.arange(len(e))!=i;d=E-e[mask];w0=weights(C,alpha,theta0);B=1+np.sum(w0[mask]/d)
   c=(2/np.pi)*r[i]**2*np.sinc(target*alpha)**2*(target/2)**2
   assert c>0 and np.sum(w0/e)<1
   # fixed cavity lengths, chosen from detuning phases as explicit controls, not fitted to RH
   for phase in [np.pi/4,3*np.pi/4]:
    ell=phase/k;D=-k/np.tan(phase)-B;pred=c/D;assert abs(D)>1e-3
    vals=[]
    for h in [1e-3,5e-4,2.5e-4]:
     ww=weights(C,alpha,theta0+h);s=ww[i]
     def den(t):
      z=E+s*t;kk=np.sqrt(z-.25);return -kk/np.tan(ell*kk)-1-np.sum(ww[mask]/(d+s*t))
     rr=root(lambda x:[x[0]*den(x[0])-1],[1/D],tol=1e-11);t=rr.x[0];assert abs(t*den(t)-1)<1e-10
     obs=s*t/h**2;vals.append(obs)
    err=abs(vals[-1]/pred-1);maxcurv=max(maxcurv,err);counts[2]+=1;assert err<.002
    signs.append(np.sign(pred));print(kind,dx,name,'phase',phase,'B',B,'D',D,'curvature coefficient',pred,'relative error',err)
   assert signs[-2]!=signs[-1]
  print('core',kind,dx,'modes per parity',len(e))
print('angles',angles,'counts',counts,'max width error',maxerr,'max flux defect',maxflux,'max curvature error',maxcurv,'stable',signs.count(1),'unstable',signs.count(-1))
~~~

Manager audit: check parity reduction (including omitted even j=0 in numerical test), pole sign, positivity, fixed-action derivative and nonuniformity near coincident levels. RESUME HERE: derive the genuinely degenerate two-branch normal form at D=0, where adiabatic torque sign formula fails, and compare against autonomous reciprocal motion rather than treating infinite curvature as physical. No notification-level discovery; previous schedules unchanged.
