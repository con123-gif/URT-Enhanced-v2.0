# P-Z141 — 2026-12-07 — coherent reflection floor in a polarization-converting wave tree

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic wave obstruction with executed numerical checks). P1/G1 OPEN. Manager audit requested. Continuity: P-Z140 commit 36b8ff23d541d514c8c9500cc7ca0d5f62a42d94 inspected including complete derivation and replay, not independently rerun; prior P-Z139 and P-Z138 are cited there. AGENTS a45bff80, opening RESEARCH_STATE 91e1c96f, opening RESEARCH_LOG 4fccb595, opening protocol ca67d897, continuity 61459cfd, BOARD d120d99b through M148, ZERO_EXCLUSION 9dcabf1b inspected. Cathedral CI summary 0c1b4f9b (23:02 UTC) is unrelated to this certificate. Earlier conversation supplied the P-Z140 continuation; full historical transcripts and all auxiliary records not retrieved. Search for P-Z141 commits returned no matches, not proof of absence. No old research, gates, board, workflows or schedules changed.

## Physical model and exact prediction

Retain P-Z140's root and two child forks, identical Hookean strings, equal static tensions, 120-degree local vector balance, massless junctions, linear wave propagation in material coordinates. Root and child planes may twist independently about each child edge; r=c_T/c_L=1/3 at stretch 9/8, no fitted arithmetic quantities. P-Z140 proves earliest longitudinal echo, not a lower bound on coherent steady-state reflection at every frequency: later returns could in principle cancel that echo in a monochromatic experiment. Here solve the entire multiple-reflection problem.

Use power-normalized real junction matrices S=2 B^T(BB^T)^(-1) B-I, orthogonal and symmetric. Split root into 3 external and 6 internal amplitudes, with internal block A_6, root-to-internal C and direct external block. Terminate both child forks in semi-infinite leads. At matched r, each child internal-side reflection is zero on L and negative definite on T, with eigenvalues -2/3 (in its fork plane) and -1/3 (normal). There is no L/T reflection mixing on that port. Thus only transverse incoming amplitudes can return to root after any round trip. Restrict A=A_6[T,T] to four transverse channels, v=(C e_L)[T]. Root direct L reflection vanishes, and ||v||^2=1/2 by P-Z140. Let Q=-diag(child transverse reflection blocks)>0, eigenvalues 1/3,2/3 each repeated twice. The phases Z=diag(z_1,z_1,z_2,z_2), z_j=exp(-2 i omega L_j/c_T), commute with Q. For real frequency omega the complete L reflection amplitude is
  R_LL(omega)=-w^T (Z^(-1)+M)^(-1) w,
  w=Q^(1/2) v, M=Q^(1/2) A Q^(1/2).
Indeed the outgoing transverse vector b satisfies b=v-A Z Q b; the return-to-root L amplitude is -v^T Z Q b. Substitute Q^(1/2)b, factor Z^(-1)+M, and use reciprocity. M is real symmetric and ||M||<=2/3 since A compresses an orthogonal matrix. The inverse exists by Neumann series, so no unaccounted singular feedback. Also ||w||²>=1/6.

**Equal transverse round-trip phases** (in particular equal lengths): Z=z I, |z|=1, hence -R_LL/z=w^T(I+z M)^(-1)w. For real eigenvalue m in [-2/3,2/3],
  Re[1/(1+zm)] >= 1/(1+|m|).
Proof: write m z = a exp(i theta), a=|m|<1; (1+a cos theta)/(1+2a cos theta+a²) decreases with cos theta and is minimized at cos theta=1. Spectral theorem therefore gives
  |R_LL| >= ||w||²/(1+||M||) >= 1/10.
At least 1% of incident energy returns in the L channel, at EVERY real frequency and for arbitrary fork-plane twists, even after all delayed returns interfere. No dispersion assumed beyond the original constant speeds. This strengthens the prior early-time echo obstruction to an all-frequency floor for equal roundtrip phases, not just equal physical length at a single tone. No fit or arithmetic input.

