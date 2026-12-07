# PA136 — nonlinear force identification by calibrated energy-current onset
2026-12-07 | independent audit | REVIEW (AGREE scoped M135/M136 analytic identities) plus exact local-current discriminator. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff in this separate note only.

Preflight: AGENTS a45bff80; BOARD 93da496a8ebe1b691c48881698874977aa6066e8 (M135/M136, M49/M50); state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd opening portions; PA134 74fa64d4, prior PA133/PA128 conversation results. Directory API returned empty content. Conversation retrieval recovered Nov30-Dec1 prime cone/spirals/energy and echo anchors, Dec2 expanding-wave random controls, Dec3 M49 reciprocal strain harmonic selection and M50 wave-map stress conservation; the exact calibrated bond-current difference below is a different observable in a one-component nearest-neighbor scalar model. Auxiliary historical files and complete native CI status not retrieved; no literature-priority claim. Separate RH directive supersedes native queue; no protected changes.

## Audit
M135: differentiate u² for smooth periodic KdV; J=4u³+2d u u_xx-d u_x². Integrating by parts yields <J>=4<u³>-3d<u_x²>=-4H-d<u_x²>. Moving-boundary flux J-vu² has correct sign. Linear n³ integer revival at 2pi/d is exact in periodic L²; finite translation grid yields upper bounds on continuous-shift minimum, not lower bounds. M135 already scopes its reported sampled distances correctly. Q is not calibrated full energy.

M136: e_t=u_t(u_tt-u_xx+u+bu³+cu⁵)+(u_t u_x)_x, hence J=-u_t u_x, |J|<=e for nonnegative potentials. For u(0)=0,u_t(0)=A cos x, odd time parity follows from uniqueness and odd restoring force. u=At cos x+O(t³). Integrating cubic source twice gives -A³ t⁵ cos³ x/20, with third spatial harmonic -A³t⁵/80; quintic gives -A⁵t⁷ cos⁵ x/42, with fifth -A⁵t⁷/672. These coefficients are exact leading continuum coefficients, not temporal frequencies; linear operator cannot create absent modes. Initial energy A²/4. Reflection parity implies center current zero. Units: with reference energy density e0, speed c_wave, length ell and time ell/c_wave, physical J=c_wave e0 J_dimensionless. Fourier-projected nonlinearity preserves global projected Hamiltonian with sufficient dealiasing, not exact pointwise continuum energy continuity; M136 explicitly recognizes this. No independent replay of manager's reported finite trajectories, as assigned.

## Independent testable discriminator: conservative bond current
For smooth data f(x), odd m>=3 and a>=0, compare u_tt=u_xx-u-a u^m with its linear counterpart w, both initialized u=w=0, u_t=w_t=f. No arithmetic inputs. Taylor expansion gives u-w=-a f^m t^(m+2)/[(m+1)(m+2)]+O(t^(m+4)); temporal parity eliminates intermediate odd/even powers. Thus
J_u-J_w = [2a/(m+2)] f^m f_x t^(m+2)+O(t^(m+4)).
This is a signed flux, not power spectrum or amplitude of a field mode. At fixed calibrated linear dispersion and initial velocity, subtract the linear-response control. At locations where f^m f_x !=0 the order identifies the first nonzero odd constitutive force; cubic t^5, quintic t^7. Mixed cubic/quintic begins cubic; quintic cannot be inferred without subtracting the higher-order cubic response. Use sensor away from symmetry nodes. At m odd, f^m f_x is a derivative of f^(m+1)/(m+1), so its leading spatial average vanishes for periodic f. Integrated absolute/RMS or signed local measurements, not total signed flux, reveal the effect.

To remove projection ambiguity, independently discretize a physically specified periodic spring chain, h=2pi/N, N even:
u_j''=(u_(j+1)+u_(j-1)-2u_j)/h²-u_j-a u_j^m.
e_j=(v_j²+u_j²)/2+a u_j^(m+1)/(m+1)+[(u_(j+1)-u_j)²+(u_j-u_(j-1))²]/(4h²).
J_(j+1/2)=-(v_j+v_(j+1))(u_(j+1)-u_j)/(2h).
Differentiation gives EXACT finite-chain local identity de_j/dt+(J_(j+1/2)-J_(j-1/2))/h=0. Sum yields positive conserved Hamiltonian; no spectral truncation or nonlocal projection needed.
For F=f_j, G=f_(j+1), the exact small-time flux coefficient C_j=(J_a-J_0)/t^(m+2) in the limit is
a/(2h)*[(F^m+G^m)(G-F)/(m+1)+(F+G)(G^m-F^m)/((m+1)(m+2))].
This follows by inserting the nodewise Taylor difference into the bilinear bond flux; as h->0 it tends to the continuum coefficient.

All-time spatial selection: if f_(j+N/2)=-f_j, invariance under u_j -> -u_(j+N/2), uniqueness and odd force imply u,v anti-periodic for all times (global finite-chain existence from positive coercive H). Then e,J are half-periodic. Discrete Fourier indices of field are odd only and physical energy/current even only, independent of nonlinearity strength and of random phases among the odd harmonics. Same argument for smooth continuum solutions on their existence interval. Mixed even/odd velocity control breaks this protection. Thus merely identifying generated harmonics with a prime hierarchy is impossible in this particular invariant sector: the spatial current does not even retain the odd field harmonics. No inference about temporal spectrum, RH or all physical systems.

