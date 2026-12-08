# PS143 — reciprocal double junction preserves a clock discriminator but suppresses it at cutoff
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model and local certificate. P1/G1 OPEN. Manager audit requested; no literature novelty claim.

Continuity: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, SCATTERING.md 9a87e999, BOARD e0ca41f7 through M155, PS141 blob 520cc5c7 / commit 41c1b538148fa1c4349963359fefbc777278349f, PS142 commit 7c7191c0fecf4b92666a503e26fbb7f25a95e2ea. PS141 ideal directional closed-loop clock test is not a continuum derivation; PS142 proves single positive elastic junction reflects half of single-string power at cutoff. This is the proposed two-junction extension, open scattering rather than a closed ring. Relevant board and notes inspected; full historical transcripts, auxiliary notes and unrelated Cathedral CI not exhaustively recovered. No changes to previous results, workflows, registry, gates or schedules. User's separate physics-first lane takes precedence.

## Physical model
Two equal massive elastic strings, tension F, linear density mu, c=sqrt(F/mu); independently calibrated common restoring cutoff omega0=c/(2Rc), dimensions as PS142. Two identical thin positive spring junctions with integrated dimensionless difference-channel stiffness g>0, separated by uncoupled arms of lengths m+d/2 and m-d/2 in units Rc (m>|d|/2). Each junction is the limit of a slab with difference-channel potential g/w and width w. The two physical string displacements have continuous junction values and derivative jumps g(u-v)/2 and -g(u-v)/2; this follows by integrating the two PS142 elastic wave equations. Energy is sum of positive string and spring energies; no time-dependent material, gain, arithmetic or damping. Junction integration preserves total current. The exact point-junction transfer follows from finite slab transfer as w->0 at fixed g. This ideal graph permits different arm lengths; it is not an exact hyperbolic surface or an autonomous source of prime frequencies. The cutoff is imposed, not independently generated.

Use common/difference channels, e^(-i omega t), dimensionless q=sqrt(omega^2-1/4)>0. Let r=diag(0,g/(2iq-g)), t=I+r. These are reciprocal one-junction reflection/transmission matrices from continuity and derivative jump. With Q=(1/sqrt(2))*[[1,1],[1,-1]], propagation between junctions is P=Q diag(exp(iq(m+d/2)),exp(iq(m-d/2))) Q^T. Write p=P_cc=P_dd=exp(iqm)cos(qd/2), b=P_cd=P_dc=i exp(iqm)sin(qd/2), j=r_dd, k=t_dd=1+j. For unit left incident channel vector f, forward internal a=t f+r P r P a; hence
T=t P (I-r P r P)^(-1)t,
R=r+t P r P (I-r P r P)^(-1)t.
These include all repeated back-reflections, not a single-pass rotation. Since |j|<1 at q>0, the series is convergent. For identical junctions the full left/right scattering matrix is [[R,T],[T,R]], unitary by flux conservation and symmetric by reciprocity.

For common input, exact closed formulas are
D=1-j^2 p^2,
T_cc=p+j^2 p b^2/D,
T_dc=k b/D,
R_cc=j b^2/D,
R_dc=k j p b/D.
Also T_dd=k^2 p/D and R_dd=j+k^2 j p^2/D. No poles claimed on the real axis; complex continuation not yet investigated.

## Threshold and observable
For fixed g,m,d and q->0+, j=-1-2iq/g+O(q^2), k=-2iq/g+O(q^2), p=1+iqm+O(q^2), b=iqd/2+O(q^2). Set M=m+2/g. D=-2iqM+O(q^2). Thus
T_cc=1+iq[m-d^2/(8M)]+O(q^2),
R_cc=iq d^2/(8M)+O(q^2),
T_dc=iq d/(2gM)+O(q^2), R_dc=-iq d/(2gM)+O(q^2).
T_dd=O(q), R_dd->-1. Hence all four port powers for a single physical string incident again approach 1/4 regardless of unequal arm lengths. This is not the reflectionless PS141 prediction. Near threshold the clock discriminator survives instead in coherent common-channel phase and converted difference-channel flux:
arg(T_cc(d)/T_cc(0))/q -> -d^2/(8M),
(|T_dc|^2+|R_dc|^2)/q^2 -> d^2/(2g^2 M^2).
For d=0 the common wave is exactly free and there is zero conversion at every frequency. Both observables can be measured by independently calibrated equal-phase excitation of both strings and phase-sensitive detection of common and difference amplitudes on both sides. Physical detuning omega_phys-omega0 ~ (c/Rc) q^2, so converted flux is linear in detuning, with the displayed independently measurable coefficient. This is a scattering phase, not stored energy or a claim about resonance widths. Generic unequal arms give the same response: no prime-specific selection.

PS141's alternating [1,9] word has m=L/8=2.3895264345742184, true first-flight difference d=0, stretch-clock substitution d=2 log 9=4.394449154672438 (sign merely exchanges physical labels). With g=1 the predicted common phase slope is m-0.5499221744313999, and each converted amplitude slope has magnitude 0.5005607347593862. This survives a calibrated reciprocal junction rather than an ideal rotation, but the earlier closed-ring splitting has not been tested in this open geometry. At q=.1 total converted power=.0052923738479544865; at q=.5 it is .3798383206481811, versus exact zero for equal-arm control. The phase difference is -.051878570245124635 rad at q=.1. Calibration of finite slab width, junction separation, restoring mismatch, dissipation and higher modes is required before a laboratory test.

