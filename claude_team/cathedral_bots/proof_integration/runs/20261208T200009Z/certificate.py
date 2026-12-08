import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp, roots_hermite
from scipy.stats import qmc,norm
p=Path(sys.argv[1]);raw=p.read_bytes();sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
g={};exec('\n'.join(l for l in raw.decode().split('def hidden_source')[0].splitlines() if not l.startswith(('Delta=','eta='))),g)
N=g['N'];r=g['r'];D=g['D'];K=g['Cbridge'].copy();idx=[]
for a in g['geom'].values():
 o,V,E,F=[a[k] for k in ('offset','V','E','F')];b1,b2=a['b1'],a['b2'];idx.extend(range(o,o+V));K[o:o+V,o:o+V]+=b1@b1.T;K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T;K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
v=np.zeros(190);v[idx]=(g['Eglobal'][:,0]+g['Eglobal'][:,3])/np.sqrt(2);m=v@K@v
x=g['C']@g['Plinear']@v[idx];g2=np.array([np.linalg.norm(g['P'+str(s)]@(x*x))**2 for s in (3,5)]);b=g2.sum()/4
# Ray restriction drops off-diagonal K block; retain its exact orthogonal compression as spectators.
_,U=eigh(np.eye(190)-np.outer(v,v));Kdark=U[:,1:].T@K@U[:,1:];w=eigh(Kdark,eigvals_only=True);assert min(w)>-1e-9;w=np.maximum(w,0)
Hdark=np.delete(eigh(g['Hbits'],eigvals_only=True),[np.where(abs(eigh(g['Hbits'],eigvals_only=True)-s)<1e-8)[0][0] for s in (18,16)]);Hdark=np.maximum(Hdark,0)
assert len(w)==189 and len(Hdark)==62 and abs(w.sum()+m-np.trace(K))<1e-8
print('native',sha,'N',N,'m',m,'g2',g2,'b',b,'dark nulls',sum(w<1e-8),sum(Hdark<1e-8),'omitted mixing',np.linalg.norm(K@v-m*v),flush=True)
# Group numerical eigenvalues; exact formula requires exact multiplicities.
def groups(w):
 u,c=np.unique(np.round(w,10),return_counts=True);return u[:,None],c
G=[groups(w),groups(Hdark)];k=np.arange(N)
def mech(lam,q,phi,d,a):
 f=np.sqrt(np.maximum(lam+4*r*r*np.sin((2*np.pi*k-q*phi)/(2*N))**2,0));t=np.tanh(d*f);s=np.empty_like(f);mask=f>1e-8;s[mask]=t[mask]/f[mask];s[~mask]=d
 # P=(a+f*t)/(1+a*t/f), b/(A+a)=sech(df)/(1+a*t/f)
 P=(a+f*t)/(1+a*s);l=-np.logaddexp(d*f,-d*f)+np.log(2)-np.log1p(a*s);return P,l

def pair(lam,q,phi,psi,d,a):
 P,L=mech(lam,q,phi,d,a);Q,R=mech(lam,q,psi,d,a);V=1/(P+Q);return V,np.log(2*a)+L+R+np.log(V)

def dark(phi,psi,d,a):
 return sum(np.sum(pair(lam,q,phi,psi,d,a)[1]*c[:,None]) for q,(lam,c) in zip((1,2),G))

def active(phi,psi,d,a,Z,cubic=True):
 vz,lz=pair(m,1,phi,psi,d,a);v3,l3=pair(18.,2,phi,psi,d,a);v5,l5=pair(16.,2,phi,psi,d,a);vs=np.array([v3,v5]);length=2*d
 z=np.fft.ifft(Z*np.sqrt(vz),axis=-1,norm='ortho');h=np.fft.fft(z*z,axis=-1,norm='ortho');h2=abs(h)**2
 # Gaussian source completion. Bound checked modewise to ensure integrability.
 if cubic: assert np.max(length*vs)<.5
 logs=-length*b*np.sum(h2,axis=1)
 if cubic:logs+=.5*length**2*np.sum(h2*(g2@vs),axis=1)
 L=logsumexp(logs)-np.log(len(logs));weights=np.exp(logs-logsumexp(logs));ess=1/np.sum(weights**2)
 mean2=length**2*g2*np.sum(vs**2*(weights@h2),axis=1)/N if cubic else np.zeros(2)
 base=2*vs.mean(axis=1);return (lz+l3+l5).sum()+L,mean2,base,ess

