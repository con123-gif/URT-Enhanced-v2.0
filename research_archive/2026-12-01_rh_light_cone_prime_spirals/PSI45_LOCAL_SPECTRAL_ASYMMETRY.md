# PSI45 — 2026-12-03 — opposite reciprocal mechanical work from the same wave dispersion

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conservation and ordered weak-response limits; finite trajectory checks only. P1/G1 OPEN. No notification: this is a conventional local-density-of-states mechanism, not a new fundamental physical law.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, state 88bfe9fe, log b8574ef0, protocol ca67d897 (relevant opening sections read), manager BOARD through M52, owned main SPIRAL_INTERACTIONS 63cdcb79, PSI44_CHIRAL_DYNAMIC_COMPACT_MODE dec23650, PSI44_DIRECTIONAL_COHERENCE_TOMOGRAPHY f93c743e, PSI39_DISPERSIVE_ENERGY_CURRENT 06974cce. Dedicated AGENTS absent (404). Current conversation carries prior PSI33–43 summaries; full historical conversations and all auxiliary records not exhaustively recovered. M52 specifically requests broken signed spectral symmetry and positive carrier-action transport. PSI39 already measured finite-time balanced mirrored sidebands and PSI44 exact chiral cancellation; the new question is whether the *same dispersion* can give opposite mechanical work through different independently measurable local spectral measures. No moving contacts, no imposed phase grid. Prior records, physical gates, schedules and protected workflows unchanged. No unrelated CI or native-gate claim.

## Model, units and conservation

Classical complex hub c, initially c=1, zero hub frequency in the rotating frame; real oscillator q,p with q(0)=1,p(0)=0, unit mass and frequency Omega>0; initially empty uniform lead b, contact at m. H_lead= d I - J adjacency, J>0. Total H=(p²+Omega² q²)/2 + b†H_lead b + 2g q Re(c* b_m). Equations i c'=g q b_m, i b'=H_lead b+g q c e_m, q'=p, p'=-Omega² q-2g Re(c* b_m). H and N=|c|²+||b||²=1 conserved. Time unit t0, action unit A0, energy unit A0/t0, dimensionless displacement q, oscillator mass unit A0*t0; d,J,Omega,g angular frequencies in units 1/t0. Physical carrier offset adds omega_c N and leaves q,p and populations unchanged; choose omega_c>|d|+2J for positive lead energy. Positive carrier action transferred from the initially excited hub supplies energy even when mechanical energy increases. All parameters and initial data investigator-selected, no primes, zeta or golden ratio required. Golden/power/random hopping controls are comparisons only.

Two infinite-lead geometries with identical band [d-2J,d+2J]: semi-infinite boundary at m=0 and doubly infinite bulk contact. Fourier transform for bulk has constant k measure dk/pi on (0,pi), while sine transform for the semi-infinite Dirichlet chain gives 2 sin²(k) dk/pi at its endpoint. E(k)=d-2J cos k. Pushforward by E gives normalized site spectral densities
rho_end(E)=sqrt(1-z²)/(pi J), rho_bulk(E)=1/(2 pi J sqrt(1-z²)), z=(E-d)/(2J), inside the common band and zero outside. Integrals of each density equal 1. The vanishing boundary weight and divergent bulk weight come from mode geometry, not different dispersion.

At fixed finite T, smooth parameter dependence of the autonomous finite-dimensional equations (or bounded lattice operator in the infinite Hilbert space, locally Lipschitz vector field) gives c=1+O(g²), q=cos(Omega t)+O(g²), b= g b1+O(g³), uniformly on the fixed interval. Parity g->-g,b->-b also ensures the powers. Duhamel yields b1=-i exp(-i H_lead T) F_T(H_lead)e_m, F_T(E)=[D_T(E+Omega)+D_T(E-Omega)]/2, D_T(a)=integral_0^T exp(iat)dt. Consequently in the g->0 limit, lead action N_lead/g² = integral rho|F_T|², lead rotating-frame energy U/g² = integral E rho|F_T|², and interaction energy V/g²=2 cos(Omega T) Re[-i integral rho exp(-iET)F_T(E)]. Mechanical energy change/g² is -(U+V)/g² exactly by conservation, not an assumed friction law.

