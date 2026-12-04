# SC69 — Reciprocal mobile scatterers: broadband wave gain and translation-invariant phase tests
2026-12-04. Spiral Computation lane, separate from Cathedral gates. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic model; finite executed numerical experiment, independent audit pending. P1/G1 OPEN. No substantial discovery notification.

Preflight: root AGENTS a45bff80, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897 (relevant excerpts inspected); BOARD adba6e1f (M66 tail), SPIRAL_COMPUTATION b5cf0ec0, SPIRAL_INTERACTIONS 63cdcb79, SCATTERING 9a87e999, ARITHMETIC_SPECTRUM e3034a7c, PRIME_GEOMETRY c633efb8. SC68 verified commit 51848e84a19787720f6c7f308f7e1ddcb4ec49b6: equal-mass hard-rod mapping, passive density readout, no generic irrational physical-time frequency selection. Targeted search for cold beam/single-wave/FEL in main board and relevant lane files found no dedicated prior calculation. Not a comprehensive archive or historical transcript recovery. Board requests broadband branch confinement; this follow-up tests reciprocal broadband gain and its selection before claiming confinement. Related established free-electron laser dynamics: https://www0.mi.infn.it/quiquoqua/Bonifacio-Elba07.pdf (search excerpt only; no claim of literature novelty or exact experimental realization). No overlap with manager's expanding elastic ring, no prior archive edits.

## Model and exact gain criterion

A ring of radius R has N mobile point particles (not rods in this follow-up), inertial moment mR². For each positive wavenumber k in 1,...,5 introduce a reciprocal canonical traveling wave (q_k,P_k) with angular frequency omega_k>0. Use energy unit E0=mR²/t0², time t0, action E0*t0, angular momentum E0*t0. After nondimensionalization, the laboratory Hamiltonian is
H = sum_j p_j²/2 + sum_k omega_k |z_k|²/2 - sum_(j,k) (g_k/sqrt(N)) Re(z_k exp(i k x_j)), z_k=q_k+iP_k.
Physical wave angular frequency = omega_k/t0; spatial wave number k/R. g_k dimensionless in this convention, assumed a separately calibrated effective coupling, not a derived electromagnetic coupling. The wave energy in physical units is E0*omega_k*|z_k|²/2. No prime or zeta data enter. Couplings and material dispersion are investigator-selected, not fit to arithmetic.

Write b_k=z_k/sqrt(N). Exact equations:
xdot_j=p_j;
pdot_j=-sum_k g_k k Im(b_k exp(i k x_j));
bdot_k=-i omega_k b_k+i g_k mean_j exp(-i k x_j).
The total momentum per particle J=mean(p)+sum_k k |b_k|²/2 is constant (wave action derivative exactly cancels particle momentum loss). H/N constant by canonical Hamilton equations, with no external wave pump. Also H/N >= mean(p²)/2 + sum_k omega_k |b_k|²/4 - sum_k g_k²/omega_k from g_k|b_k| <= omega_k|b_k|²/4+g_k²/omega_k. Hence bounded field and particle kinetic energy for fixed positive frequencies and finite N. This is not a proof of thermalization, confinement in space, or a ban on bounded recurrences.

Prepare equally spaced particles theta_j=2pi*j/N with speed v and zero waves. This is exact uniform cold beam for N>2 max(k). Set y=x-vt, B_k=b_k exp(i k vt), Delta_k=omega_k-kv. Let C_k=mean_j(delta y_j exp(-i k theta_j)). Orthogonality of finite Fourier modes gives independent linear systems
Bdot=-i Delta B+g k C, Cddot=i g k B/2.
Thus lambda²(lambda+i Delta)=i(g k)²/2. With lambda=-i X the real cubic is
X³-Delta X²-A=0, A=(g k)²/2.
For g>0 the cubic has one real root and a conjugate nonreal pair exactly when its discriminant -A(4 Delta³+27 A) is negative. Therefore exponential wave growth occurs exactly at
Delta > -(3/2)(g k)^(2/3).
Below this boundary the three frequencies are real and distinct, and the linear mode is bounded. At the boundary there is a double root and possible polynomial secular growth; no claim of boundedness there. Uncoupled g=0 is separately neutral. At Delta=0 growth rate is sqrt(3)/2*(g² k²/2)^(1/3). This is an ordinary cold-beam instability, independent of seed phase in its linear regime, and changes continuously with beam speed and material coupling. It does not force an arithmetic spectrum. Linear theory does not characterize the nonlinear spectrum or a thermodynamic limit.

## An exact control that prevents a false golden-phase signal

