# SC79 — reciprocal reservoir selects detuning geometry, not absolute band action
2026-12-04. Spiral Computation. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear result; P1/G1 OPEN. Manager handoff: no fundamental discovery. Preflight root AGENTS.md, continuity 61459cfd, BOARD fcf94893 (M76), and exact SC78 commit 3995ae53d61f38f4e138ce4fde9c915161010eb2 fetched. SC78 excludes autonomous near-total band concentration at weak coupling in isolated DNLS for broad initial action. M76 concerns repulsive particle shape, not this receiver. Board directs receiver convergence; other specialist auxiliary records and full historical transcripts not recovered, unrelated Cathedral queue/state not inspected under separate-project directive. No old research edited.

## Exact physical prediction
Two periodic channels a,z, with Fourier dispersion w(k)=4-4 sin^4((k-pi)/2) and v(k)=4+b+c(1+cos k). Real reciprocal coupling K>0, onsite Kerr g only in a. In hopping-frequency units J=1, time in J^-1, all w,v,K,g dimensionless for mean total wave action Q=1. Equations i a_dot=w(D)a+K z+g|a|²a, i z_dot=v(D)z+K a. Hamiltonian per site H=sum_k[w|a_k|²+v|z_k|²+2K Re(conj(a_k)z_k)]+g mean|a|^4/2; Q=sum(|a_k|²+|z_k|²) conserved by phase symmetry. Fourier normalization a_k=FFT(a)/N. Initially a=0; z broad with modal actions A_k. No imposed time dependence, no primes or zeta frequencies.

For g=0 each k has an exact 2x2 Hermitian rotation. Set delta=w-v, R=sqrt(K²+delta²/4). Then a action at mode k is A_k (K/R)^2 sin²(Rt), independently of phases. Total transferred action P(t) is bounded for ALL t by sum A_k K²/(K²+delta²/4). Absolute band action B <= initial reservoir action in band; the conditional concentration B/P may approach 1 while P tends to zero. No spontaneous redistribution across k in the linear model.

Continuum limit before K→0: for bounded continuous broad density A(x), positive at the resonant root x0, with detuning delta~d(x-x0)^m, d!=0, finite isolated roots and detuning bounded away from zero off their neighborhoods, the integrated envelope is O(K^(1/m)) per root. At t*=pi/(2K), transferred action from that root is asymptotic to A(x0)(2K/|d|)^(1/m) times integral_R F(y^m)dy, F(u)=sin²((pi/2)sqrt(1+u²))/(1+u²). Proof: rescale x-x0=(2K/|d|)^(1/m)y; F even and bounded by min(1,u^-2); local comparability of detuning gives integrable domination min(1,C|y|^-2m); outside roots contribution O(K²). Constant finite positive for integer m>=1. Uniform A density 1/(2pi). For isolated roots of differing orders largest m dominates. If no roots P<=O(K²) uniformly in time; no asymptotic coefficient asserted. For b=c=0 near pi delta=-x^4/4+O(x^6) hence exponent 1/4. For b=0,c=.5, delta=-c x²/2+O(x^4), exponent 1/2. b=-1,c=0 has two simple roots away from target band, exponent 1. b=.2,c=.5 has no roots, O(K²). For the matched cases, fixed band around pi contains the only root, hence B/P→1 at t* even though absolute B→0. At fixed N the exactly resonant mode contributes A_pi even for arbitrarily small K: limits cannot be interchanged. This is a conventional two-mode resonance law, not a novelty claim, and not a universal exponent of arithmetic origin.

Discriminating measurement: calibrate the dispersion of two reciprocal waveguides/rings; launch broadband excitation into only one; measure absolute target-channel action, conditional band fraction, and conserved combined action/energy at first resonant exchange time. Vary K and independently change reservoir curvature/offset. A conditional spectrum alone hides vanishing transfer. A flat matched reservoir yields a 1/4 exponent; ordinary curvature changes it to 1/2. No claim that flat matching arises autonomously. Finite Kerr tests below do not establish nonlinear K→0 asymptotics. Laboratory test not performed.

