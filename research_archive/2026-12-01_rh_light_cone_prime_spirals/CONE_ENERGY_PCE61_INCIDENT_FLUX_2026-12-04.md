# PCE61 — incident-wave detection without rotor activation
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified graph and lead); P1/G1 OPEN. Manager audit requested. Prior PCE60 commit 203cec7d7511e12e355b0b494ed9882a60bbda42, exact file read; AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf, CONE_ENERGY 66f5f61a, BOARD db127a7e (M65 tail) read. User's separate lane supersedes Cathedral queue/registry changes. Prior conversations available in current run context for PCE51–60; earlier full transcripts and auxiliary archives incompletely recovered. No claim of literature novelty. No routine notification.

## Exact physical distinction: dark to torque, bright to coherent scattering
PCE60 established boundary flux quench cost per unit action O(L^-3) for the radial ground state of the binary tree with sibling chords. That does not imply poor detectability by propagating waves. Attach a single semi-infinite tight-binding lead at root, with hopping 1 and lead diagonal g=1/2 in adjacency A; keep the native tree J=1/sqrt(2), chord strength g and root diagonal zero. H=-a* A(theta)a+sum p_e²/(2I_e), i adot=-A a, theta'=p/I, p'=-2g_e Im(conj(a_u)exp(i theta_e)a_v). Time and energy in PCE60 units; all I_e positive. Add lead hopping and onsite to H, no time-dependent drive. Start with wave entirely in the lead and all momenta zero; phase configurations either all zero or all last-shell chords pi, all others zero. No prepared nonzero shell amplitudes.

Exact invariant: the subspace of radial waves in the tree (equal amplitudes on each shell), arbitrary lead wave, and shell-uniform real chord signs with p=0 is invariant under the full coupled nonlinear equations. A preserves the radial space because each sibling pair has identical amplitudes, root drive is symmetric, and each parent has two children; torque vanishes since conj(a_u)a_v=|a_u|² and e^(i theta_e)=±1. ODE uniqueness (finite lead), or bounded adjacency unitary evolution extended to the semi-infinite lead, proves the claim, independently of heterogeneous inertias. Hence an incoming root wave cannot change any such flux configuration at any amplitude in this model; it CAN detect the configuration through coherent reflection. This is not a claim for nonsymmetric incidence or arbitrary phases.

Radial reduction is a one-dimensional chain j=...,-1,0,...,L with hopping 1. For an auxiliary matched-root control add diagonal g at j=0; native root remains zero. With E=g+2cos k, 0<k<pi, Hamiltonian frequency is -E and group velocity +2sin k for incident exp(ik j). At the far terminal j=L, diagonal g+d, the open-end condition is equivalent to a_(L+1)=d a_L. A wave at the end a_j=exp(ik(j-L))+r_d exp(-ik(j-L)) has
r_d=(d-exp(ik))/(exp(-ik)-d), |r_d|=1.
For unflipped and flipped respectively d=0,-2g=-1, r_0=-exp(2ik), r_-1=-exp(ik). At the matched root reference the reflection coefficient is R_d=exp(2ikL)r_d. Thus
|R_-1-R_0|=2 sin(k/2), independent of L.
No arithmetic frequencies, no flux amplification fit. A reflected intensity-only measurement sees no difference in the ideal one-port stationary case (both unit modulus), whereas an interferometric phase-sensitive measurement does. At k=pi/2 the normalized complex-amplitude difference is sqrt(2); this is not a reflected energy difference. For an incoming packet in the scattering continuum the two phase transfer functions give different outgoing packets. The exact monochromatic result is sufficient for the falsifiable discriminator; no claim about completeness of all scattering channels is needed.

Native root impedance mismatch cannot destroy this depth-uniform contrast on compact interior momentum intervals. For each terminal condition choose a real standing solution with a_L=1 and ghost a_(L+1)=d, propagate backward. At the matched interface express a_j=C exp(ikj)+conj(C)exp(-ikj), j<=0. C=(a_-1-exp(ik)a_0)/(exp(-ik)-exp(ik)), nonzero, R=conj(C)/C. Restoring root diagonal zero adds g a_0 to a_-1 while leaving a_0 unchanged. Thus C'=C+g a_0/(exp(-ik)-exp(ik)), and |C'|<= (1+g/sin k)|C|. The real shear on (a_0,a_-1) has determinant one, hence preserves the Wronskian of the two terminal solutions. Explicitly |R_1-R_0|=|a_0^(0)a_-1^(1)-a_-1^(0)a_0^(1)|/(2 sin k |C_0 C_1|); replacing C by C' leaves numerator invariant. Consequently native
|R_flip-R_unflip| >= 2 sin(k/2)/(1+g/sin k)^2 >0
uniformly in L at each fixed interior k. No statement uniform at band edges. In physical units the matched bulk round-trip delay is approximately 2L/(2sin k) in hopping time units for a narrow packet; the exact phase difference is -k, while native root reflections add multiple returns. Passive observation requires waiting for returned radiation, not a superluminal readout. No total energy transfer into the rotor occurs in these exact configurations.