For every real a the full nonlinear equations are invariant under y_j -> y_j+a, B_k -> B_k exp(-ika), u_j unchanged. Consequently a phase ramp arg(B_k)=k alpha is precisely a translation of the zero-phase preparation if the particle positions are translated by -alpha as well. All translation-invariant measurements, including wave energy and |rho_k| with rho_k=mean exp(-iky), are identical for all times, not just approximately in linear response. This includes alpha=2pi/phi², and any non-golden alpha. A fixed discrete particle grid and shifted field alone can change their relative registration; it is not evidence of intrinsic golden selection. A physically distinct multimode phase test must control translation, e.g. compare invariants arg B_j+arg B_l-arg B_(j+l), or fix the particle-wave registry. A linear-in-k phase ramp has zero such triad phase and therefore cannot by itself represent distinct nonlinear phase geometry.

## Executed local experiment

Python NumPy/SciPy DOP853, 64 particles, five traveling modes, independently specified positive laboratory dispersion omega_k=1.6k+.4. Three coupling preparations .3/sqrt(k), .3/k^1.2 and seeded uniform random [.12,.36]. Cold speed v=1.5,2,2.4 with weak initial seed 1e-8. Nine full nonlinear evolutions with nine independently integrated linear references to t=16; 16 nonlinear/control evolutions to t=40 (three initial phases at two tolerances, eight independent seeded phase draws, one uncoupled control, one explicit translation control). Total 25 full runs, 9 linear reference runs, 201 samples per run. Fixed material values illustrative, not inferred from RH. Linear-reference max absolute complex amplitude discrepancy / largest reference amplitude = 1.2195881437283874e-5; not a relative guarantee for every small mode. Max sampled absolute laboratory H/N error 8.770761894538737e-13; J error 5.173639294753229e-13. Coarse/fine peak wave energy difference <=5.706546346573305e-14 (shared maximum-step cap; tolerance comparison, not an independent algorithm). All final assertions passed. Initial separate JS RK4 attempt to t=28 failed linear reference tolerance (relative discrepancy ~.94; reference amplitude ~1.50, no longer weak). Shortened weak comparison to t=16 and used DOP853, disclosed here; no assertion of late linear validity. Linear positive-growth fit of stable modes over a finite interval is not evidence of instability (oscillatory transients); use exact roots.

For .3/sqrt(k), exact growth rates in increasing k order:
v=1.5: .26335717,.33573652,.38259621,.41722778,.44444150
v=2.0: .30803600,.34607540,.25684825,0,0
v=2.4: .25149689,0,0,0,0.
Steep power law at v=1.5 reverses fastest mode from k=5 to k=1. Random coupling at v=2 instead makes k=4 fastest (.35729984). These are predictions of the calibrated dispersion, not fitted exponents. In the stronger seed runs at v=2, initial laboratory wave energy .0013 per particle. Golden phase ramp on the unchanged grid reaches sampled peak .99774396; zero phase .95785992; independent initial random phase 1.10905424. Eight additional random-phase peaks .91216998,.94480981,.90742892,.95082607,1.19522880,1.00645484,.98794396,1.13402762. No distinct golden advantage; eight random draws not a population-level statistical inference. Uncoupled wave energy stays .0013. The explicitly co-translated golden preparation reproduces zero-phase peak and final energy to 2.9754e-14 and 1.0636e-13 respectively. Bunching |rho| reached .75823128 in one random run, i.e. autonomous density organization does occur with reciprocal force even though no arithmetic was encoded. It is finite-time bunching, not autonomous scale-free confinement.

Physical discriminator: in a calibrated cold-beam/slow-wave ring or equivalent coupled oscillator-particle analogue, separately measure beam speed, mode dispersion, coupling, modal field amplitude and particle bunching. Sweep speed through v=(omega_k+1.5(g_k k)^(2/3))/k in the dimensionless normalization. The weak seed's exponential instability should switch off across that boundary; measure growth before saturation, and compare phase-ramp preparations with matched particle registration. This is a candidate effective-model test, not a claim that a real apparatus exactly implements this Hamiltonian. No wave leakage, beam temperature, particle collisions, retardation beyond prescribed mode dynamics, or quantum effects included. A finite five-mode ring cannot test emergence of an infinite logarithmic spectrum. No RH proof, no substantial new fundamental physics discovery.

## Executed source (save as sc69.py, OPENBLAS_NUM_THREADS=1 python sc69.py)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=64; k=np.arange(1,6); M=len(k); omega=1.6*k+.4
rng=np.random.default_rng(691204); phi=(1+np.sqrt(5))/2
power=.3/k**.5; steep=.3/k**1.2; random=rng.uniform(.12,.36,M)
golden=2*np.pi*k/phi**2; flat=np.zeros(M); phase=rng.uniform(0,2*np.pi,M)