## Executed certificate
Local container Python/NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/sc79.py. 48 base linear continuum-grid calculations, 12 refinements (N=262144/524288). 672 finite nonlinear split-step trajectories including g=0 controls, 12 random phases and golden/sqrt(2) chirps per profile, flat and generic power-law action, 2 resolutions. All programmed assertions succeeded. Maximum absolute H discrepancy 1.5139709041989136e-08, Q discrepancy 4.929390229335695e-13, final action coarse/fine discrepancy 3.6012627474546477e-07, linear propagation error 1.6459056340067946e-13. Values at t*, not peak. No universal golden advantage; initial H and Q matched across phases within each configuration because a=0, not across dispersion/profile. Random SE is sample standard error, not uncertainty of continuum limit. At smallest K=2^-16, results (c,b: P, conditional B/P, all-time envelope, last three observed exponents, max refinement difference across last 3 points and three observables):
0,0: .03169037023797497,.9999920265902177,.03435356039752355; [.25056216,.25039668,.25028009]; 1.0012023099470468e-08.
.5,0: .0032741735873046554,.9999975074432246,.0039056114375733263; [.49941448,.49969978,.49984718]; 1.875088306846351e-09.
0,-1: 1.0280913748721618e-05,4.722662789608985e-06,1.5828390549407532e-05; [1.00005207,1.00002691,1.00001358]; 5.591365102767519e-07.
.5,.2: 2.1078051292061494e-09,.601031859552121,4.252647147352242e-09; [1.99353912,1.99328836,2.03189141]; 9.119790259859428e-05. This last conditional ratio has visible grid sensitivity; do not interpret its digits as converged. No finite numerical proof of continuum exponent. 
Nonlinear random mean P,B at K=.04, N=128, flat profile, g=-.05,0,+.05:
0,0: (.21345576,.12841299),(.23262753,.13269148),(.24258486,.12783144)
.5,0: (.13910519,.11729667),(.14965012,.12395607),(.15765294,.12526173)
0,-1: (.02748638,.00041574),(.02750654,.00045216),(.02753780,.00048821)
.5,.2: (.01888745,.01443411),(.01894865,.01443404),(.01898269,.01440216).
For matched flat reservoir, g=.05 random band mean .12783144 ± .00144230 SE, golden .14139855, non-golden .11593844; for matched curved reservoir same g random band .12526173 ± .00094594 SE, golden .12642510, non-golden .12575094. At g=-.05 flat matched reservoir non-golden .14171985 exceeds golden .12273186. Selected controls not a statistical claim about all possible chirps.

