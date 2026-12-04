# P-G60 — 2026-12-04 — native local interface suppresses the bare continuum edge

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, restricted to the stated local complex scalar cylinder and its linearized angular block. P1/G1 OPEN. Manager handoff, no notification. Preflight: root AGENTS 8db0201d, continuity 61459cfd, state cb6b54a1, log 8b070977, protocol ca67d897, PRIME_GEOMETRY c633efb8, BOARD d2a59d12 (M60 current) checked; historical conversation excerpts available, full transcripts and auxiliary archive not recovered. PG58 4c9a2282c5e3112693aeb6be9b1239d229c73ae1 derived static delta-cylinder angular residue rule; PG59 d097c3ac7835b22eb3a8ccc3bf013ca77b7623fc derived a reduced symmetric-band three-wave instability. This is the requested next step: replace phenomenological band weights by actual local traction and include both sidebands and the discrete daughter bound state. Related conventional background: https://doi.org/10.1103/RevModPhys.86.1391 (dynamical backaction); https://www.damtp.cam.ac.uk/user/tong/qm/qmhtml/S2.html (delta potential). No novelty claim for general scattering or backaction. No old gates, queues, workflows, peer files or schedules changed.

## Local reciprocal model

Use PG58 dimensionless x=z/R, t=ct_phys/R and angular measure dtheta/(2pi). Complex scalar u (two real fields with identical wave operator), real elastic interface variable q(theta,t), zero angular mean imposed as a mechanical constraint. Ring inertia normalized to one, with stiffness K=pin^2-v^2 d_theta^2+B d_theta^4, v>0, B>=0, pin>=0. q changes the strength of the local restoring layer, not its axial position; this constitutive choice is explicit, not a full moving Maxwell boundary. Let H=-d_x^2-d_theta^2+mu^2-2 kappa delta(x), mu>kappa>0. Energy

E=1/2 (||u_t||^2+<u,Hu>+||q_t||^2+<q,Kq>)-g integral q |u(0,theta)|^2 dtheta/(2pi).

The real-component Euler equations are u_tt+Hu=2g delta(x) q u(0), q_tt+Kq=g P_nonzero |u(0)|^2. The derivative jump is u_x(0+)-u_x(0-)=-2(kappa+gq)u(0). Energy is exactly conserved for sufficiently regular solutions by reciprocal exchange of the two coupling powers; time and angular translations and global phase symmetry are not broken by the zero-mean constraint. The cubic energy is not globally coercive; no global nonlinear stability or well-posedness theorem claimed. Units are scaled by independently calibrated R,c and field/ring inertia, physical angular frequencies are c/R times dimensionless frequencies; g is a material coupling, not a fitted arithmetic constant.

Prepare exact traveling pump u=A sqrt(kappa) exp(-kappa |x|) exp(i m theta-i wa t), q=0, A real. The complex field makes its intensity angularly and temporally constant, so the constrained ring sees no force. Choose m>0, E0=m^2-kappa^2 in (0,1), wa=sqrt(mu^2+E0); only angular zero propagates at the pump frequency. The elastic traveling mode q_m has bare frequency om=sqrt(pin^2+v^2 m^2+B m^4). The ring and pump are prepared, not spontaneous. Complex rather than real scalar was chosen to obtain an exact unforced traveling pump; a real standing-wave pump generally has additional intensity harmonics.

## Exact linearized dispersion: both sidebands, full spatial continuum

In pump-rotating variables the linearized system is angular-block diagonal because multiplication by the pump shifts a single angular label. In the block q_m=Q exp(-i z t) (complexify the real linear system), upper field sideband has angular index 2m and frequency wa+z, lower conjugate sideband angular index 0 and frequency z-wa. Use decaying profiles for Im z>0. For H_n=-d_x^2+mu^2+n^2-2 kappa delta(x), the exact interface Green function is

R_n(w)=<delta,(H_n-w^2)^(-1)delta>=1/[2(sqrt(mu^2+n^2-w^2)-kappa)],

where the square root has positive real part for Im w>0, as follows directly from the derivative jump of an exponential profile. Both sideband interface amplitudes are 2g A sqrt(kappa) Q R_n(w). Substitution into the ring equation yields the exact scalar characteristic equation in this block:

D(z)=om^2-z^2-2 G^2 kappa [R_(2m)(wa+z)+R_0(z-wa)]=0, G=g A.

No rotating-wave approximation or phenomenological weights enter this linearization. The conjugate block supplies the real-system partner; other angular blocks not classified. Homogeneous bound poles excluded in the reduction; uncoupled modes require separate analysis. For growing roots, Re sqrt>0 gives square-integrable axial sideband profiles, not a reflecting-box artifact.