def run(v,g,ph,amp,T,tol,shift=0.):
 d=omega-v*k; theta=2*np.pi*np.arange(N)/N+shift
 b0=amp*np.exp(1j*ph)
 def rhs(t,z):
  y,u=z[:N],z[N:2*N]; b=z[2*N:2*N+M]+1j*z[2*N+M:]; e=np.exp(1j*y[:,None]*k)
  db=-1j*d*b+1j*g*np.mean(e.conj(),axis=0)
  return np.r_[u,-np.imag(e*b)@(g*k),db.real,db.imag]
 def lin(t,z):
  b,C,U=z.reshape(3,M); h=g*k
  return np.array([-1j*d*b+h*C,U,1j*h*b/2]).ravel()
 ts=np.linspace(0,T,201);z0=np.r_[theta,np.zeros(N),b0.real,b0.imag]
 s=solve_ivp(rhs,[0,T],z0,t_eval=ts,rtol=tol,atol=tol*.001,method='DOP853',max_step=.08);assert s.success
 y=s.y[:N].T; p=s.y[N:2*N].T+v;b=s.y[2*N:2*N+M].T+1j*s.y[2*N+M:].T
 rho=np.mean(np.exp(-1j*y[:,:,None]*k),axis=1); I=abs(b)**2/2; W=I@omega
 H=np.mean(p*p,axis=1)/2+W-np.real(b*rho.conj())@g; P=p.mean(axis=1)+I@k
 errH=max(abs(H-H[0]));errP=max(abs(P-P[0]));assert max(errH,errP)<1e-7
 growth=np.array([max(abs(np.roots([1,-D,0,-(G*K)**2/2]).imag)) for D,G,K in zip(d,g,k)])
 result=dict(v=v,g=g.tolist(),phase=ph.tolist(),amp=amp,T=T,tol=tol,shift=shift,growth=growth.tolist(),errH=errH,errP=errP,peakW=max(W),finalW=W[-1],peakB=np.max(abs(rho)))
 if amp<1e-6:
  l=solve_ivp(lin,[0,T],np.r_[b0,np.zeros(2*M,dtype=complex)],t_eval=ts,rtol=1e-11,atol=1e-16,method='DOP853',max_step=.04);assert l.success
  ref=l.y[:M].T; err=np.max(abs(b-ref))/np.max(abs(ref));result['linearError']=err;assert err<.01,(v,err,np.max(abs(ref)))
  result['fit']=((np.log(abs(b[-1]))-np.log(abs(b[-51])))/(T/4)).tolist()
 if not np.any(g):assert max(abs(W/W[0]-1))<1e-8
 return result
rows=[]
for v in [1.5,2,2.4]:
 for g in [power,steep,random]:rows.append(run(v,g,phase,1e-8,16,1e-11))
for ph in [golden,flat,phase]:
 for tol in [1e-9,1e-11]:rows.append(run(2,power,ph,.01,40,tol))
for _ in range(8):rows.append(run(2,power,rng.uniform(0,2*np.pi,M),.01,40,1e-9))
rows.append(run(2,np.zeros(M),golden,.01,40,1e-9))
rows.append(run(2,power,golden,.01,40,1e-11,shift=-2*np.pi/phi**2))
assert abs(rows[24]['peakW']-rows[12]['peakW'])<1e-8
assert abs(rows[24]['finalW']-rows[12]['finalW'])<1e-8
for i in range(9,15,2):assert abs(rows[i]['peakW']-rows[i+1]['peakW'])<2e-6
for i,r in enumerate(rows):print(i,{x:np.round(r[x],8).tolist() for x in ['growth','errH','errP','peakW','peakB','finalW']},'lin',r.get('linearError'), 'fit',r.get('fit'))
import json
with open('sc69_receipt.json','w') as f:json.dump(rows,f,indent=2)
~~~
Only receipt output path made portable relative to executed /mnt/data/sc69_receipt.json; computational content unchanged. No CI replay asserted.

RESUME HERE / manager handoff: audit the cubic, normalization, momentum and phase-translation invariance. SC69 shows a mechanism for density organization from reciprocal waves, but with continuously material-dependent instability and phase ramps equivalent to translations if registry is matched. Next distinct question: introduce independently sampled warm velocity distributions and derive the linear kinetic response, testing whether a broad continuum produces a genuinely scale-invariant threshold absent in a cold beam. Do not just fit additional mode spectra. If overlaps another lane, select a distinct phase-invariant measurement. Previous research, protected workflows, board and schedules untouched.
