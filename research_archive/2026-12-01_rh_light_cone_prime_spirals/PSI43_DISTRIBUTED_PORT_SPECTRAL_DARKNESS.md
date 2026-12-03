# PSI43 — 2026-12-03 — distributed reciprocal port interference, joint return/escape, and compact embedded mode

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact model identities and compact mode. P1/G1 OPEN. Not a substantial new physical discovery notification.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, manager M50 BOARD 8d1e90c6, owned SPIRAL_INTERACTIONS 63cdcb79, PSI42 commit 7b25023ddc2d7d29906379e92d76a99a67058a85 and full note e1404ecca, current conversation. SCATTERING 9a87e999 and CRITICAL_THRESHOLD 64f1e0be searched for distributed-contact overlap. M50 requests many-channel return and flux; PCT49 has a distinct finite ring with single-point leads and gcd contact-node classification. Here a single internal oscillator couples at several locations on each of independent propagating leads; distinguish source form-factor darkness from an actual compact eigenmode. PSI42 had nonlinear reciprocal elastic stress; this is a linear, frequency-resolved autonomous receiver test, not the same stress experiment. Full older archives and historical transcripts not exhausted. No literature novelty claim; distributed-source interference and embedded eigenmodes are established mechanisms. No changes to other lanes, old research, physical gates, or workflows.

## Independent physical model and predictions

Use one central oscillator c and two independent infinite tight-binding waveguides (or periodic length N for simulation). Rotating-frame Hamiltonian H has central onsite frequency zero, lead dispersions epsilon_a(k)=-2J_a cos k, real finite contact vectors v_a(j), and reciprocal interaction sum_a,j v_a(j)(conj(c)b_a(j)+c conj(b_a(j))). Units: lattice spacing ell, time unit 1/J_ref, wave amplitude square root of action, J and v angular frequencies. A common positive carrier shift adds a multiple of conserved action and can make the quadratic physical energy positive. Initially c=1, all lead fields zero. i udot=Hu is autonomous and conservative; action ||u||² and expectation H conserved. No zeta or prime amplitudes, no imposed logarithmic spectrum.

Unitary Fourier transform on a ring, V_a(k)=N^(-1/2) sum_j v_a(j) exp(-ikj). Exact driven-mode solution with the **actual reciprocal** central return c(t):
bhat_a(k,t)=-i V_a(k) exp(-i epsilon_a(k)t) C_t(epsilon_a(k)),
C_t(E)=int_0^t c(s) exp(iEs) ds.
Thus N|bhat_a(k)|²=|sum v_a exp(-ikj)|² |C_t(epsilon_a)|². For matched dispersion, cross-multiplied occupations of the two channels with the respective opposite form-factor weights are exactly equal, even at spectral zeros. For different dispersion the identity holds at matched physical frequency, not matched k; finite sampled bins need not coincide. The energy ledger includes the central-contact interaction; sum of bare lead frequency energies is not separately conserved. Resolved port action derivative is 2 Im(sum_j conj(b_a(j)) v_a(j)c). This supplies independent joint observables: complex return, two modal escape populations, two integrated contact action currents and reciprocal interaction energy. At finite time these are lead populations, not infinite-time escape probabilities or irreversible flux.

Two equal contact amplitudes g at 0,d: unnormalized form factor g(1+exp(-ikd)); zeros k=(2m+1)pi/d modulo 2pi. With unequal amplitudes g,rg, r>0, minimum squared form factor g²(1-r)², so the golden or generic power-ratio control removes the exact zero just as any other unequal positive amplitudes do. Within a fixed open band, a finite contact vector yields a Laurent polynomial in exp(-ik) and thus finitely many exact dark wavenumbers unless identically zero. This is ordinary propagation phase; the node frequency epsilon=-2J cos k, not a logarithmic hierarchy. A single-contact reference guide has no form-factor zeros and allows the common source term to be reconstructed at matched frequency; a missing single-port line need not reflect anything missing in the source. If both channels have form-factor zeros, the finite-time Fourier source intensity is not identifiable there without independent c measurement.