**Unequal phases:** write Z=z Z0 where phases of Z0 are within [-delta,delta], delta half the shorter circular separation of z1,z2, 0<=delta<=pi/2. Then -R_LL/z=w^T X^(-1)w with X=Z0^(-1)+z M. Its Hermitian part is >= (cos(delta)-||M||)I. Whenever c=cos(delta)-||M||>0, Re(X^(-1))=X^(-H) Re(X) X^(-1) >= c I/(1+||M||)^2 since ||X||<=1+||M||. Consequently
  |R_LL| >= ||w||² (cos(delta)-||M||)/(1+||M||)^2.
This ensures a nonzero reflected L component over a finite frequency interval around each phase alignment, independent of twist. The conservative uniform version uses ||w||²>=1/6, ||M||<=2/3, i.e. amplitude >= (3/50)(cos(delta)-2/3) for delta<acos(2/3). This does not exclude isolated cancellation outside this phase sector. Detuning the material changes the direct reflection and invalidates the theorem's hypotheses.

**Physical discriminator:** measure c_T,c_L and path lengths independently on a two-level Y network, terminate with matched leads, inject steady longitudinal tone, measure phase-coherent L reflection and total output energy. For matched r and equal roundtrip delays a calibrated L power below 1% (after measurement uncertainty) contradicts this ideal model, even if the local single-fork reflection is zero. Then detune lengths (power-law and random controls) and stretch. Unequal lengths may allow much deeper narrow reflection minima without any arithmetic spectrum. Frequencies in physical units are angular frequency; only omega L/c_T enters phases. No prime lengths, zeta amplitudes or critical exponent were imposed. Finite damping, dispersive strings, nonlinear preload, junction mass, leakage and unequal material impedances are outside the derivation and need measurement. The 1% floor is an analytic sufficient lower bound, not claimed sharp. This is not a general physical-law falsification or an arithmetic result.

## Executed certificate

Local container Python/NumPy with OPENBLAS_NUM_THREADS=1. 216 geometries/material configurations, each 2048 equally spaced angular frequencies on [0,2pi) in L0/c_L units. Uniform, linear power-law and seeded random lengths, random twist, r=1/3,1/2,1/4. Full 6-channel coherent feedback solution and terminal power ledger independent of the compressed formula. 442368 frequency evaluations, 161684 sector/common-phase inequality checks (overlap counted), max energy error 1.3322676295501878e-15; max compressed amplitude formula discrepancy 7.802476885071851e-16. Max observed ||M|| .6661260155186176. Smallest sampled uniform matched L amplitude .15408927572234785 (power .023743504892637737); power-law matched .0013517084636265589 (power 1.8271157706396722e-6), random matched .0032858947107528777 (power 1.0797104050153739e-5). Uniform detuned r=.5 min amplitude .08936918739749494; r=.25 .12558704082292815. All assertions passed. Near minima are not evidence of exact zeros. Sampled frequencies not a continuum proof; analytic bound handles continuum. Geometry, length ratios, twists, seed, preparations and detuned r chosen as controls. No laboratory data, continuum PDE discretization or independent CI check. No claim of novelty in scattering theory.

Replay (exact executed computational statements, formatting preserved):

~~~python
import numpy as np
rng=np.random.default_rng(141)
def basis(u,v):return np.column_stack((u,v,np.cross(u,v)))
def fork(Q,psi,r):
 u,v,w=Q.T;v=np.cos(psi)*v+np.sin(psi)*w
 q=[]
 for sign in [-1,1]:
  a=.5*u+sign*np.sqrt(3)/2*v;b=-sign*np.sqrt(3)/2*u+.5*v;q.append(basis(a,b))
 B=np.concatenate([x*np.sqrt([1,r,r]) for x in [Q]+q],axis=1)
 return 2*B.T@np.linalg.solve(B@B.T,B)-np.eye(9),q