## Local executed certificate
OPENBLAS_NUM_THREADS=1 python /tmp/ps143.py, NumPy. Seven profiles including alternating physical/stretch, equal, linear, power, golden and seeded random length controls; 3 strengths and 181 positive q values each = 3,801 point scattering configurations. Max full four-port unitarity defect 1.9984014443252818e-15; reciprocity defect 2.7755575615628914e-16; max absolute discrepancy of the three analytic low-q coefficients at q=1e-5: 2.119472153339075e-9. Independent 4x4 continuum transfer of finite constant-potential slabs at 3 widths, 5 frequencies, all strengths/profiles: 315 comparisons. Max flux defect 6.5432685886550795e-15, max final amplitude discrepancy to point limit at width 1e-4: .0004124967547657326; every case improved by >20x from width .01. All assertions passed. No failed assertion. Investigator-selected graph, stiffness, frequency grid, widths, common cutoff, excitation and random seed; no fit to arithmetic. No numerical pole search, no lab, no independent audit/native CI. The finite slab result is convergence at selected positive frequencies, not uniform in q or a full continuous two-dimensional junction simulation.

Manager audit request: verify the point-limit spring jump, repeated-reflection denominator and low-q coefficients; distinguish power conversion from resonance stability. RESUME HERE: test resonance poles of this reciprocal two-arm system in the long-arm regime, where the fixed-length threshold expansion need not be uniform; compare equal/unequal controls and distinguish true pole motion from phase features. No arithmetic-specific physical discovery or broad falsification. No routine notification.

## Executed reproduction (same calculations, diagnostic printing abbreviated)
~~~python
import numpy as np
from numpy.linalg import solve
rng=np.random.default_rng(143)
phi=(1+np.sqrt(5))/2
Q=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
I=np.eye(2,dtype=complex)
def blocks(q,g,m,d):
 r=np.diag([0.,g/(2j*q-g)]); t=I+r
 P=Q@np.diag(np.exp(1j*q*np.array([m+d/2,m-d/2])))@Q.T
 a=solve(I-r@P@r@P,t)
 return r+t@P@r@P@a,t@P@a
def slab(q,g,w,m,d):
 def prop(z,h):
  if z>0:
   k=np.sqrt(z); A=np.cosh(k*h); B=np.sinh(k*h)/k
  elif z<0:
   k=np.sqrt(-z); A=np.cos(k*h); B=np.sin(k*h)/k
  else: A=1.;B=h
  return np.array([[A,B],[z*B,A]])
 def combine(M1,M2):
  return np.block([[np.diag([M1[0,0],M2[0,0]]),np.diag([M1[0,1],M2[0,1]])],[np.diag([M1[1,0],M2[1,0]]),np.diag([M1[1,1],M2[1,1]])]])
 C=combine(prop(-q*q,w),prop(g/w-q*q,w))
 P=combine(prop(-q*q,m+d/2),prop(-q*q,m-d/2))
 U=np.block([[Q,np.zeros((2,2))],[np.zeros((2,2)),Q]])
 M=C@U@P@U.T@C
 plus=np.vstack([I,1j*q*I]);minus=np.vstack([I,-1j*q*I])
 ans=solve(np.column_stack([M@minus,-plus]),-M@plus)
 return ans[:2],ans[2:]
def theory(g,m,d):
 M=m+2/g
 return m-d*d/(8*M),d/(2*g*M),d*d/(8*M)
m0=19.116211476593747/8; d0=2*np.log(9.)
profiles={'alternating_physical':(m0,0.),'alternating_stretch':(m0,d0),'equal':(2.,0.),'linear':(2.,1.),'power':(2.,2.5),'golden':(2.,2*(phi-1)), 'random':(2.,float(rng.uniform(-3,3)))}
maxflux=maxrecip=maxlow=0.; n=0
for name,(m,d) in profiles.items():
 for g in [.25,1.,4.]:
  for q in np.geomspace(1e-5,20,181):
   R,T=blocks(q,g,m,d)
   S=np.block([[R,T],[T,R]])
   maxflux=max(maxflux,np.max(abs(S.conj().T@S-np.eye(4))))
   maxrecip=max(maxrecip,np.max(abs(S-S.T))); n+=1
  q=1e-5;R,T=blocks(q,g,m,d); pred=theory(g,m,d)
  got=np.array([np.angle(T[0,0])/q,T[1,0].imag/q,R[0,0].imag/q])
  err=np.max(abs(got-pred));maxlow=max(maxlow,err);assert err<2e-6
  assert np.max(abs(abs(Q@T@Q.T)[:,0]**2-.25))<1e-4
  assert np.max(abs(abs(Q@R@Q.T)[:,0]**2-.25))<1e-4
assert maxflux<1e-9 and maxrecip<1e-9
print(n,maxflux,maxrecip,maxlow)
maxslabflux=0.;maxlast=0.;n2=0
for name,(m,d) in profiles.items():
 for g in [.25,1.,4.]:
  for q in [.02,.1,.5,1.,2.]:
   R,T=blocks(q,g,m,d);errs=[]
   for w in [1e-2,1e-3,1e-4]:
    A,B=slab(q,g,w,m,d);S=np.block([[A,B],[B,A]])
    maxslabflux=max(maxslabflux,np.max(abs(S.conj().T@S-np.eye(4))))
    errs.append(max(np.max(abs(A-R)),np.max(abs(B-T))));n2+=1
   assert errs[-1]<.003 and errs[-1]<errs[0]/20
   maxlast=max(maxlast,errs[-1])
assert maxslabflux<1e-9
print(n2,maxslabflux,maxlast)
for q in [1e-4,.001,.01,.1,.5,1.]:
 R,T=blocks(q,1.,m0,d0);R0,T0=blocks(q,1.,m0,0.)
 print(q,np.angle(T[0,0]/T0[0,0]),abs(T[1,0])**2+abs(R[1,0])**2,abs(T0[1,0])**2+abs(R0[1,0])**2)
~~~