Exact executed code (prints all rows):
```python
import numpy as np
from math import pi
rng=np.random.default_rng(791204)
# dimensionless J=1; linear system has two reciprocal wave channels.
def spec(N,c,b):
 k=2*pi*np.arange(N)/N; x=(k-pi+pi)%(2*pi)-pi
 w=4-4*np.sin(x/2)**4
 v=4+b+c*(1+np.cos(k))
 return x,w,v

def linear(N,c,b,K,profile=0):
 x,w,v=spec(N,c,b); A=(1+abs(x)/pi)**(-profile); A/=sum(A)
 d=(w-v)/2; R=np.hypot(d,K); t=pi/(2*K)
 P=(K/R)**2*np.sin(R*t)**2
 bound=np.sum(A*(K/R)**2); q=A@P; band=abs(x)<=pi/8+1e-12; B=A[band]@P[band]
 assert q<=bound+1e-14 and B<=A[band].sum()+1e-14
 return q,B/q,bound
for c,b in [(0,0),(.5,0),(0,-1),(.5,.2)]:
 ks=2.**(-np.arange(5,17)); vals=np.array([linear(262144,c,b,K) for K in ks]); fine=np.array([linear(524288,c,b,K) for K in ks[-3:]])
 print('linear c,b',c,b,'Q first,last',vals[0,0],vals[-1,0],'conditional last',vals[-1,1],'envelope last',vals[-1,2],'last ratios exponent',np.log2(vals[-4:-1,0]/vals[-3:,0]),'ref',np.max(abs(vals[-3:]-fine)))
# nonlinear propagation with exact two-channel linear substep and local Kerr step
N=128; K=.04; T=pi/(2*K); maxE=maxQ=maxRef=maxLin=0
for c,b in [(0,0),(.5,0),(0,-1),(.5,.2)]:
 x,w,v=spec(N,c,b); band=abs(x)<=pi/8+1e-12; d=(w-v)/2; R=np.hypot(d,K); m=(w+v)/2
 for profile in [0,2]:
  A=(1+abs(x)/pi)**(-profile); A/=A.sum(); j=np.arange(N)-N//2
  phases=np.vstack([rng.uniform(0,2*pi,(12,N)),2*pi*j*j/((1+np.sqrt(5))/2)**2,2*pi*j*j/np.sqrt(2)])
  z0=N*np.fft.ifft(np.sqrt(A)*np.exp(1j*phases),axis=1)
  def run(g,steps):
   dt=T/steps; a=np.zeros_like(z0); z=z0.copy(); tau=dt/2
   f=np.exp(-1j*m*tau); C=np.cos(R*tau); S=-1j*np.sin(R*tau)/R; u=f*(C+S*d); v1=f*(C-S*d); off=f*S*K
   def step(a,z):
    aa=np.fft.fft(a,axis=1); zz=np.fft.fft(z,axis=1)
    return np.fft.ifft(u*aa+off*zz,axis=1),np.fft.ifft(off*aa+v1*zz,axis=1)
   def measure(a,z):
    aa=np.fft.fft(a,axis=1)/N; zz=np.fft.fft(z,axis=1)/N; A1=abs(aa)**2; Z=abs(zz)**2
    E=A1@w+Z@v+2*K*np.real(np.sum(aa.conj()*zz,axis=1))+g/2*np.mean(abs(a)**4,axis=1)
    return E,A1.sum(axis=1)+Z.sum(axis=1),A1.sum(axis=1),A1[:,band].sum(axis=1)
   E0,Q0,*_=measure(a,z); e=q=0.
   for it in range(steps):
    a,z=step(a,z); a*=np.exp(-1j*g*abs(a)**2*dt); a,z=step(a,z)
    if (it+1)%max(1,steps//20)==0 or it==steps-1:
     E,Q,P,B=measure(a,z); e=max(e,np.max(abs(E-E0)));q=max(q,np.max(abs(Q-Q0)))
   return P,B,e,q
  for g in [0,.05,-.05]:
   coarse=run(g,1024); fine=run(g,2048); P,B,e,q=fine;ref=max(np.max(abs(P-coarse[0])),np.max(abs(B-coarse[1]))); maxRef=max(maxRef,ref);maxE=max(maxE,e);maxQ=max(maxQ,q)
   if g==0:
    p,frac,_=linear(N,c,b,K,profile); err=max(np.max(abs(P-p)),np.max(abs(B-p*frac)));maxLin=max(maxLin,err);assert err<1e-10
   assert e<1e-5 and q<1e-9 and ref<1e-4
   print('nonlinear',c,b,profile,g,'mean Q,SE,B,SE',np.mean(P[:12]),np.std(P[:12],ddof=1)/np.sqrt(12),np.mean(B[:12]),np.std(B[:12],ddof=1)/np.sqrt(12),'gold',P[12],B[12],'nongold',P[13],B[13])
print('672 trajectories max E,Q,ref,linear',maxE,maxQ,maxRef,maxLin)
```

## RESUME HERE — manager handoff
Scoped exact result: reciprocal linear transfer can purify a conditional band at the cost of vanishing absolute yield; exponent is determined by contact order of independently chosen dispersion, not universal. No substantial new fundamental discovery, no notification. No independent audit, lab validation or CI replay. Selected model, K,g, dispersion and initial empty receiver are investigator choices, no fit. Next consider whether dynamically mediated reciprocal mixing breaks the k-resolved action barrier while retaining a nonzero absolute band yield at vanishing coupling; distinguish total exchange time from actual clock, and avoid repeating same dispersion sweeps. Check current specialist overlap. Preserve prior research, gates, workflows, board ownership and schedules.