Assume both +/-Omega lie strictly inside the common band, Omega>0. Ordered limits g->0 at fixed T then T->infinity:
N_lead/(g² T) -> (pi/2)[rho(+Omega)+rho(-Omega)];
-(H_mech(T)-H_mech(0))/(g² T) -> (pi Omega/2)[rho(+Omega)-rho(-Omega)].
Indeed |D_T(a)|²/T is a delta approximate identity of mass 2pi, as follows by scaling and integral sinc²=pi; on complement of fixed neighborhoods of the two resonances, the bound |D_T(a)|<=min(T,2/|a|) suffices even at integrable band-edge singularities. In each resonance neighborhood the other D_T factor stays bounded, hence the cross term divided by T is O(log T/T), using bounded density there. The same estimate bounds V/(g² T) in the weak limit. This proves the ordered limits without assuming a stochastic bath, irreversible friction or uniform long-time perturbation theory. They are not a claim about T->infinity at fixed g or relaxation to a stable steady state.

For d>0 and both sidebands inside, |Omega-d|<|Omega+d|. The boundary density decreases with |E-d|; the bulk density increases with |E-d|. Thus the mechanical energy decreases in the boundary case and increases in the bulk case at leading weak-response rate, while lead action rate is strictly positive in both. d<0 reverses both signs; d=0 gives zero signed rate by reflection symmetry. With the same d,J,Omega and same physical carrier, identical bulk dispersion and positive lead action do not determine even the sign of mechanical energy transfer. Measuring the local coupling spectral density independently predicts the sign. This is a specific exclusion of dispersion-only arguments, not of all physical RH hypotheses.

## Executed numerical certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, 800-point Gauss-Legendre quadrature in k (removes integrable energy-coordinate endpoint singularity); 54 finite-time weak coefficient evaluations, at T=20,60,100 for nine parameter sets and two geometries. 22 full autonomous integrations, 18 baseline (500 lead sites, T=60, g=.001, 301 samples) plus four 600-site/tighter-tolerance coupling checks at g=.002 and .0005. All assertions passed. Controls: d reversed, d=0, golden J, power-law J=2^.4, four seeded random parameter sets, contact topology, coupling and resolution. Largest norm residual 1.0103029524e-14; maximum sampled total energy residual 2.1510682124e-11; max amplitude at monitored far boundary 2.1744945005e-17 (diagnostic, not certified continuum error); max normalized weak-vs-full vector discrepancy .00013295726799. At d=.5,J=Omega=1 the predicted asymptotic action/energy rates are (.81484183,+.15340400) endpoint and (.63616336,-.11976558) bulk. At T=60,g=.001 the actual lead action/g² was 48.17303607 vs 38.40586067; mechanical energy change/g² was -9.18174292 vs +7.20940563, including contact energy. Zero-detuning lead and contact rotating-frame energies exactly zero in sampled arithmetic; tiny mechanical residual is integrator error. Coupling refinement at g=.0005 gave vector discrepancies 8.3108e-6 and 2.9903e-6; at g=.002 they were 1.3296e-4 and 4.7847e-5. The code's weak-comparison assertion is conservative (.02); these measured errors are much smaller. No laboratory/CI execution claimed.

Reproduction (exact executed script, including unused imports):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import simpson
from scipy.special import jv
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(451203)
x,w=leggauss(800); k=(x+1)*np.pi/2; w=w*np.pi/2
def spec(d,J,om,T,kind):
 E=d-2*J*np.cos(k)
 weights=w/np.pi*(2*np.sin(k)**2 if kind=='end' else 1)
 def f(a):return T*np.exp(1j*a*T/2)*np.sinc(a*T/(2*np.pi))
 F=(f(E+om)+f(E-om))/2
 b=-1j*np.exp(-1j*E*T)*F
 N=np.sum(weights*abs(b)**2); U=np.sum(weights*E*abs(b)**2)
 V=2*np.cos(om*T)*np.real(np.sum(weights*b))
 def rho(e):
  z=(e-d)/(2*J)
  if abs(z)>=1:return 0.
  return (np.sqrt(1-z*z)/(np.pi*J) if kind=='end' else 1/(2*np.pi*J*np.sqrt(1-z*z)))
 rp,rm=rho(om),rho(-om)
 return np.array([N,U,V]), np.pi/2*np.array([rp+rm,om*(rp-rm)])