There is an exact stronger distinction on the infinite guides. For an embedded eigenmode of energy E in the interior of both propagating bands with nonzero central amplitude, Fourier equation (E-epsilon_a)bhat_a=V_a c requires V_a to vanish at both on-shell wavenumbers in every open guide, otherwise bhat_a is not square integrable. Vanishing is necessary, not generally sufficient: the central eigenvalue equation must also hold. For real contacts the two zeros are conjugate. With at least one single nonzero contact, no such embedded eigenmode with c nonzero is possible; with c=0, free uniform infinite leads have no square-integrable embedded modes either. This only concerns interior common bands, not edge/outside-band eigenmodes.

For balanced positive pairs at 0,d_a, d_a=2 mod 4, central onsite frequency zero, there IS a compact exact embedded eigenvector at E=0. Set c=1, b_a(2m+1)=(g_a/J_a)(-1)^m for m=0,...,d_a/2-1, all remaining sites zero. At each odd site the neighbors vanish. At internal even sites adjacent odd values cancel. At each endpoint the remaining odd neighbor has value g_a/J_a, exactly balancing contact force. The central equation holds because all occupied guide sites are odd and contacts even. Hence H B=0, also on periodic rings larger than each contact span. Its normalized central spectral weight is
w=1/[1+sum_a (d_a/2)(g_a/J_a)^2].
The projection of initially central unit excitation onto this normalized eigenvector has squared norm w forever; its contribution to the central return amplitude is exactly w (not the complete return, which may interfere). This is a concrete geometric mechanism of memory with independently tunable weight; it does not pick a prime, phi or critical half. Unlike one-port darkness this is a joint condition on all leakage paths plus the internal frequency. The exact existence of the compact mode is not inferred from the finite-time survival plateau.

## Executed certificate

Local container Python NumPy/SciPy sparse exponential propagator, OPENBLAS_NUM_THREADS=1. Initial large run (N=512/1024, 48 time units, 1201+ samples with large stored arrays) timed out, no results used. Reduced final duration 24, N=256/512, 241/481 samples. 18 final trajectory calculations: 10 baseline profiles (balanced separations 6,10, both-dark, golden/power imbalance, single-site and four seeded random contact controls), three size refinements, two time quadrature refinements, three unequal dispersion controls. Six exact node grids checked. All assertions passed. Max action residual 6.21724894e-15; total rotating-frame energy residual 1.20780122e-15; independently integrated complex mode source discrepancy 9.29356213e-7; integrated contact action discrepancy 1.72602265e-6 (both time quadrature errors, not exact conservation residuals). Refined pair6 source/current discrepancies 5.67161824e-8/1.02868732e-7; golden 4.51070360e-8/6.82623286e-8. Max matched-dispersion cross-multiplied residual 1.33831206e-19. Max sampled antipodal action 2.56531590e-62, a finite-window boundary diagnostic, not asymptotic scattering proof.

At k=pi/2 (E=0) for N=256, scaled outgoing spectral intensities N|bhat|²:
pair6: 1.0891e-28 vs 12.2256956; pair10: 4.0223e-29 vs 11.0615199; bothdark: 3.7456e-29 vs 1.6647e-29; golden: 1.79036472 vs 12.2713423; power: 1.81284507 vs 12.2667957. Final center survival pair6 .328590421, pair10 .299815366, bothdark .562638977, golden .304399938, power .303979302, single .144606024. Finite observation only. Unequal dispersion pair6 keeps the first port dark (1.96e-28) while reference intensity 10.4768061; no cross-multiplied same-k assertion for different dispersion. Size doubling reproduced final observables within 1e-8.

