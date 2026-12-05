# P-I81 — geometry-dependent nonuniform reciprocal channel threshold (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-support limit; local experiment executed; independent audit requested. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD acc7b80d977c2112efd46e43a0869478be0d9b5e (M81 audits I80 and assigns geometry-dependent threshold), manuscript a33c571f, I80 73ce7c4975643161966762cafd14fbdbb64c63e1. CI summary 53f61e2a reports PASS on 119df0a, not replay of this result. Targeted historical conversation retrieval found earlier prime-network delay statistics, barrier half-threshold and phase controls, not this unencoded two-band crossover; partial historical/auxiliary retrieval, no literature priority claim. I80 fixed-coupling threshold conditional; here derive lack of uniformity in a distinct two-mode model.

## Reciprocal model and proof

H/J=K tensor I + diag(0,Delta) + g f_j sigma_x, K=2-S-S†, real finite support f, 0<Delta<4, g>0. J hopping energy, time hbar/J, spacing ell. Time-independent bounded self-adjoint Hamiltonian conserves norm and energy; constant energy shift makes positive if necessary. Two-mode waveguide, not I80 oscillator compression: diagonal-free coupling is an assumption. Unit ground amplitude incoming, Delta<E<4, v_n=2 sin k_n with E=n Delta+2-2 cos k_n, n=0,1; physical speed ell J v_n/hbar. Excited band opens at Delta. No arithmetic inputs.

G_n(j,l)=exp(i k_n |j-l|)/(i v_n), F=diag(f), e_j=exp(i k_0 j). Outgoing equations p=e+g G_0 F q, q=g G_1 F p. Rescale Q=g q and take g->0 at fixed y=v_1/g²>0. E-Delta~g^4 y²/4, k_1=arcsin(g²y/2) on lower edge. G_0->G_*, g² G_1->11^T/(iy). Limiting equations p=e_*+G_* F Q, Q=1 f^T p/(iy). Define a=f^T e_*, L=f^T G_* f, A=|a|²/v_*, v_*=2 sin k_*, k_*=acos(1-Delta/2). Real f gives Im L=-A exactly from cosine kernel. Thus iy-L never vanishes at y>0. Eliminate p; rank-one system invertible; continuity of finite matrix inverse gives Q->1 a/(iy-L), p->e_*+G_*f a/(iy-L), uniformly on compact y intervals in (0,infinity), not in growing support or y->0.

Outgoing conversion fraction v_1/v_0 (|q_left|²+|q_right|²), also common-energy flux fraction for stationary scattering at nonzero E, has limit

  P(y)=2 y A/[(Re L)²+(y+A)²].

For A>0 derivative sign |L|²-y²; peak y=|L|, Pmax=A/(|L|+A)<=1/2 with equality iff Re L=0. A=0 gives zero at each fixed y>0, not uniform darkness. Geometry enters via on-shell Fourier overlap and real rescattering. Physical detuning scale J g^4 |L|²/4, not a logarithmic clock. Point f=1 exact P=2 v_1 g²/v_0 /(v_1+g²/v_0)², so arbitrarily weak coupling transfers half the flux at appropriate detuning. Fixed-g edge approach yields square-root suppression, whereas shrinking g^4 window yields nonzero limit: noncommuting limits. Add excited diagonal shift g d at point: exact denominator becomes (v_1+g²/v_0)²+g²d²; at d=1 along same window conversion O(g²)->0. I80 positive diagonal term cannot simply be omitted.

## Executed controls and receipt

Local Python/NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/i81.py, exit 0. Delta=1.1, nine L2-normalized profiles (point, adjacent pair, power-law exponents 1 and 2, golden geometric, four seeded signed random), g=.08,.04,.02,.01,.005, y/|L|=.25,.5,1,2,4; five positive diagonal point controls. 230 paired complex linear solves (460 solves), Green and finite-device outgoing matching. All assertions passed. Max flux discrepancy 5.773159728050814e-15; max absolute scaled-device matching discrepancy 2.653269408063606e-10; max final-grid limit discrepancy 5.741488470989431e-6.
Predicted peak / computed at g=.005,y=|L|: point .5/.5, pair .4598884302/.4598892064, power1 .1615056383/.1615034199, power2 .2980216889/.2980192194, golden .3141154188/.3141161092, random0 .4976247137/.4976242808, random1 .4366535999/.4366478585, random2 .3874989582/.3874949906, random3 .0494017092/.0494016393. Diagonal point control .0039805910 -> .00001567349 as g falls .08 -> .005. y chosen from independently computed L, not fitted output.

Physical discriminator: calibrate J, Delta, g, f and diagonal detuning; launch narrow ground-branch packets, measure branch-resolved integrated outgoing flux in matched leads. Bandwidth o(Jg^4) and long observation time relative to hbar/(Jg^4); compare equal-norm point and distributed profiles and detuning order Jg. Require independent phase/overlap and edge calibration. No time-domain packet integration, hardware data, certified numerical enclosures, independent CI replay or autonomous profile assembly. Fixed gap, finite support, real reciprocal coupling, identical leads, monochromatic limit essential. Investigator-selected parameters and narrow energy window limit inference. No distinctive golden or arithmetic selection, no broader RH falsification.