This separates three observables: ground-state quench energy tends to zero, an incident coherent wave's reflection contrast need not vanish, and the rotor torque is identically zero. So small positive energy cost cannot be used to conclude poor coherent detectability or spontaneous flux creation. At fixed action in an independently prepared lead packet the signal is not limited by the ground-state boundary occupation. This does not prove that physical RH or prime-log spectra arise. The constant-hopping example is an ordinary graph scattering effect, not a fundamental discovery or decisive broad falsification. The previous defect is still prepared; only the probing wave is independent.

## Executed local certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce61.py. 30 stationary depth/momentum comparisons L=4..1024; maximum matched formula error 1.35010e-12; minimum measured native contrast 0.04231533; all unitary and analytic lower-bound assertions passed. 40 radial finite-lead evolutions (five depths, four controls, two masks); initial packet support entirely in lead. At L=128 sampled returning lead complex difference norm: constant native 1.3305358816, matched 1.4142135624, inverse-square shell strengths 0.0001059922, seeded random shell strengths 1.0926393521. Minimum lead occupation across two masks at that snapshot respectively .94433205, ~1, .90979454, .80135838; no assumption that all echoes have returned. The power-law control changes local terminal strength, so its diminishing readout is not evidence of a depth law for fixed terminal strength. Random control is shellwise (radial symmetry retained), not independently random bond phases or an Anderson-localization study. 18 full native graph+lead DOP853 integrations L=3,5,7 (constant, inverse-square, random; paired masks; same inertia and incident preparation within each pair). All assertions passed. Full constant contrasts 1.61480244,1.50429476,1.44059401; power .29862580,.09524399,.04326114; random 1.40789162,1.55070730,1.10525115. Maximum dark-sector error 3.72948e-15, final full-vs-radial propagation norm error 1.77558e-9, absolute energy drift 3.79260e-10, wave action drift 3.51945e-10. Finite leads and snapshots are numerical approximations; exact infinite-lead bound above is analytic, not extrapolated from numerics. No CI or independent laboratory validation claimed. Parameters, preparation, controls and observation times investigator-selected without fitting.

Physical discriminator: build an equal-hopping branched resonator tree with coherent root port, phase-controlled sibling links, calibrated rotor coupling, and fixed action incident pulses. Prepare the two terminal phase masks before releasing the rotors. Interferometrically compare reflected complex amplitudes near interior k; simultaneously measure rotor angular velocity and energy. At matched root k=pi/2 the ideal normalized reflected amplitude contrast is sqrt(2) despite zero rotor energy and a separate O(L^-3) ground-state quench cost; native mismatch has above positive bound. Vary depth, wave frequency and terminal strength independently; compare random shell detunings and decreasing couplings. Loss, finite bandwidth, broken shell symmetry, imperfect phases, port loading, disorder, loop phase implementation, and noise could invalidate ideal predictions. No assertion of experimental feasibility at exponential site count.

Exact executed code:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
rng=np.random.default_rng(611204); g=.5; J=1/np.sqrt(2)
def reflect(k,gl,flip,root=0.):
    E=g+2*np.cos(k); L=len(gl); d=np.r_[root,gl].copy(); d[-1]*=(-1 if flip else 1)
    nxt=0.; cur=1.
    for v in d[::-1]: nxt,cur=cur,(E-v)*cur-nxt
    a0=nxt; am=cur
    return (np.exp(-1j*k)*a0-am)/(am-np.exp(1j*k)*a0)
err=0.; mins=1.; n=0
for L in (4,16,64,256,1024):
 for k in (.25,.6,1.1,np.pi/2,2.2,2.8):
  a=reflect(k,np.full(L,g),0,g); b=reflect(k,np.full(L,g),1,g)
  e=max(abs(a+np.exp(2j*k*(L+1))),abs(b+np.exp(1j*k*(2*L+1))))
  err=max(err,e); assert e<1e-10
  a=reflect(k,np.full(L,g),0); b=reflect(k,np.full(L,g),1)
  lo=2*np.sin(k/2)/(1+g/np.sin(k))**2
  assert abs(a-b)>=lo-1e-10 and abs(abs(a)-1)<1e-12 and abs(abs(b)-1)<1e-12
  mins=min(mins,abs(a-b));n+=1
