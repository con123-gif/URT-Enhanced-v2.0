# PA39 — 2026-12-03 — M39 audit, compact-pulse threshold cancellation order

Internal manager handoff. Sources read: AGENTS 8db0201d, continuity 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897, BOARD M39 65c0c9fb6d467b879a1380f2c9de9efd353c75ba, AUDIT e667c91f, PA38, MANUSCRIPT 6adda91d, OBLIGATIONS c77915a9, CERTIFICATION e3590e87583a892b32fedea9d35ab6f44ca2f0d6. Conversation recovery found M39 and the older C21 Coulomb result. C21 already established matching threshold strengths, and exact zero for its exponential ground-state probe; M39 is a compact-pulse KG generalization, NOT first discovery of matched strengths or dark threshold. C21's ground-state preparation eliminates all other states, whereas the compact pulse below has a finite-order zero at the threshold and retains other spectral weights. Full historical transcripts/auxiliary notes not recovered. DLMF https://dlmf.nist.gov/33.2 consulted for normalization. No literature-priority claim.

## M39 independent review — ACCEPT scoped analytic pure-Coulomb result; PARTIAL native numerics

For H=1+h, h=-d²/dx²-2M/x, 0<M<1, Dirichlet regular origin, H>=1-M²>0. Wave energy is (||u_t||²+<u,H u>)/2, conserved by the self-adjoint evolution. Spectral projectors commute with H; zero initial displacement and normalized initial velocity F gives energy fraction ||P_B F||² exactly, not the detector amplitude or survival probability. For the real regular solution g_E with g_E(0)=0,g_E'(0)=1, g_0=sqrt(x/(2M)) J1(2sqrt(2Mx)). The derivative at zero of the normalized Laguerre bound solution is 2 M^(3/2)/n^(3/2) as in M39. Its exact spectral weight is 4M³ n^-3 |<F,g_E>|² at E=-M²/n². Continuum momentum normalization sqrt(2/pi) F_0(-M/k,kx) is correct with energy Jacobian 1/(2k). DLMF C_0² gives the exact energy density 2M |<F,g_E>|²/(1-exp(-2pi M/sqrt(E))) for E>0. Frequency omega=sqrt(1+E) density multiplies by 2omega. Signs, coefficient, finite-gap assumption and preparation normalization accepted. M39's finite-box midpoint cell values are not actual native continuum densities; partial timeout reported there is not a full execution. No independent native EKG replay.

## New scoped prediction — a compact pulse with one canceled moment changes both band exponents

The Volterra equation g_E=x-integral_0^x (x-y)(2M/y+E)g_E(y)dy yields entire dependence on E uniformly on every compact radial interval. Indeed divide by x, and bound the Volterra kernel (x-y)y/x times (2M/y+E) by 2M+R|E| on 0<=y<=x<=R; its iterates are bounded by factorial denominators. For compact F define I(E)=<F,g_E>. If the first nonzero Taylor coefficient I_m is at order m>=0, then I(E)=I_m E^m+O(E^(m+1)); no assertion about existence of a finite first coefficient is needed for the conditional result. Consequently

w_n ~ 4 M^(4m+3) |I_m|² / n^(4m+3);
mu([0,delta]) ~ (2M/(2m+1)) |I_m|² delta^(2m+1);
mu([-delta,0)) ~ (2M/(2m+1)) |I_m|² delta^(2m+1).

Last equality follows by summing n^(-4m-3) from ceil(M/sqrt(delta)); relative endpoint/discreteness error O(sqrt(delta)) for fixed M, Taylor relative error O(delta). Continuum exponential remainder is smaller than any power. No equality of individual bound lines and continuum cells asserted. This is a physical pulse-energy observable and not a theorem about native source modes. No arithmetic input.

For m=1 prepare normalized signed compact F by subtracting a reference pulse to satisfy <F,g_0>=0; independently compute g_1=partial_E g_E|_0, with g_1''+(2M/x)g_1=-g_0 and zero initial data. If I_1!=0, cumulative energy on either side now scales as delta³ rather than delta, and bound line weight n^-7 rather than n^-3. Same eigenvalues, same Hamiltonian. Small preparation error I_0 reintroduces the linear band law below delta~|I_0/I_1|; with real amplitudes continuum/bound smooth envelopes have opposite linear cross terms ±2I_0 I_1 |E|. For bound cumulative windows, the finite-line endpoint error must be separated before attempting to resolve this cross term. No tolerance-independent exact experimental cancellation is assumed.

Controls: H=1-d²/dx²+l(l+1)/x² with regular origin, l=0,1, free and repulsive inverse-square. Delta(k) normalized wave sqrt(2/pi) kx j_l(kx); if <F,x^(l+1)>=0 but J=<F,x^(l+3)>!=0, energy density ~ E^(l+5/2)/pi * |J/[2(2l+3)(2l+1)!!]|². Thus generic free and inverse-square models also shift the threshold exponent by two through pulse selection; baseline exponents differ. Controls have no bound ladder. Randomized signed compact preparations confirm nonuniqueness without fitting. Laboratory analog: fixed calibrated potential and mass gap; use phased actuators to launch two compact velocity profiles, calibrate their relative amplitude by an independently determined regular threshold solution; keep total injected energy fixed and scan equal detuning windows. Observe cubic versus linear energy in the same Hamiltonian, with leakage crossover and finite bound-line resolution accounted for. Actual detector, lab realization and finite-g coupling not tested.

## Executed certificate (local Python/SciPy/mpmath)