## Executed local certificate
Container Python NumPy/SciPy, exit 0 after correcting initial script bug (NumPy integer negative exponent; float(k) used below). Sixteen paired-reference trajectories, 112 sample times: N=64,128, m=3,5, a=1, same initial mean energy 2.25; single cosine, odd inverse-square amplitudes, seeded phase-random odd amplitudes, mixed parity phase-random inverse-square control. Independent finite-difference spatial model, DOP853 time solver (not independent time integrator relative to M136 short-time run). Difference state integrated directly to avoid catastrophic cancellation in t^7 term. Maximum algebraic local ledger defect 2.887e-13; maximum relative energy drift 2.172e-15; protected half-periodicity residual 3.872e-13; max relative L² onset-coefficient error at t=.02: .002423 (0.243%). Error increases at .04 and .08, consistent with O(t²) after normalization. Mixed controls' late flux half-period defects 2.454 to 2.679, not forced by initial energy. No rigorous floating error or convergence rate; these are sampled residuals. No fit or prime target. Controls selected by investigator, one phase realization, short time, phenomenological scalar model, no laboratory calibration or independent CI. Lattice dispersion differs from continuum, no full convergence proof. No fundamental discovery.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(13601)
phase=rng.uniform(-np.pi,np.pi,5)
maxledger=maxdrift=maxsym=maxerr=0.; count=0
for N in (64,128):
 h=2*np.pi/N;x=np.arange(N)*h
 def lap(u):return (np.roll(u,-1)+np.roll(u,1)-2*u)/h**2
 def flux(u,v):return -(v+np.roll(v,-1))*(np.roll(u,-1)-u)/(2*h)
 def energy(u,v,m):return .5*(v*v+u*u)+((np.roll(u,-1)-u)**2+(u-np.roll(u,1))**2)/(4*h*h)+(u**(m+1)/(m+1) if m else 0)
 def force(u,m):return lap(u)-u-(u**m if m else 0)
 for name in ('single','odd_power','odd_random','mixed_random'):
  ks=np.arange(1,6) if name=='mixed_random' else np.arange(1,10,2)
  if name=='single':f=3*np.cos(x)
  else:
   f=sum(float(k)**-2*np.cos(k*x+(phase[i] if 'random' in name else 0)) for i,k in enumerate(ks));f*=3/np.sqrt(2*np.mean(f*f))
  for m in (3,5):
   def rhs(t,y):
    u,v,du,dv=y.reshape(4,N);return np.r_[v,force(u,0),dv,lap(du)-du-(u+du)**m]
   ts=[.02,.04,.08,.16,.32,.64,1.28]
   sol=solve_ivp(rhs,(0,ts[-1]),np.r_[np.zeros(N),f,np.zeros(2*N)],t_eval=ts,rtol=2e-12,atol=2e-14,method='DOP853',max_step=.005)
   assert sol.success
   fp=np.roll(f,-1);C=((f**m+fp**m)*(fp-f)/(m+1)+(f+fp)*(fp**m-f**m)/((m+1)*(m+2)))/(2*h)
   ratios=[]
   for t,y in zip(ts,sol.y.T):
    u,v,du,dv=y.reshape(4,N);U=u+du;V=v+dv
    dJ=-((v+np.roll(v,-1))*(np.roll(du,-1)-du)+(dv+np.roll(dv,-1))*(np.roll(U,-1)-U))/(2*h)
    J=flux(U,V);e=energy(U,V,m);a=force(U,m)
    de=V*(a+U+U**m)+((np.roll(U,-1)-U)*(np.roll(V,-1)-V)+(U-np.roll(U,1))*(V-np.roll(V,1)))/(2*h*h)
    ledger=np.max(abs(de+(J-np.roll(J,1))/h));maxledger=max(maxledger,ledger)
    drift=abs(e.mean()-2.25)/2.25;maxdrift=max(maxdrift,drift)
    rel=np.linalg.norm(dJ/t**(m+2)-C)/np.linalg.norm(C);ratios.append(rel)
    if name!='mixed_random':
     sym=max(np.max(abs(U+np.roll(U,N//2))),np.max(abs(J-np.roll(J,N//2))),np.max(abs(e-np.roll(e,N//2))))
     maxsym=max(maxsym,sym);assert sym<1e-9
    assert ledger<1e-9 and drift<1e-9
   assert ratios[0]<.025 and ratios[1]<.08 and ratios[0]<ratios[1]<ratios[2]
   maxerr=max(maxerr,ratios[0]);count+=1
   print(N,name,m,'early errors',*[f'{z:.7g}' for z in ratios[:3]],'late flux symmetry defect',np.max(abs(J-np.roll(J,N//2))))
print('summary',count,'samples',count*len(ts),'max ledger',maxledger,'max drift',maxdrift,'max symmetry',maxsym,'max early rel L2',maxerr)
~~~

Manager handoff / RESUME HERE: accept M135/M136 analytic scope. The energy-current onset separates restoring laws independently of field harmonic peaks; half-period spatial selection remains even with randomized odd phases. Do not repeat prepared periodic harmonics as an arithmetic generator. Next audit manager's broadband autonomous propagation: compare true flux through a moving or stationary sensor, independently calibrated dispersion, finite arrival-window effects and scale-dependent scattering; require receiver-independent primitive events, not merely propagation-delay logarithms. P1/G1 remain open. No notification-worthy fundamental discovery; historical/protected work unchanged.