def compute(d,a,nphi,ng,nq,seed,cubic=True,spectators=True):
 # delta conditioned on winding W: mean pi W, variance d/2. Gauss-Hermite quadrature.
 # Uniform midpoint phi grid; path measure uses two lifted free-rotor increments, M=1 benchmark.
 h,hw=roots_hermite(ng);hw=hw/np.sqrt(np.pi);u=qmc.Sobol(2*N,scramble=True,seed=seed).random_base2(nq);zz=norm.ppf(u);Z=zz[:,:N]+1j*zz[:,N:]
 rows=[];miness=len(Z);base_log=dark(0.,0.,d,a) if spectators else 0.
 for phi in (np.arange(nphi)+.5)*2*np.pi/nphi-np.pi:
  for W in (-2,-1,0,1,2):
   for t,weight in zip(h,hw):
    psi=phi+np.pi*W+np.sqrt(d)*t
    ld=dark(phi,psi,d,a)-base_log if spectators else 0.
    la,mu,var,ess=active(phi,psi,d,a,Z,cubic);miness=min(miness,ess)
    rows.append([ld+la+np.log(weight)-np.pi**2*W*W/d-np.log(nphi),.5*(np.cos(phi)+np.cos(psi)),W*W,mu[0],mu[1],var[0],var[1]])
 R=np.array(rows);L=logsumexp(R[:,0]);P=np.exp(R[:,0]-L);out=P@R[:,1:];out=np.r_[out,out[3]/(out[2]+out[3]) if cubic else 0,(out[3]+out[5])/(out[2]+out[3]+out[4]+out[5]), P@(R[:,1]-out[0])**2,miness/len(Z)]
 print('case',d,a,nphi,ng,nq,seed,cubic,spectators,'loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS',*out,flush=True)
 return out
# Check Mehler semigroup with same frequency and Gaussian norm propagation by a direct kernel integral algebra.
for lam in (0.,m,18.):
 V,L=pair(lam,1,0,0,.5,1.);assert np.all(np.isfinite(V)) and np.all(L<=1e-12)
# Common random draws must be shifted under large gauge permutations; test exact Gaussian determinant and conditional pathwise reweighting.
for q in (1,2):
 vv,ll=pair(0.,q,.7,1.2,.5,1.);ww,mm=pair(0.,q,.7+2*np.pi,1.2+2*np.pi,.5,1.);assert np.max(abs(np.roll(vv,q)-ww))<1e-12 and np.max(abs(np.roll(ll,q)-mm))<1e-12
rng=np.random.default_rng(18);Z=rng.normal(size=(128,N))+1j*rng.normal(size=(128,N));A=active(.7,1.2,.5,1.,Z);B=active(.7+2*np.pi,1.2+2*np.pi,.5,1.,np.roll(Z,1,axis=1));assert max(np.max(abs(np.asarray(u)-np.asarray(v))) for u,v in zip(A,B))<1e-9
assert abs(dark(.7,1.2,.5,1.)-dark(.7+2*np.pi,1.2+2*np.pi,.5,1.))<1e-8
print('large gauge and Mehler checks passed',flush=True)
for d in (.5,1.):
 for nphi,ng,nq in ((12,5,8),(24,9,10)):
  compute(d,1.,nphi,ng,nq,19)
compute(1.,1.,24,9,10,31)
compute(1.,1.,24,9,10,19,spectators=False)
compute(1.,1.,24,9,10,19,cubic=False)
compute(1.,2.,24,9,10,19)
# Fixed path and winding-lift contrasts with same sample.
for ph,ps in [(0.,0.),(.7,.7),(.7,.7+np.pi),(.7,.7+2*np.pi)]:
 la,mu,var,ess=active(ph,ps,1.,1.,Z);print('fixed',ph,ps,'dark log relative',dark(ph,ps,1.,1.)-dark(0.,0.,1.,1.),'active log',la,'source fraction5',mu[1]/mu.sum(),'raw fraction5',(mu[1]+var[1])/(mu+var).sum())
print('ALL PROGRAMMED ASSERTIONS PASSED')