## Exact local replay
~~~python
import numpy as np
from math import sqrt
rng=np.random.default_rng(811205)
phi=(1+sqrt(5))/2
profiles={'point':[1.], 'two-site':[1.,1.], 'power1':np.arange(1,7.), 'power2':np.arange(1,7.)**2, 'golden':phi**(-np.arange(6.))}
for j in range(4): profiles['random'+str(j)]=rng.uniform(-1,1,6)
profiles={k:np.asarray(f)/np.linalg.norm(f) for k,f in profiles.items()}
gap=1.1
kstar=np.arccos(1-gap/2); vs=2*np.sin(kstar)
def limit(f):
 j=np.arange(len(f)); a=f@np.exp(1j*kstar*j); L=f@np.exp(1j*kstar*abs(j[:,None]-j[None,:]))@f/(1j*vs)
 A=abs(a)**2/vs; assert abs(L.imag+A)<1e-13
 return A,L

def solve(f,g,y,d=0.):
 n=len(f);j=np.arange(n);v1=g*g*y;k1=np.arcsin(v1/2);E=gap+4*np.sin(k1/2)**2
 k0=np.arccos(1-E/2);v0=2*np.sin(k0); dist=abs(j[:,None]-j[None,:]); I=np.eye(n)
 G0=np.exp(1j*k0*dist)/(1j*v0);G1s=np.exp(1j*k1*dist)/(1j*y) # g^2 G1
 # Q = g q; diagonal excited shift is g*d at all support sites
 mat=np.block([[I,-G0*f],[-G1s*f,I-G1s*(d/g)]])
 b=np.r_[np.exp(1j*k0*j),np.zeros(n)];p,Q=np.linalg.solve(mat,b).reshape(2,n)
 r0=(f*Q)@np.exp(1j*k0*j)/(1j*v0);t0=1+(f*Q)@np.exp(-1j*k0*j)/(1j*v0)
 leakage=y/v0*(abs(Q[0])**2+abs(Q[-1])**2)
 flux=abs(r0)**2+abs(t0)**2+leakage
 # Independent finite-device lead matching with rescaled unknowns
 K=np.diag(np.full(n,2.))-np.diag(np.ones(n-1),1)-np.diag(np.ones(n-1),-1)
 B0=(E*I-K).astype(complex); B1=(E*I-K-(gap+g*d)*I).astype(complex)
 for B,k in [(B0,k0),(B1,k1)]: B[0,0]+=np.exp(1j*k);B[-1,-1]+=np.exp(1j*k)
 B=np.block([[B0,-np.diag(f)],[-g*g*np.diag(f),B1]])
 src=np.zeros(2*n,complex);src[0]=1j*v0
 p2,Q2=np.linalg.solve(B,src).reshape(2,n)
 err=max(np.max(abs(p-p2)),np.max(abs(Q-Q2)))
 return leakage,abs(flux-1),err

maxflux=maxerr=0.; rows=[];count=0
for name,f in profiles.items():
 A,L=limit(f); assert A>1e-5
 ys=abs(L)*np.array([.25,.5,1.,2.,4.]); errors=[];peaks=[]
 for g in [.08,.04,.02,.01,.005]:
  diff=[];obs=[]
  for y in ys:
   F,fl,er=solve(f,g,y);pred=2*y*A/(abs(L.real+1j*(y+A))**2)
   maxflux=max(maxflux,fl);maxerr=max(maxerr,er);diff.append(abs(F-pred));obs.append(F);count+=1
  errors.append(max(diff));peaks.append(obs[2])
 assert errors[-1]<.002 and errors[-1]<errors[0]/30,(name,errors)
 rows.append((name,A,L.real,A/(abs(L)+A),peaks[-1],errors[-1]))
# detuned diagonal control point, exact expression
f=profiles['point']; vals=[]
for g in [.08,.04,.02,.01,.005]:
 y=1/vs;F,fl,er=solve(f,g,y,d=1.);v1=g*g*y; E=gap+4*np.sin(np.arcsin(v1/2)/2)**2;v0=2*np.sin(np.arccos(1-E/2));pred=2*v1*g*g/v0/((v1+g*g/v0)**2+g*g)
 assert abs(F-pred)<1e-12
 maxflux=max(maxflux,fl);maxerr=max(maxerr,er);vals.append(F);count+=1
assert vals[-1]<vals[0]/100 and maxflux<1e-10 and maxerr<1e-7
for r in rows: print(r)
print('diagonal control',vals,'pairs',count,'maxflux',maxflux,'max matching discrepancy',maxerr)
~~~

RESUME HERE: manager audit requested for outgoing sign, rank-one singular limit, peak and diagonal control. Next derive whether a native reciprocal geometry suppresses O(g) excited diagonal shift by symmetry without tuning while retaining overlap. Distinguish fixed profiles from autonomous geometry. P1/G1 OPEN. No user notification warranted. Earlier records preserved.