print('spectral',n,'matched max error',err,'native min contrast',mins)
def packet(L,gl,root=0):
 M=220; x=np.arange(-M,L+1); z=np.exp(-.5*((x+45)/9)**2+1j*np.pi*x/2)*(x<0);z=z/np.linalg.norm(z)
 t=L+55.; out=[]; es=[]; norms=[]
 for flip in (0,1):
  d=np.r_[np.full(M,g),root,gl].copy();d[-1]*=(-1 if flip else 1)
  ev,U=eigh_tridiagonal(d,np.ones(len(d)-1)); c=U.T@z; w=U@(np.exp(1j*ev*t)*c)
  out.append(w);es.append(np.sum(abs(w[x<0])**2));norms.append(abs(np.linalg.norm(w)-1))
  assert norms[-1]<1e-11
 return np.linalg.norm((out[0]-out[1])[x<0]),min(es),max(norms)
for L in (8,16,32,64,128):
 print('packet',L,'constant native',packet(L,np.full(L,g)),'matched',packet(L,np.full(L,g),g),'power',packet(L,g/np.arange(1,L+1)**2),'random',packet(L,g*rng.uniform(.5,1.5,L)))
maxdark=maxerr=maxH=maxN=0.; contrasts=[]
for L in (3,5,7):
 M=110;N=2**(L+1)-1;ch=np.arange(1,N);par=(ch-1)//2;u=ch[::2];v=ch[1::2];m=len(u);lev=np.floor(np.log2(np.arange(N)+1)).astype(int)
 for kind in ('constant','power','random'):
  gl=np.full(L,g) if kind=='constant' else (g/np.arange(1,L+1)**2 if kind=='power' else g*rng.uniform(.5,1.5,L)); ge=gl[lev[u]-1]; I=rng.uniform(.5,2,m)
  x=np.arange(-M,0);z=np.exp(-.5*((x+25)/5)**2+1j*np.pi*x/2);z/=np.linalg.norm(z);a0=np.r_[np.zeros(N),z];end=L+33.; out=[]
  for flip in (0,1):
   th0=np.pi*flip*(lev[u]==L); init=np.r_[a0,th0,np.zeros(m)].astype(complex)
   def rhs(t,z):
    a=z[:N+M];th=z[N+M:N+M+m].real;p=z[-m:].real;e=ge*np.exp(1j*th);b=np.zeros_like(a)
    np.add.at(b,par,J*a[ch]);np.add.at(b,ch,J*a[par]);np.add.at(b,u,e*a[v]);np.add.at(b,v,e.conj()*a[u]);b[N:]+=g*a[N:];b[N:-1]+=a[N+1:];b[N+1:]+=a[N:-1];b[0]+=a[-1];b[-1]+=a[0]
    return np.r_[1j*b,p/I,-2*np.imag(a[u].conj()*e*a[v])]
   sol=solve_ivp(rhs,(0,end),init,method='DOP853',rtol=2e-10,atol=2e-12,t_eval=np.linspace(0,end,101));assert sol.success
   a=sol.y[:N+M];th=sol.y[N+M:N+M+m].real;p=sol.y[-m:].real
   dark=max(np.max(abs(th-th0[:,None])),np.max(abs(p)),np.max(abs(a[u]-a[v])));maxdark=max(maxdark,dark);assert dark<1e-8
   H=np.sum(p*p/(2*I[:,None]),axis=0)-2*J*np.sum(np.real(a[par].conj()*a[ch]),axis=0)-2*np.sum(ge[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0)-g*np.sum(abs(a[N:])**2,axis=0)-2*np.real(np.sum(a[N:-1].conj()*a[N+1:],axis=0)+a[0].conj()*a[-1]); maxH=max(maxH,np.max(abs(H-H[0])));maxN=max(maxN,np.max(abs(np.sum(abs(a)**2,axis=0)-1)))
   d=np.r_[np.full(M,g),0.,gl];d[-1]*=(-1 if flip else 1);ev,U=eigh_tridiagonal(d,np.ones(len(d)-1));target=U@(np.exp(1j*ev*end)*(U.T@np.r_[z,np.zeros(L+1)]));full=np.r_[target[M:][lev]/np.sqrt(2.**lev),target[:M]];e=np.linalg.norm(a[:,-1]-full);maxerr=max(maxerr,e);assert e<1e-7;out.append(a[N:,-1])
  contrast=np.linalg.norm(out[0]-out[1]);contrasts.append(contrast);print('full',L,kind,contrast)
assert maxH<1e-8 and maxN<1e-8 and max(contrasts)>1
print('native cases',2*len(contrasts),'max dark',maxdark,'radial error',maxerr,'energy drift',maxH,'norm drift',maxN)
~~~

RESUME HERE: coherent scattering can distinguish static macroscopic flux defects with vanishing ground-state energy cost, but symmetric root incidence cannot excite them at all. Next distinct question: analyze whether a small physical symmetry-breaking local port gives a depth-uniform rotor excitation channel, or a precise tradeoff between returned phase contrast and signed angular momentum transfer. Do not repeat fixed-mask sweeps. No schedule changes, old file edits, or manager-board edits.