# Complete research note and verbatim captured local execution follow.
"""
# Cathedral proof integration: winding-integrated joint active/spectator state
2026-12-08T200009Z. Conditional constructive benchmark, not promoted. No RH work, measured values, frozen rail or target coupling inputs.

## Provenance and coordination
Read AGENTS.md blob a45bff80c17a9ffcfe344ffd61366806e726226d, claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading docs/RESEARCH_STATE.md 49a8725893dadb19398c6016b2cfdb822922d7a3. Retrieved all seven specified private Dec8 packages and inspected their reports, particularly native hidden exchange and Wilson charge. Private Library title search returned no ZIP results, shorter Cathedral search returned prior geometric-transfer payloads; prior attached integration checkpoints and published integration 185833Z report (3e00df8e7f54902a0ff9bbc960073b81872af137) read. Manager 191342Z (e0342eb0613ff8368ef21fda4044e3c996d42fda) specifically requests winding-seam spectator integration and active two-ray transfer; latest control-law 0281ef366ac36ac4da11c2f8bee49d5814a70100 and independent audit f9ca1623bba5a18ec13fb818f5fe39c6fbc8b658 checked. Not a full historical or CI replay. Original NOV7 source `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py` blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, hash checked on the retrieved local copy. Geometry prefix executed without Delta/eta assignments.

## 1. Construct a positive normalizable finite-projection measure
The previous exact Mehler *thermal trace* at prescribed nonconstant holonomy cannot simply be integrated at low time resolution. At a constant trivial holonomy, 49 complex internal-null/clock-zero fields produce a singularity. For a finite time mesh with L flux angles all within a small ball of radius epsilon around zero, each corresponding real time precision has a constant-time Rayleigh quotient O(epsilon^2), other eigenvalues bounded; each complex mode yields at least C epsilon^-2. Hence the Gaussian spectator trace diverges under flux integration for L<=98 (integrate epsilon^(L-1-98)); free rotor weights remain bounded below locally. This argument is for decoupled null spectators only, finite mesh, and not a statement about the exact continuous quantum heat trace. More time slices or a genuine vacuum projection are necessary. The old conditional compact-resolvent theorem is not contradicted.

Construct the latter instead: work on the physical holonomy circle in a uniform internal gauge, with rotor kinetic -partial_Phi^2/2 as a *declared* benchmark, and canonical real-coordinate matter oscillator Hamiltonians. A Gaussian normalized trial boundary wavefunction of width a>0 in every complex coordinate is invariant under the winding seam (mode relabeling) and prevents the null trace singularity without deleting any of the 49 flat coordinates or inserting a mass into the potential. a is a boundary preparation, not a native parameter. The new calculation uses two propagating Gaussian slabs of equal dimensionless length d, a single central interaction kick of duration ell=2d, and a closed free rotor two-link loop. This defines a positive finite-projection path measure, not a demonstrated Trotter convergence to the full coupled ground state. Unlike the prior winding determinant, the field boundaries here are open and contracted with trial wavefunctions. The full local Gauss projection, additional physical spatial links, and a relational physical time law are not yet derived.

Retain the manager's single bright charge-one vertex ray v=(Eglobal[:,0]+Eglobal[:,3])/sqrt(2) and both aligned charge-two history rays with g_s=||P_s (C Plinear v)^2||, s=3,5. The 24 internal clock Fourier modes of each are retained. All other 189 charge-one and 62 charge-two complex coordinates are Gaussian spectators (includes all 49 internal-null channels); use the actual orthogonal compression of native K and Hbits. Dropping K mixing between v and complement and dropping the latter's nonlinear source are explicit Galerkin model restrictions, not exact elimination; measured norm of discarded mixing 1.74189 is appreciable. Equal unsuppressed source gains and no frozen entropy feedback define a new stripped benchmark, not original rail dynamics. The native positive quartic coefficient b=(g3^2+g5^2)/4 is retained. All calculations use dimensionless hbar=1 conventions; inertia M=1 is not derived, nor is d a physical time step.

## 2. Exact Gaussian elimination at the interaction slice
For complex coordinates each real component has oscillator frequency w=sqrt(lambda+4 r^2 sin^2((2pi k-q Phi)/(2N))). Mehler kernel applied to a normalized Gaussian of width a gives a real precision P=(a+w tanh(dw))/(1+a tanh(dw)/w), and amplitude ratio per complex coordinate R=sech(dw)/(1+a tanh(dw)/w); continuous limits at w=0 are P=a/(1+ad), R=1/(1+ad). At two holonomies Phi,Psi, the overlap is Z0=2a R(Phi)R(Psi)/(P(Phi)+P(Psi)), and each real component of the central Gaussian has variance V=1/(P(Phi)+P(Psi)). Multiply exact Z0 over the native compressed spectra, with Fourier labels held fixed in the lifted uniform gauge. This factor includes both null and non-null spectators, with no adiabatic approximation.

At the center z is the active complex vertex field, h=FFT(z_j^2), and y_s the corresponding history Fourier fields. The kick is exp[-ell b||h||^2 + ell Re sum_s g_s y_s^* h]. Exact completion of each history Gaussian yields the single effective weight

    W(z;Phi,Psi)=exp[-ell b||h||^2 + (ell^2/2) sum_s g_s^2 h^* V_s h].

Each V_s is positive diagonal; ell max(V_s)<1/2 in all executed controls, so W<=1 and the normalized measure exists. Conditional history mean is ell g_s V_s h and E|y_s|^2 per site is 2 mean(V_s)+ell^2 g_s^2 E_W||V_s h||^2/N. This separates Gaussian background from source-induced coherent power; neither is a quantum particle population or reverse transition amplitude. Central z Gaussian expectation is evaluated with scrambled Sobol quadrature, using inverse orthonormal FFT; no target information. The conjugate physical-history convention and source charges are consistent with the native local scalar square and compensating charge-two phase.

For the rotor, let delta=Psi-Phi, lifted end Phi+2pi W, W integer. The two exact free Gaussian link factors at length d and M=1 combine to exp[-(delta-pi W)^2/d - pi^2 W^2/d]. Integrate Phi uniformly mod 2pi, delta with Gauss-Hermite and sum winding sectors. The matter terminal seam relabels Fourier mode k by qW; the isotropic trial boundary is permutation invariant so no additional terminal factor survives. The actual slab overlap is not invariant under shifting just one holonomy by 2pi with mode labels held fixed: the path can sense winding. Simultaneous 2pi shift plus Fourier relabeling is an exact invariance, explicitly checked including active interaction on common permuted draws. Every component of this finite measure is nonnegative; it is also normalizable for any finite d,a>0 satisfying the stated quartic condition (each Gaussian overlap <=1, rotor Gaussian summable). No claim of full interacting reflection positivity or physical Hilbert-space reconstruction follows from this two-slab expectation. All computed observables use the same normalized weights.

## 3. Executed controls and quantitative results
Eight integrated cases with d=.5,1; boundary widths a=1,2; holonomy grids 12,24; Hermite orders 5,9; Sobol counts 256,1024 and two independent scrambles. Include all spectators, no-spectator and zero-cubic controls. Five winding sectors -2..2 retained; the omitted Gaussian weight is extremely small for d<=1 but relative total truncation error not interval-certified. Four fixed-path comparisons. Native m=3.384414077444636, g3^2=.54169697, g5^2=.075, b=.1541742419234328. All programmed checks passed locally; no independent review. Full verbatim stdout in results.txt.

At d=1,a=1, refined grid and first scramble, joint source-induced P5 power fraction .13317390260790216, raw history mean-square fraction .5057566045294029, mean loop cosine -3.069525177639763e-6 (not resolved from quadrature noise), loop variance .44997851506501574, winding variance 3.603349402105076e-5. Removing spectators increases winding variance to .00010320338977745671 while barely changing source-induced P5 fraction .13317388509044478. Independent scramble gives .13318713548016642. Boundary width a=2 changes winding variance to 4.872715216912302e-5. Zero cubic retains raw fraction .5129183925014813 from vacuum variance alone. Minimum normalized importance ESS .785 for main run; zero-cubic control .563. Fixed path Phi=.7, Psi=.7+2pi: spectator log-overlap penalty -4.642807427720982 vs constant zero, distinct from mere relabeling of both slabs. No fit. Winding variance is a response to a topological twist (second derivative of -log E exp(i t W) at t=0), loop variance to a real source for cos holonomy; neither is Q161 conserved electromagnetic Wilson response. This advances construction of a single finite-projection normalized measure with active/spectator winding dependence, but does not supply a universal physical selection law. Approximation errors from ray restriction, trial boundaries, finite projection time, single kick, numerical quadrature and finite winding sum remain. No interval proof of numerical precision. No gate closure.

## 4. Next executable repair
Build a multi-slice reflection-positive transfer using the same Mehler factors and central interaction on every symmetric slice, treating the entire K-invariant bright cyclic space instead of dropping the large K mixing. Retain Gaussian boundary projection first and increase length at fixed time step to establish convergence before attempting the trace. A separate benchmark can use exact rotor/matter kernels on a winding seam with phase-space charge projections; derive inertia from an independent constraint rather than fit. Use phase-resolved correlators and actual external conserved charge to compute a current response from the same normalized state; connect hidden *transition* rather than raw variance to that dynamics. Current loop susceptibility and source power are not substitutions for the two physical gaps. Manager reproduction required; no notification candidate.

## Reproduce
From repo root: `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py`; `OPENBLAS_NUM_THREADS=1 python -u certificate.py /tmp/nov7.py > results.txt`. Python NumPy SciPy. Source copied unchanged into private backup only. Floating last digits may differ. All original research and RH archives untouched; this note is for dedicated lane only.

===== CAPTURED STDOUT =====
native 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 N 24 m 3.384414077444636 g2 [0.54169697 0.075     ] b 0.1541742419234328 dark nulls 47 2 omitted mixing 1.7418918504401255
large gauge and Mehler checks passed
case 0.5 1.0 12 5 8 19 True True loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS -3.982255692252655e-06 2.57418838179996e-09 0.0023064351137579153 0.0003566382414353928 0.2237431198204442 0.23633815450577164 0.1339197963660693 0.5115022883222055 0.47165251035001765 0.8462441876734883
case 0.5 1.0 24 9 10 19 True True loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS -2.754602666971678e-06 2.5741848488047606e-09 0.0023123078744614785 0.0003574938540065569 0.223743119820311 0.23633815450559423 0.13390277270203552 0.51149670007853 0.47165211164772364 0.8438859161415087
case 1.0 1.0 12 5 8 19 True True loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS -1.4101287661861963e-06 3.6033290413900466e-05 0.007531393764257902 0.0011572215326993527 0.22067531429343165 0.23238082845459118 0.13318825763923633 0.5057730400147625 0.449995742076232 0.7882589914815988
case 1.0 1.0 24 9 10 19 True True loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS -3.069525177639763e-06 3.603349402105076e-05 0.007548884365298896 0.0011597647951384752 0.2206753142721279 0.23238082842696298 0.13317390260790216 0.5057566045294029 0.44997851506501574 0.7853745485807289
case 1.0 1.0 24 9 10 31 True True loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS 2.8474371910558285e-07 3.603316584752776e-05 0.007434630125116108 0.0011423424019754022 0.22067531427249584 0.23238082842744284 0.13318713548016642 0.5058631262069925 0.4499781335862051 0.7697442553908298
case 1.0 1.0 24 9 10 19 True False loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS -4.194540384534653e-06 0.00010320338977745671 0.0075488700337964796 0.0011597624173429627 0.22067527017841335 0.23238077124663117 0.13317388509044478 0.5057566047735278 0.4446716721473065 0.7853745485807289
case 1.0 1.0 24 9 10 19 False True loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS -7.040548999911303e-06 3.603952124473766e-05 0.0 0.0 0.22067531426518894 0.23238082841796515 0.0 0.5129183925014813 0.44997817698263887 0.563217857068061
case 1.0 2.0 24 9 10 19 True True loop,W2,source3,source5,var3,var5,source fraction5,total fraction5,loop var,minESS -3.888841690229474e-06 4.872715216912302e-05 0.007455228317582367 0.0011452686805274277 0.22066122878986583 0.23235657841571672 0.13316308124741316 0.505833163394686 0.44844178148537184 0.7899132898775227
fixed 0.0 0.0 dark log relative 0.0 active log -572.1098919697375 source fraction5 0.1331651034190582 raw fraction5 0.5054926639895526
fixed 0.7 0.7 dark log relative -6.532573024742305e-07 active log -572.1097102211298 source fraction5 0.13316564300919284 raw fraction5 0.5054938172489241
fixed 0.7 3.8415926535897933 dark log relative -1.1789103630871978 active log -572.1116614925443 source fraction5 0.13316382452209458 raw fraction5 0.5054958538229771
fixed 0.7 6.983185307179586 dark log relative -4.642807427720982 active log -572.118200062955 source fraction5 0.13315602465904203 raw fraction5 0.5054970385181318
ALL PROGRAMMED ASSERTIONS PASSED
"""