def run(d,J,om,T,kind,g,N=500,rtol=2e-10):
 m=0 if kind=='end' else N//2
 z=np.zeros(N+3,complex);z[0]=z[-2]=1
 def rhs(t,z):
  c=z[0];b=z[1:N+1];q=z[-2].real;p=z[-1].real
  db=d*b.copy();db[1:]-=J*b[:-1];db[:-1]-=J*b[1:];db[m]+=g*q*c
  return np.r_[-1j*g*q*b[m],-1j*db,p,-om**2*q-2*g*np.real(c.conjugate()*b[m])]
 sol=solve_ivp(rhs,(0,T),z,method='DOP853',rtol=rtol,atol=rtol*.001,max_step=.25,t_eval=np.linspace(0,T,301));assert sol.success
 c=sol.y[0];b=sol.y[1:N+1];q,p=sol.y[-2:].real
 act=np.sum(abs(b)**2,axis=0);U=d*act-2*J*np.real(np.sum(b[:-1].conj()*b[1:],axis=0));V=2*g*q*np.real(c.conj()*b[m]);M=(p*p+om**2*q*q)/2
 nr=max(abs(abs(c)**2+act-1));er=max(abs(M+U+V-M[0]));assert nr<1e-8 and er<1e-8
 edge=max(abs(b[-1]).max(),abs(b[0]).max() if kind=='bulk' else 0.)
 assert edge<1e-8
 actual=np.array([act[-1],U[-1],V[-1]])/g**2
 pred,rates=spec(d,J,om,T,kind)
 mismatch=np.linalg.norm(actual-pred)/max(1,np.linalg.norm(pred));assert mismatch<.02
 work=(M[-1]-M[0])/g**2
 assert abs(work+actual[1]+actual[2])<.01
 return actual,pred,rates,work,nr,er,edge,mismatch
if __name__=='__main__':
 pars=[(.5,1.,1.),(-.5,1.,1.),(0.,1.,1.),(.5,(1+np.sqrt(5))/2,1.),(.5,2**.4,1.),*( (rng.choice([-1,1])*rng.uniform(.2,.6),rng.uniform(.95,1.4),rng.uniform(.7,1.05)) for _ in range(4))]
 for d,J,om in pars:
  for kind in ['end','bulk']:
   for T in [20.,60.,100.]:
    pred,rates=spec(d,J,om,T,kind)
    print('weak',kind,d,J,om,T,pred[:2]/T,rates,'contact/T',pred[2]/T)
   if d:assert np.sign(rates[1])==np.sign(d)*(1 if kind=='end' else -1)
   else:assert abs(rates[1])<1e-12
 rows=[]
 for d,J,om in pars:
  for kind in ['end','bulk']:
   r=run(d,J,om,60.,kind,.001);rows.append(r);print('full',kind,d,J,om,r)
 for kind in ['end','bulk']:
  for g in [.002,.0005]:
   r=run(.5,1,1,60.,kind,g,N=600,rtol=2e-12);rows.append(r);print('refine',kind,g,r)
 print('max',len(rows),*[max(r[i] for r in rows) for i in range(4,8)])
~~~

Physical discriminator: independently measure boundary/bulk local spectral weight with a calibrated small linear probe, then release the same initially excited hub and mechanical displacement with the lead empty. Measure oscillator energy and both lead sideband occupations, as well as junction interaction energy or a sufficiently distant integrated current. Switch contact topology in otherwise identical dispersive material. Opposite signed work predicted in the weak-coupling intermediate regime; observed energy change must be compared to g² and observation duration, not interpreted as perpetual gain/loss. Finite simulations measure total lead action, not far-field resolved flux; exact lead action change is the contact current integrated in time, since initially empty. Finite reservoirs, detuning, preparation errors and band-edge singularities constrain the approximation.

Manager handoff: PSI45 gives a clean nonarithmetic distinction beyond PSI39/44 balanced symmetry: boundary vs bulk geometry reverses signed mechanical energy transfer for identical dispersion, without violating positivity of absolute energy or wave action. It is a known density-of-states/golden-rule effect, no literature priority claimed. Neither logarithmic spectra nor prime selectivity emerges; no implication for RH. Independent audit requested of ordered limits, sign and carrier accounting. Retire ordinary interior-band sweeps. Next candidate, if not covered by PCT/PG, investigate the breakdown of the ordered weak limit at a sideband exactly at a divergent or vanishing local spectral edge with autonomous finite-reservoir depletion; distinguish non-Markovian scaling from a universal half exponent. No broad falsification, no routine notification. RESUME HERE: read latest manager board, keep old records unchanged.