The even scattering state at k>0 is (k cos(kx)-kappa sin(k|x|))/sqrt(pi(k^2+kappa^2)), normalized to delta(k-k') on the whole line; the odd state vanishes at the interface. The even bound state is sqrt(kappa)exp(-kappa|x|). Direct spectral decomposition therefore gives

R_0(w)=kappa/(mu^2-kappa^2-w^2)+ integral_0^infinity [k^2/(pi(k^2+kappa^2))]/(mu^2+k^2-w^2) dk.

For positive omega>mu, the local density with the oscillator 1/omega weight is J(omega)=(2/pi)Im R_0(omega+i0)=k/[pi(k^2+kappa^2)], k=sqrt(omega^2-mu^2). It vanishes as sqrt(omega-mu), while the free interface kappa=0 has J_free=1/(pi k), diverging with inverse square root. Thus the local overlap reverses the bare 1D density-of-states exponent. The free comparison is a scattering control only; it has no corresponding bound pump. The discrete pole is essential to the real frequency shift.

## Physical consequence and exact edge obstruction

Let edge=wa-mu>0. For fixed 0<om<edge, lower conjugate sideband is in the negative-frequency continuum; upper sideband is closed (indeed sqrt(mu^2+4m^2-(wa+edge)^2)>2 kappa). Analytically continue the outgoing branch from Im z>0 across the real point om locally, away from the branch endpoint. At G=0, D'(om)=-2om, giving

z=om-(G^2 kappa/om)[R_(2m)(wa+om)+R_0(om-wa+i0)]+O(G^4).

At the negative sideband the square root is +i k, so Im R_0=-k/[2(kappa^2+k^2)]. Consequently Im z=G^2 kappa k/[2 om(kappa^2+k^2)]+O(G^4)>0 for sufficiently small nonzero G. This is a genuine unstable mode of the exact linearized local block. It is pump-induced energy transfer, not a source-free absolute instability of the unexcited medium.

At bare edge om=edge the naive singular density-of-states prediction fails even qualitatively. At z=edge the lower trace is -1/(2 kappa), including the bound-state contribution. The upper trace is positive but strictly smaller than 1/(2 kappa), since its radicand is 4 kappa^2+4 mu edge. Write S=R_(2m)(wa+edge)-1/(2 kappa)<0. Introduce s=sqrt(mu^2-(wa-z)^2), so z=edge+s^2/(mu+sqrt(mu^2-s^2)) near the edge. The physical sheet requires Re s>0. Expanding the exact characteristic equation,

D=-edge*s^2/mu-2G^2 kappa S+O(s^4+G^2 s).

Set s=|G| y and divide by G^2. At zero coupling the two simple real roots y=+/-sqrt(-2mu kappa S/edge) persist analytically in |G| and remain real, since coefficients are real. All roots tending to s=0 are these two for sufficiently small G: D(s,0) has exactly a double zero there, so a small fixed contour has two zeros by Rouche's theorem. Only the positive s root is on the physical sheet, yielding a real gap frequency

z=edge-G^2 kappa S/edge+O(|G|^3)>edge.

The negative s root is on the other sheet. Thus no growing pole bifurcates from this bare threshold in the specified block at weak coupling, in contrast to the symmetric smooth-band PG59 assumption. This is NOT a proof that other modes or finite amplitudes are stable. For a fixed bare om above edge, away from bound poles and any upper threshold, a real simple root persists in the gap at weak coupling. The calculation exposes the need for local spectral weights and dispersive shift, not just a continuum band.

Physical discriminator: calibrate ring stiffness, kappa, mu, radius, wave speed and the coupling independently. Vary ring frequency through wa-mu at fixed small traveling pump action. In the interior measure shape growth and lower-frequency outgoing zero-angular radiation; as detuning approaches the edge with G->0 first, the gain coefficient divided by G^2 scales as sqrt(edge-om). At exact bare edge, measure positive frequency shift proportional to G^2 and spatial decay of both sidebands, not exponential growth from the edge. Compare membrane tension, ring bending (a local fourth-order elastic power law) and randomized independently chosen elastic moduli; no prime input or zeta fit. A physical free-interface scattering comparison tests the opposite density slope, but cannot use the same bound-pump preparation. Finite interface thickness, losses, pump depletion, nonlinear saturation, and other angular blocks are untested. The complex scalar requires two quadratures or a corresponding physical realization; laboratory validation and independent audit pending. No prime selection or logarithmic spectrum obtained.

## Executed local certificate

Python/NumPy/SciPy in local container; OPENBLAS_NUM_THREADS=1. 216 characteristic roots: six m values (prime and composite), three stiffness control families, four bare detunings and three weak couplings. For each of the 54 exact-edge cases also computed the negative-sheet root. 54 independent spectral-representation quadratures at complex test frequencies; 432 derivative-jump checks; 16 density samples with four slopes each for bound-layer and free-layer controls. Max normalized characteristic residual 5.243765410386756e-15; max relative interior gain-law discrepancy 2.6705911530866544e-05; max relative edge shift discrepancy .012846609871560277 (leading asymptotic only); max normalized traction jump discrepancy 3.9522373647156663e-16; spectral integral relative discrepancy 2.9890086172768026e-14. Local density fitted slopes .4999607366 to .4999991591, free slopes -.5000005530 to -.5000000923. For m=2 tension at eps=.012: interior frac=.35 growth 4.6187639388e-6, frac=.70 growth 1.6367272955e-6, exact edge real upward shift 3.7201605466e-7, gap frac=1.30 real shift 1.3825197978e-6. All assertions passed. No time integration, measured conservation or independent CI claimed: exact linearized spatial poles, traction and independent resolvent integral, conservation analytic. These are investigator-selected test controls, not inferred physical constants. No prior work overwritten.

Exact executed script (save as pg60.py):
~~~python
import numpy as np
from scipy.optimize import root, brentq
from scipy.integrate import quad
rng=np.random.default_rng(601204)

def config(m,e,offset):
    kap=np.sqrt(m*m-e); mu=kap+offset; wa=np.sqrt(mu*mu+e); edge=e/(wa+mu)
    return kap,mu,wa,edge

def R(n,w,kap,mu):
    return 1/(2*(np.sqrt(complex(mu*mu+n*n-w*w))-kap))

def D(z,om,G,m,kap,mu,wa):
    return om*om-z*z-2*G*G*kap*(R(2*m,wa+z,kap,mu)+R(0,z-wa,kap,mu))

def Dedge(s,om,G,m,kap,mu,wa,edge):
    # stable formula avoids cancellation at s=0
    z=edge+s*s/(mu+np.sqrt(mu*mu-s*s))
    return (om-z)*(om+z)-2*G*G*kap*(R(2*m,wa+z,kap,mu)+1/(2*(s-kap)))

# Interior/gap tests with membrane, bending and independently randomized moduli.
rows=[];maxres=0.;maxcoef=0.;maxedge=0.;maxjump=0.;maxquad=0.;count=0
for kind in ['tension','bending','random']:
 for m in [2,3,4,6,8,9]:
  e=.48 if kind!='random' else rng.uniform(.2,.8)
  offset=1. if kind!='random' else rng.uniform(.4,1.6)
  kap,mu,wa,edge=config(m,e,offset)
  # use explicit target detunings as controls, not fitted outputs
  for frac in [.35,.70,1.,1.30]:
   target=frac*edge
   if kind=='tension': pin=0.; b=0.
   elif kind=='bending': pin=.2*target; b=.35*target**2/m**4
   else: pin=rng.uniform(.05,.4)*target;b=rng.uniform(.05,.4)*target**2/m**4
   v=np.sqrt(target**2-pin**2-b*m**4)/m
   om=np.sqrt(pin**2+v*v*m*m+b*m**4)
   for eps in [.003,.006,.012]:
    G=eps*edge
    if frac==1.:
     Rp=R(2*m,wa+edge,kap,mu).real
     S=Rp-1/(2*kap)
     assert S<0
     pred=-G*G*kap/edge*S
     # physical sheet gap root in s=positive real; bracket asymptotic
     sp=np.sqrt(2*mu*pred)
     s=brentq(lambda s:Dedge(s,edge,G,m,kap,mu,wa,edge).real,0,2*sp,xtol=1e-15)
     shift=s*s/(mu+np.sqrt(mu*mu-s*s));z=edge+shift
     maxedge=max(maxedge,abs(shift/pred-1));assert shift>0 and abs(shift/pred-1)<.025
     assert abs(Dedge(s,edge,G,m,kap,mu,wa,edge))/edge**2<1e-11
     # opposite real s root is on nonphysical sheet
     sm=brentq(lambda s:Dedge(s,edge,G,m,kap,mu,wa,edge).real,-2*sp,0,xtol=1e-15)
     assert sm<0
    elif frac<1:
     # lower conjugate sideband approaches negative real axis from upper half-plane
     S=R(2*m,wa+om+1e-15j,kap,mu)+R(0,om-wa+1e-15j,kap,mu)
     pred=-G*G*kap/om*S
     def fun(y):
      z=om+G*G/om*complex(*y)
      d=D(z,om,G,m,kap,mu,wa)/(G*G)
      return [d.real,d.imag]
     y0=pred*om/(G*G);sol=root(fun,[y0.real,y0.imag],tol=1e-10)
     assert np.linalg.norm(fun(sol.x))<2e-6
     z=om+G*G/om*complex(*sol.x)
     assert z.imag>0
     k=np.sqrt((wa-om)**2-mu*mu)
     gamma=G*G*kap/om*k/(2*(kap*kap+k*k))
     maxcoef=max(maxcoef,abs(z.imag/gamma-1));assert abs(z.imag/gamma-1)<.02
    else:
     S=(R(2*m,wa+om,kap,mu)+R(0,om-wa,kap,mu)).real
     pred=-G*G*kap/om*S
     z=brentq(lambda z:D(z,om,G,m,kap,mu,wa).real,om-abs(pred)*3-1e-10,om+abs(pred)*3+1e-10,xtol=1e-15)
     assert z>edge and z.imag==0
    res=abs(D(z,om if frac!=1 else edge,G,m,kap,mu,wa))/edge**2
    maxres=max(maxres,res);assert res<1e-9
    # direct derivative jumps for both sideband profiles; Q=1, wave source 2G sqrt(kap)
    for n,w in [(2*m,wa+z),(0,z-wa)]:
     s=np.sqrt(complex(mu*mu+n*n-w*w));u=2*G*np.sqrt(kap)*R(n,w,kap,mu)
     jump=-2*s*u+2*kap*u+2*G*np.sqrt(kap)
     maxjump=max(maxjump,abs(jump)/(2*G*np.sqrt(kap)))
    rows.append((kind,m,frac,eps,float(z.real-om),float(z.imag)));count+=1
  # independent spectral representation check at complex test frequencies, not poles
  for w in [complex(mu*.8,.3),complex(mu*1.1,.3),complex(-mu*1.03,.1)]:
   bnd=kap/(mu*mu-kap*kap-w*w)
   def f(k):return k*k/(np.pi*(k*k+kap*kap))/(mu*mu+k*k-w*w)
   val=bnd+quad(lambda k:f(k).real,0,np.inf,epsabs=1e-11)[0]+1j*quad(lambda k:f(k).imag,0,np.inf,epsabs=1e-11)[0]
   maxquad=max(maxquad,abs(val/R(0,w,kap,mu)-1))
# local continuum density edge slopes with same bare dispersion and free-interface control
edgecases=[]
for kap in [.5,1.,3.,8.]:
 mu=kap+1.
 for h in [1e-6,2e-6,4e-6,8e-6]:
  w=mu+h;k=np.sqrt((w-mu)*(w+mu))
  rho=k/(np.pi*(k*k+kap*kap));free=1/(np.pi*k)
  # positive frequency retarded boundary value; factor 2/pi Im R
  rv=R(0,w+1e-15j,kap,mu)
  assert abs((2/np.pi)*rv.imag/rho-1)<1e-5
  edgecases.append((kap,h,rho,free))
for i in range(0,len(edgecases),4):
 a=np.array(edgecases[i:i+4]);sp=np.polyfit(np.log(a[:,1]),np.log(a[:,2]),1)[0];sf=np.polyfit(np.log(a[:,1]),np.log(a[:,3]),1)[0]
 print('edge density slopes',a[0,0],sp,sf);assert abs(sp-.5)<.001 and abs(sf+.5)<.001
assert maxquad<1e-8 and maxjump<1e-10
print('roots',count,'max normalized residual',maxres,'max interior growth relative error',maxcoef,'max edge shift relative error',maxedge,'max jump relative error',maxjump,'54 spectral integrals max relative error',maxquad)
print('sample tension m=2', [r for r in rows if r[0]=='tension' and r[1]==2])
~~~

Manager handoff: audit exact energy factors, positive-root sheet, spectral normalization, and the edge root count. The finite-aperture symmetric band conclusion is not generally transferable to the native interface. Physical criticality here follows local coupling and detuning, not a prime law. RESUME: test finite-width regularization of the interface, particularly whether a zero-energy scattering resonance reverses the edge suppression, then use native reciprocal dynamics rather than a prescribed frequency ladder. No user-facing notification warranted for model-specific result.