Three additional compact-mode tests used N=128, pairs (6,10,J1=1,J2=1), (6,10,1,.72), (10,14,.8,1.2), g=.2. Direct sparse H B residual exactly zero in all three; max propagated projection discrepancy 4.10782519e-15. Exact w=.7575757575757576,.6640977289497417,.6635944700460829, respectively. Final central survival .5626389769957552,.4218586705117129,.44810629124589507. No assumption of absence of other spectral components. Total 21 final propagations plus six contact-node grids. No CI or laboratory run.

## Reproduction (final executed calculations, equivalent compact transcription)

~~~python
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import cumulative_simpson
rng=np.random.default_rng(431203)
phi=(1+np.sqrt(5))/2
def run(N,ports,J=(1.,1.),T=24.,nt=241):
 H=lil_matrix((1+2*N,1+2*N),dtype=float)
 v=[];ks=2*np.pi*np.fft.fftfreq(N);es=[]
 for a,((positions,weights),j) in enumerate(zip(ports,J)):
  w=np.zeros(N);np.add.at(w,np.asarray(positions)%N,weights);v.append(w)
  ids=1+a*N+np.arange(N)
  H[ids,1+a*N+(np.arange(N)+1)%N]=-j
  H[1+a*N+(np.arange(N)+1)%N,ids]=-j
  H[0,ids]=w;H[ids,0]=w[:,None]
  es.append(-2*j*np.cos(ks))
 H=H.tocsr();y=np.zeros(1+2*N,complex);y[0]=1
 times=np.linspace(0,T,nt)
 u=expm_multiply(-1j*H,y,start=0,stop=T,num=nt,endpoint=True,traceA=0.)
 c=u[:,0];leads=u[:,1:].reshape(nt,2,N)
 vh=np.fft.fft(v,axis=1)/np.sqrt(N);bh=np.fft.fft(leads,axis=2)/np.sqrt(N);es=np.array(es)
 conv=cumulative_simpson(np.exp(1j*times[:,None,None]*es[None,:,:])*c[:,None,None],x=times,axis=0,initial=0)
 pred=-1j*vh[None,:,:]*np.exp(-1j*times[:,None,None]*es[None,:,:])*conv
 ferror=np.max(abs(pred-bh))
 pop=np.sum(abs(leads)**2,axis=2)
 flux=2*np.imag(np.conj(leads)*c[:,None,None]*np.asarray(v)[None,:,:]).sum(axis=2)
 poperr=np.max(abs(pop-cumulative_simpson(flux,x=times,axis=0,initial=0)))
 bare=np.sum(es[None,:,:]*abs(bh)**2,axis=(1,2))
 interaction=2*np.real(np.conj(c)*np.sum(leads*np.asarray(v)[None,:,:],axis=(1,2)))
 energyerr=np.max(abs(bare+interaction));normerr=np.max(abs(abs(c)**2+pop.sum(axis=1)-1))
 cross=np.max(abs(abs(bh[:,0])**2*abs(vh[1])**2-abs(bh[:,1])**2*abs(vh[0])**2)) if J[0]==J[1] else np.nan
 far=np.max(np.sum(abs(leads[:,:,N//2-4:N//2+5])**2,axis=2))
 assert max(energyerr,normerr)<2e-11 and ferror<2e-4 and poperr<2e-3 and far<1e-10
 if J[0]==J[1]:assert cross<1e-13
 i=N//4
 return np.array([normerr,energyerr,ferror,poperr,cross,far,abs(c[-1])**2,*pop[-1],N*abs(bh[-1,0,i])**2,N*abs(bh[-1,1,i])**2])
single=([0],[.2]);pair=lambda d,r=1.:([0,d],[.2,.2*r])
profiles={'pair6':(pair(6),single),'pair10':(pair(10),single),'bothdark':(pair(6),pair(10)),'golden':(pair(6,1/phi),single),'power':(pair(6,2**(-.7)),single),'single':(single,single)}
for i in range(4):profiles['random'+str(i)]=((np.r_[0,rng.choice(np.arange(1,15),3,replace=False)],rng.uniform(-.2,.2,4)),single)
rows=[]
for key,ports in profiles.items():
 r=run(256,ports);rows.append(r);print(key,r)
 if key in ('pair6','pair10','bothdark'):assert r[-2]<1e-23
 if key=='bothdark':assert r[-1]<1e-23
 else:assert r[-1]>1e-4
 if key in ('golden','power'):assert r[-2]>1e-4
for key in ['pair6','bothdark','golden']:
 r=run(512,profiles[key]);r0=rows[list(profiles).index(key)]
 assert np.max(abs(r[6:]-r0[6:]))<1e-8;rows.append(r);print('size',key,r)
for key in ['pair6','golden']:
 r=run(256,profiles[key],nt=481);r0=rows[list(profiles).index(key)]
 assert np.max(abs(r[6:]-r0[6:]))<1e-8;rows.append(r);print('time',key,r)
for key in ['pair6','golden','random0']:
 r=run(256,profiles[key],J=(1.,.72));rows.append(r);print('dispersion',key,r)
for d in [4,6,8,10,12,16]:
 k=np.pi*(2*np.arange(d//2)+1)/d
 assert max(abs(.2*(1+np.exp(-1j*k*d))))<1e-14
 print('nodes',d,-2*np.cos(k))
print('FINAL',len(rows),np.nanmax(np.array(rows)[:,:6],axis=0))
N=128;g=.2
for d1,d2,J1,J2 in [(6,10,1.,1.),(6,10,1.,.72),(10,14,.8,1.2)]:
 H=lil_matrix((1+2*N,1+2*N));B=np.zeros(1+2*N);B[0]=1
 for a,(d,J) in enumerate([(d1,J1),(d2,J2)]):
  ids=1+a*N+np.arange(N)
  H[ids,1+a*N+(np.arange(N)+1)%N]=-J
  H[1+a*N+(np.arange(N)+1)%N,ids]=-J
  for l in [0,d]:H[0,ids[l]]=g;H[ids[l],0]=g
  B[ids[1:d:2]]=g/J*(-1.)**np.arange(d//2)
 H=H.tocsr();residual=np.linalg.norm(H@B);assert residual<1e-14
 B/=np.linalg.norm(B);y=np.zeros_like(B);y[0]=1
 states=expm_multiply(-1j*H,y,start=0,stop=24,num=241,traceA=0.)
 err=max(abs(states@B-B[0]));assert err<1e-12
 pred=1/(1+g*g*(d1/(2*J1**2)+d2/(2*J2**2)))
 assert abs(B[0]**2-pred)<1e-14
 print(d1,d2,J1,J2,residual,err,pred,abs(states[-1,0])**2)
~~~

## Manager handoff / next step

Calibrate each waveguide dispersion, contact spacings and complex amplitudes independently. Prepare a central impulse, measure complex return and both frequency-resolved guide actions with contact current and interaction energy. A calibrated single-contact reference distinguishes local interference darkness from suppression of the common source; both-dark balanced pair contacts plus center resonance can support a compact embedded eigenmode of specified weight. Detune one contact amplitude to lift its local null and remove that embedded mode at E=0; change spacing to move the null by the ordinary cosine band relation. No prime-selective frequencies emerge; do not mistake dark lines or persistent return for a universal arithmetic law. Model is linear, lossless, finite-range and investigator-selected; actual reciprocal moving contacts, nonlinear redistribution, laboratory validation, continuum and independent audit remain open. The mismatched-dispersion matched-frequency identity is analytic, not directly interpolated in the numerical test. Retire further static contact/amplitude sweeps; next distinct test, if manager approves, whether a moving distributed contact can dynamically maintain joint dark conditions under conserved reciprocal work without tuning its path, avoiding PCT49's moving point-contact lane. No old research or schedules changed. No user notification.
