# PSI98 — broadband winding return: physical front exponent controlled by dispersion, not prime size
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite ring identity and stated stationary-phase limit. P1/G1 open. No claim of literature novelty or RH closure. Manager handoff only; no user notification warranted.

Preflight: read root AGENTS.md, opening RESEARCH_STATE/RESEARCH_LOG, research and continuity protocols, BOARD through M109 (including keyword search for winding, Bessel, Airy, quantum walk, ballistic and ring flux), SPIRAL_INTERACTIONS tail and exact PSI97 patch dd9c4038cabb59b95e15f9b583e709bd9972ffbb. PSI97 has prepared four-carrier cancellation; M109 prepared nonlinear phase matching; this is a single-site broadband impulse and a topological winding-resolved coherent receiver. Recovered conversation summaries include P-G101 angular-channel ringdown, PCT109 ballistic energy transport, PA58 finite ring scaling and PSI92 chain divisibility, not raw certificates or this cubic/quintic winding-front comparison. Full historical records and all auxiliary files not retrieved. Related extended quantum-walk Airy/front scaling already known (Bhandari and Durganandini, Phys Rev A 99, 032313, https://doi.org/10.1103/PhysRevA.99.032313; abstract checked). Do not claim discovery of caustics. This is a different recurrence measurement, not the manager's nonlinear branch mixing; does not fulfill an unrestricted many-channel escape theorem. Prior archives, physical gates, workflows, board and schedules unchanged. No CI acceptance claimed.

## Exact model and discriminator
N-site ring, translation invariant, finite-range real hopping J_r, r=1..3, phase twist theta per circuit. Use angular-frequency units J1=1 and dimensionless crystal momentum k, so i adot=H_theta a, H_theta Hermitian, E(k)=-2 sum_r J_r cos(r k). Physical speed is lattice spacing times dE/dk. A constant energy offset can make H positive without changing intensity or dispersion. Each static theta trial conserves norm and H exactly. Launch delta at one site; equal population of all momentum modes, no selected resonant carriers or arithmetic inputs. Return amplitude A_theta(t)=N^-1 sum_{l=0}^{N-1} exp[-it E((2pi l+theta)/N)].

Define the signed winding amplitude B_N(t)=(2pi)^-1 integral_0^{2pi} A_theta(t) exp(i theta)dtheta. Changing variables k=(2pi l+theta)/N, the N adjacent intervals tile [0,2pi], and exp(i theta)=exp(iNk). Therefore B_N(t)=(2pi)^-1 integral_0^{2pi} exp[iNk-it E(k)]dk, exactly the infinite-line propagator at displacement N. This isolates the once-around component, not total ring return probability; it is measured by coherent amplitude/phase readout and Fourier analysis over separately prepared static twists. Opposite winding and zero winding are not included. Squaring before flux Fourier analysis does not recover this amplitude. On the nearest-neighbor chain B_N=i^N J_N(2J1 t), with J_N a Bessel function (not the hopping parameter). No strict finite-speed causality is asserted: the continuous-time lattice has small precursors.

Write v=E', let v_* be a unique positive global maximum at k0 modulo 2pi, and take t=N/v_*. If v(k0+x)=v_*-b x^(m-1)+O(x^m), b>0 and m odd, then the phase per N near k0 is constant+(b/(m v_*))x^m+O(x^(m+1)). With A=b/(m v_*), local smooth change of coordinate gives exactly A y^m and Jacobian 1 at zero; scaling y=N^-1/m u gives the oscillatory integral coefficient. Integration by parts outside any neighborhood gives O(N^-L) for all fixed L because the phase derivative is bounded away from zero and the integrand is periodic. For the rescaled local integral, truncate |u| at R, bound the tails by integration by parts using derivative m A u^(m-1) and a smooth cutoff/Jacobian, then let R->infty. Consequently
N^(1/m) exp[-i(Nk0-t E(k0))] B_N(N/v_*) -> C_m = Gamma(1/m) cos(pi/(2m)) /(m pi A^(1/m)).
The formula follows by substituting w=A u^m in the two half-line oscillatory integrals (or Abel damping); the imaginary parts cancel. The intensity scales N^(-2/m). For fixed 0<delta<1 and t=(1-delta)N/v_*, derivative of phase per N is >=delta, giving O(N^-L) for any fixed L by periodic integration by parts. The time threshold is ballistic and the amplitude exponent is set by stationary-phase order, not prime count.

Nearest-only: v=2 sin k, v_*=2, m=3, A=1/6. Exact flattened control J3=1/27, J2=0: v=(8/3) sin k-(8/9) sin^3 k; monotone in sin k, unique max pi/2, v_*=16/9. Expansion v=v_*-(2/3)x^4+O(x^6), hence m=5, A=3/40. The two models conserve the same quantities and launch the same broadband state but winding intensity powers 2/3 and 2/5 differ. This control is deliberately chosen to cancel v'' and not an emergent universal scale. A perturbation below J3=1/27 restores nonzero v'' at the maximum and asymptotic cubic scaling. Predict crossover when the cubic contribution N*|v''|*N^(-3/5) is order one, i.e. |v''| N^(2/5) in fixed frequency units; not tested this run. Generic nondegenerate maxima use m=3, subject to uniqueness; multiple maxima may interfere and are not covered by the coefficient formula. For all N, the winding integral uses N simply as a displacement, no divisibility selection in its leading asymptotic. No statement about all possible networks or subleading arithmetic terms. Experimental test: a linear coupled waveguide/resonator ring with calibrated finite-range couplings and independently controllable static phase twist; launch one site, measure complex return vs twist, Fourier isolate one winding, vary ring length and measure intensity at independently calibrated N/v_*. Compare generic hopping, flattened dispersion, and perturbations; no requirement to encode primes into couplings. Static twist is externally set across trials, not time-modulated; no energy injection during each run.

## Executed certificate
Local Python NumPy/SciPy (OPENBLAS_NUM_THREADS=1). 60 model-size configurations: nearest, flattened, golden J2=phi^-2, truncated power-law J_r=r^-2, and seeded random positive J2,J3 (translation invariant, NOT site disorder), each 12 sizes 127/128, 257/256, 509/512, 1021/1024, 2039/2048, 4093/4096. For each, 64 static flux returns independently compared with continuum periodic quadrature (32768 and 65536 nodes), plus a prefront quadrature at 0.8 arrival time. Sampled one full position norm per configuration by FFT; nearest-only independently checked against scipy Bessel. All assertions passed. Maximum absolute ring-vs-integral discrepancy 1.7090721816369033e-14; quadrature refinement discrepancy 6.960609446185684e-15; norm discrepancy 4.440892098500626e-16. At N=4096, measured N^(1/m)|B_N| / C_m: nearest .9999997995; flattened 1.0028967223; golden 1.0000046491; power 1.0000260494; random 1.0000069151. The normalized adjacent prime/composite size pairs agree within preset 4% (observed values much closer). At N=127 prefront |B| nearest 3.31036e-7, flat 8.22838e-8, golden 1.78011e-5, power 5.56532e-5, random 1.70729e-4; large-N prefront values at numerical noise cannot be interpreted as zero. Coefficients C: .447307318396, .466623604356, .334739240279, .299047650858, .258122550900. Nondegenerate control maxima located by sampled grid and local optimization; not globally certified by interval arithmetic. For the two exact cases uniqueness and derivatives are analytic. No material parameters inferred from zeta; N chosen as comparison, and all other parameters model choices. No laboratory test, nonlinear coupling, disorder robustness, independent audit, or long-time recurrence distribution; static twist receiver requires complex amplitude. Ordinary dispersion-driven front scaling, not a logarithmic prime spectrum or new fundamental physical law.

Replay (executed):
~~~python
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import gamma,jv
import math
rng=np.random.default_rng(9801)
phi=(1+np.sqrt(5))/2
sets={'nearest':np.array([1.,0,0]),'flat':np.array([1.,0,1/27]),'golden':np.array([1.,phi**-2,0]),'power':np.arange(1.,4.)**-2,'random':np.r_[1.,rng.uniform(.08,.4,2)]}
ns=[127,128,257,256,509,512,1021,1024,2039,2048,4093,4096]
maxerr=maxref=maxnorm=0.;count=0
for name,J in sets.items():
 r=np.arange(1,4.)
 def E(k):return -2*np.sum(J[:,None]*np.cos(r[:,None]*np.atleast_1d(k)),axis=0)
 def v(k):return 2*np.sum(r[:,None]*J[:,None]*np.sin(r[:,None]*np.atleast_1d(k)),axis=0)
 kgrid=np.linspace(0,2*np.pi,65537);vg=v(kgrid);i=np.argmax(vg)
 k0=np.pi/2 if name in ['nearest','flat'] else minimize_scalar(lambda x:-v(x)[0],bounds=(kgrid[i-2],kgrid[i+2]),method='bounded',options={'xatol':1e-14}).x
 vmax=v(k0)[0];m=5 if name=='flat' else 3
 deriv=2*np.sum(J*r**m*np.sin(r*k0+(m-1)*np.pi/2))
 a=abs(deriv)/(math.factorial(m)*vmax)
 C=gamma(1/m)*np.cos(np.pi/(2*m))/(m*np.pi)*a**(-1/m)
 print(name,J,k0,vmax,m,C)
 def coeff(N,t,M):
  k=2*np.pi*np.arange(M)/M
  return np.mean(np.exp(1j*(N*k-t*E(k))))
 def ring(N,t,Q=64):
  theta=2*np.pi*np.arange(Q)/Q
  k=(2*np.pi*np.arange(N)[None,:]+theta[:,None])/N
  ek=E(k.ravel()).reshape(Q,N)
  A=np.mean(np.exp(-1j*t*ek),axis=1)
  u=np.fft.ifft(np.exp(-1j*t*ek[3]))
  return np.mean(A*np.exp(1j*theta)),abs(np.sum(abs(u)**2)-1)
 vals=[]
 for N in ns:
  t=N/vmax;z=coeff(N,t,32768);zr,nerr=ring(N,t);zz=coeff(N,t,65536)
  err=abs(z-zr);ref=abs(z-zz);maxerr=max(maxerr,err);maxref=max(maxref,ref);maxnorm=max(maxnorm,nerr);count+=1
  pre=abs(coeff(N,.8*t,32768));scaled=abs(z)*N**(1/m);vals.append(scaled)
  print(N,scaled,scaled/C,pre,err,ref)
  assert err<3e-12 and ref<3e-12 and nerr<1e-12
  if name=='nearest':assert abs(z-(1j**N)*jv(N,2*t))<3e-12
 assert abs(vals[-1]/C-1)<.035
 for i in range(0,len(ns),2):assert abs(vals[i]/vals[i+1]-1)<.04
 print('final',name,vals[-1]/C)
print('max',count,maxerr,maxref,maxnorm)
~~~

RESUME HERE: do not treat front caustics as arithmetic; pursue a distinct many-channel escape/recurrence measurement with physical local law, preferably broadband and heterogeneous, checking board and PSI history for duplication; possible single falsifiable follow-up is the dispersion-perturbation crossover, but no repeated tuning sweep unless manager requests it. P1/G1 open.