Three independently selected masses .23,.55,.79; four compact preparations per mass (one deterministic, three seeded polynomial controls), Gaussian quadrature 64 nodes, regular-solution recurrence 70 coefficients. 48 independent Laguerre line comparisons max relative error .000794295514136234; 36 mpmath Coulomb function continuum comparisons max .0004927230130029603; 36 two-sided integrated bands max .13713143878513545 (discrete endpoint effect, not a numerical error bound); 72 free/inverse-square comparisons max .0017718304240308402. All assertions passed. At smallest delta=6.25e-6 deterministic pulse bound/continuum ratios to cubic prediction: M=.23 (1.0330272482,.9999951205), M=.55 (1.0137139194,.9999948508), M=.79 (1.0095340830,.9999947054). No numerical interval certification; finite tail in bound sums truncated at 100 times first index, exact asymptotic proof independent of this choice. Numerical choices investigator-selected, not fitted to zeta or primes. No laboratory or independent CI.

Reproduction (executed):
~~~python
import numpy as np
from scipy.special import roots_legendre, eval_genlaguerre, j1
from numpy.polynomial.polynomial import polyval
import mpmath as mp
mp.mp.dps=35
z,w=roots_legendre(64); x=2*(z+1); w=2*w
rng=np.random.default_rng(391203)
def dot(a,b): return np.sum(w*a*b,axis=-1)
def norm(a): return a/np.sqrt(dot(a,a))
def g(M,E):
 E=np.asarray(E); a=np.zeros(E.shape+(70,)); a[...,1]=1
 for j in range(68): a[...,j+2]=-(2*M*a[...,j+1]+E*a[...,j])/((j+2)*(j+1))
 return polyval(x,np.moveaxis(a,-1,0))
def derivative(M):
 a=np.zeros(70); b=a.copy(); a[1]=1
 for j in range(68):
  a[j+2]=-2*M*a[j+1]/((j+2)*(j+1))
  b[j+2]=-(2*M*b[j+1]+a[j])/((j+2)*(j+1))
 return polyval(x,b)
base=x*(1-(x/4)**2)**3
max_b=max_c=max_l=max_free=0.; n_b=n_c=n_l=n_free=0
for M in [.23,.55,.79]:
 G=g(M,0); G1=derivative(M)
 assert max(abs(G-np.sqrt(x/(2*M))*j1(2*np.sqrt(2*M*x))))<2e-12
 ref=norm(base); raw=[base*x]+[base*polyval(x/4,rng.normal(size=4)) for i in range(3)]
 for j,r in enumerate(raw):
  F=norm(r-ref*dot(r,G)/dot(ref,G)); I1=dot(F,G1)
  assert abs(dot(F,G))<2e-13 and abs(I1)>1e-4
  for n in [30,60,120,240]:
   E=-M*M/n**2
   u=2*M**1.5/n**1.5*x*np.exp(-M*x/n)*eval_genlaguerre(n-1,1,2*M*x/n)/n
   actual=dot(F,u)**2; predicted=4*M**3/n**3*(E*I1)**2
   er=abs(actual/predicted-1);max_b=max(max_b,er);n_b+=1;assert er<.006
  for k in [.02,.01,.005]:
   u=np.array([float(mp.coulombf(0,-M/k,k*xx)) for xx in x])*np.sqrt(2/np.pi)
   actual=dot(F,u)**2/(2*k); pred=2*M*(k*k*I1)**2
   er=abs(actual/pred-1);max_c=max(max_c,er);n_c+=1;assert er<.006
  for delta in [1e-4,2.5e-5,6.25e-6]:
   lo=int(np.ceil(M/np.sqrt(delta))); ns=np.arange(lo,lo*100); es=-M*M/ns**2
   W=np.sum(4*M**3/ns**3*dot(g(M,es),F)**2)
   es=delta*(z+1)/2
   C=np.sum(w/4*delta*2*M/(-np.expm1(-2*np.pi*M/np.sqrt(es)))*dot(g(M,es),F)**2)
   target=2*M/3*I1**2*delta**3
   er=max(abs(W/target-1),abs(C/target-1));max_l=max(max_l,er);n_l+=1;assert er<.18
  if j==0: print('M',M,'I1',I1,'last bound/continuum band ratios',W/target,C/target)
  for l in [0,1]:
   from scipy.special import spherical_jn, factorial2
   R=x**(l+1); f=norm(r-ref*dot(r,R)/dot(ref,R)); J=dot(f,x**(l+3)); assert abs(J)>1e-4
   for k in [.04,.02,.01]:
    u=np.sqrt(2/np.pi)*k*x*spherical_jn(l,k*x)
    actual=dot(f,u)**2/(2*k)
    pred=k**(2*l+5)/np.pi*(J/(2*(2*l+3)*factorial2(2*l+1)))**2
    er=abs(actual/pred-1);max_free=max(max_free,er);n_free+=1;assert er<.02
print('bound',n_b,max_b,'continuum',n_c,max_c,'band',n_l,max_l,'free/inverse square',n_free,max_free)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped pure Coulomb and control formulas; native spectral measure OPEN. P1/G1 OPEN. This is conventional threshold physics with a specific compact-preparation prediction, not a new fundamental discovery or broad falsification. Manager should credit C21 and avoid further static Coulomb scans. RESUME HERE: audit next independently generated interacting geometry, especially whether dynamic source and detector are both included in the conservation law; no more static gravitational/Coulomb scans. No other files, old gates, workflows or schedules changed. No notification warranted.