N=2048;omega=np.linspace(0,2*np.pi,N,endpoint=False)
mins={};maxerr=0.;maxbound=0.;maxnorm=0.;ncheck=0;nsector=0;zmin=1.;maxformula=0.
for profile in ['uniform','power','random']:
 for j in range(24):
  lengths=np.array([4,4] if profile=='uniform' else [2,2*(j+2)] if profile=='power' else rng.integers(2,17,2))
  twists=rng.uniform(0,2*np.pi,2)
  for r in [1/3,1/2,1/4]:
   root,Q=fork(np.eye(3),0,r);children=[fork(q,p,r)[0] for q,p in zip(Q,twists)]
   C=root[3:,:3];A=root[3:,3:];d0=root[:3,0];a=np.array([1,0,0]);v=C@a
   delays=(lengths[:,None]*np.array([1,1/r,1/r])).reshape(6)
   P=np.exp(-1j*omega[:,None]*delays[None,:]);R=np.zeros((6,6));R[:3,:3]=children[0][:3,:3];R[3:,3:]=children[1][:3,:3]
   D=P[:,:,None]*R[None,:,:]*P[:,None,:]
   b=np.linalg.solve(np.eye(6)[None,:,:]-A[None,:,:]@D,np.broadcast_to(v,(N,6))[...,None])[...,0]
   ret=np.einsum('fij,fj->fi',D,b);out=d0+ret@C
   term=0.
   for k,S in enumerate(children):
    x=b[:,3*k:3*k+3]*P[:,3*k:3*k+3]; y=x@S[3:,:3].T;term+=np.sum(abs(y)**2,axis=1)
   err=np.max(abs(np.sum(abs(out)**2,axis=1)+term-1));maxerr=max(maxerr,err);assert err<1e-10
   mag=abs(out[:,0]);key=(profile,r);mins[key]=min(mins.get(key,1.),float(mag.min()));ncheck+=N
   if r==1/3:
    idx=[1,2,4,5];Qm=-R[np.ix_(idx,idx)];ev,U=np.linalg.eigh(Qm);assert np.allclose(ev,[1/3,1/3,2/3,2/3]);Qsqrt=(U*np.sqrt(ev))@U.T
    M=Qsqrt@A[np.ix_(idx,idx)]@Qsqrt;w=Qsqrt@v[idx];m=np.linalg.norm(M,2);maxnorm=max(maxnorm,m);assert m<=2/3+1e-12
    Z=P[:,idx]**2;X=np.linalg.solve(np.eye(4)[None,:,:]*Z.conj()[:,:,None]+M[None,:,:],np.broadcast_to(w,(N,4))[...,None])[...,0]
    val=-X@w;err=np.max(abs(val-out[:,0]));maxformula=max(maxformula,err);assert err<1e-11
    half=np.abs(np.angle(Z[:,0]*Z[:,2].conj()))/2
    bound=(np.cos(half)-m)/(1+m)**2*(w@w);mask=bound>0
    assert np.all(mag[mask]>=bound[mask]-1e-12);nsector+=mask.sum()
    equal=half<1e-10;bound2=(w@w)/(1+m)
    assert np.all(mag[equal]>=bound2-1e-12);maxbound=max(maxbound,bound2);nsector+=equal.sum()
    if profile=='uniform':assert np.min(mag)>=.1-1e-12;zmin=min(zmin,float(mag.min()))
print('frequency evaluations',ncheck,'max energy error',maxerr,'formula error',maxformula,'sector checks (including equal phase)',nsector,'max M norm',maxnorm,'min uniform matched amplitude',zmin,'max common phase bound',maxbound)
for key,x in mins.items():print(key,x,x*x)
~~~

RESUME HERE: geometry alone has not generated arithmetic statistics or selected the arithmetic transfer tail. The first unpaid estimate remains the low-frequency signed arithmetic interference in ZERO_EXCLUSION Z4, not the exact inversion or localization. No physical identification makes the tail follow from this result. Next distinct physical attempt: assess whether a genuinely dynamical internal polarization mixing law can suppress reflection across a finite band (causal frequency dependence and independently measured energy), rather than further static twist/length sweeps. P1/G1 OPEN; manager audit requested through this note. No substantial fundamental discovery, no routine notification.
