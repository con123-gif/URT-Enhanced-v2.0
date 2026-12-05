# P-Z81 — microscopic acoustic dispersion blocks symmetry-only three-wave conversion
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified lattice and finite-time experiment. P1/G1 OPEN. Manager audit requested via this note. No user notification warranted.

Continuity: root AGENTS read, state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd openings read. BOARD a53e602e tail M83 and main ZERO_EXCLUSION 9dcabf1b tail read. P-Z80 commit 33429ff32cfa197169deed820a28780f7a37663c full diff read (prescribed detuning, averaged conversion ceiling); this is its proposed microscopic continuation and follows manager's symmetry-protected reciprocal exchange handoff. Other auxiliary files and full historical transcripts not exhaustively recovered. No Cathedral native operator or gate is claimed. Known strict subadditivity of the acoustic FPUT dispersion is not new: see Theorem 3.8 of Exact discrete resonances in the Fermi-Pasta-Ulam–Tsingou system (https://www.academia.edu/83460151/Exact_discrete_resonances_in_the_Fermi_Pasta_Ulam_Tsingou_system); our finite-size minimum and specific two-branch conversion experiment are independently derived, no literature priority claim.

## Local reciprocal Hamiltonian, not imposed oscillator frequencies
Periodic N-site lattice, unit site mass, nearest-neighbor D z_j=z_(j+1)-z_j. Complex z is a pair of real displacement components and Q a second real doublet. Choose units of displacement L and time sqrt(m/K), with energies m L²/time². Dimensionless Hamiltonian
H=1/2 sum_j [|z'_j|²+|Dz_j|²+|Q'_j|²+r²|DQ_j-g(Dz_j)²/r²|²].
r>0 is the independently specifiable second/first acoustic stiffness speed ratio, g dimensionless coupling. Positive energy, time-independent, translation symmetry, internal rotation z->exp(i theta)z, Q->exp(2i theta)Q. No external drive, no arithmetic input. Euler equations z''=-D*Dz+2g D*[conj(Dz)R], Q''=-r²D*R with R=DQ-g(Dz)²/r², D* the adjoint difference. Energy and J=sum Im(conj(z)z'+2conj(Q)Q') conserved. The cubic term is a chosen symmetry-allowed coupling and the quartic completion is chosen for positivity; neither is a derived universal law. The linear branches have frequencies omega(k)=|exp(ik)-1|=2|sin(k/2)| and r omega(k); the two real z components are exactly degenerate by symmetry. Translation gives k+l=q mod 2pi for leading sum-frequency conversion. Bond vertex vanishes for any zero mode.

For equal speeds r=1, all nonzero 2-to-1 three-wave resonances are forbidden despite exact polarization degeneracy. For 0<k,l<2pi, k+l<2pi the exact mismatch
omega(k)+omega(l)-omega(k+l)=8 sin(k/4) sin(l/4) sin((k+l)/4)>0.
If k+l>2pi reflect k,l about 2pi (preserves each omega and the output omega). For k+l=2pi the output is zero and decoupled; the mismatch is positive as well. For r<1 mismatch increases for every nonzero output, so no such conversion resonance either. Difference-frequency processes between identical branches are covered by relabeling at r=1; do not generalize to all r unequal. At r=1 and N>=3, minimum over nonzero inputs and output is achieved at k=l=2pi/N (or reflected), because all three sine factors are increasing on the relevant interval. Exact minimum
Delta_N=4 sin(pi/N)-2 sin(2pi/N) ~ 2 pi³/N³.
Hence no uniform positive gap as N grows. A nonresonant normal form estimate at fixed N is not uniform in the thermodynamic limit; do not infer absence of near resonances or higher-order interactions.

For the chosen circular helical pump k=pi/4, z_j=a(t)exp(ikj), Q_j=b(t)exp(2ikj) is an exact invariant subspace (products and adjoint differences preserve these modes), for any N multiple of 8. Let d=exp(ik)-1, e=exp(2ik)-1. Per-site energy is
H/N=(|a'|²+|d a|²+|b'|²+r²|e b-g(d a)²/r²|²)/2.
The equations are a''=-|d|² a+2g conj(d)conj(d a)R, b''=-r² conj(e)R, R=e b-g(d a)²/r². The linear 2:1 frequency match is r_c=2|d|/|e|=sec(k/2), here 1.082392200292394. This is continuously wave-number/material-dependent, not a symmetry-enforced value. For fixed k and fixed r != r_c, positive r, the leading quadratic rotating-frame vector field has only nonzero fast frequencies (combinations ±2omega±nu or ±nu, nu=r|e|). Each has a bounded primitive for this fixed r,k; quartic terms are O(g²). With bounded amplitudes on fixed slow time s=g t (by positive energy and nonzero d,e), integration by parts and Gronwall, as in P-Z80, imply O(g) rotating-frame amplitude change over fixed slow-time intervals, hence O(g²) bare receiver energy from zero preparation. The constants diverge near resonance or small k. At exact match the averaging instead retains quadratic terms. No infinite-time conclusion; no uniform small-k averaging. In particular the prescribed r_c control is a deliberate tuning, not self-locking.

## Executed experiment
Local NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/pz81.py, exit 0. 1,391,724 ordered nonzero-input/nonzero-output pairs checked over N=32,64,128,256,512,1024 (not independent distinct physical triads); N³ gap respectively 61.8632736272,61.9752064420,62.0032149435,62.0102186508,62.0119696767,62.0124074388. Exact gap formula agreed within 1e-12. 30 nonlinear reduced-lattice integrations plus two tighter tolerance runs. Initial a=1,a'=i omega,b=b'=0. 1201 samples over 0<=t<=30/g. g=.04,.02,.01. r=1 peak bare receiver energy divided by initial full energy .1054740816,.03196200253,.008468454975; r=r_c .9888943905,.9945706523,.9973167934. At g=.01 other speed controls r=.8,1.3,1.1,1.1414213562,1.1732050808,1.2934575573,.9514132688,.9605230112 give peaks .000748831782,.001244957740,.1410780175,.01633861103,.007031114660,.001322473602,.003397524400,.003917030730. Power-law and random controls vary speed ratio, not a claim of random microscopic geometry. Max sampled relative total energy drift 1.60821848e-8, absolute J drift 1.23151902e-8, peak refinement difference <=6.28201125e-9. All assertions passed. Sampled peak is not continuous-time enclosure. No full-lattice perturbation/stability run, no disorder within lattice, no laboratory data.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(811205)
for N in [32,64,128,256,512,1024]:
 k=2*np.pi*np.arange(1,N)/N; a=k[:,None]; b=k[None,:]; q=(a+b)%(2*np.pi); mask=(q>1e-10)&(q<2*np.pi-1e-10)
 w=lambda x:2*np.abs(np.sin(x/2))
 gap=w(a)+w(b)-w(q)
 mn=gap[mask].min(); ex=4*np.sin(np.pi/N)-2*np.sin(2*np.pi/N)
 assert abs(mn-ex)<1e-12 and mn>0
 print('N',N,'pairs',mask.sum(),'gap',mn,'N^3 gap',N**3*mn)
k=np.pi/4; d=np.exp(1j*k)-1; e=np.exp(2j*k)-1; w=abs(d); rc=2*w/abs(e)
rs=[1.,rc,.8,1.3,*list(1+np.arange(1,4)**.5/10),*rng.uniform(.75,1.4,3)]
def run(r,g,tol=2e-10):
 nu=r*abs(e)
 def f(t,y):
  a,v,b,p=y; R=e*b-g*(d*a)**2/r**2
  return np.array([v,-w*w*a+2*g*d.conjugate()*(d*a).conjugate()*R,p,-r*r*e.conjugate()*R])
 t=np.linspace(0,30/g,1201)
 sol=solve_ivp(f,[0,t[-1]],np.array([1,1j*w,0,0],complex),t_eval=t,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
 a,v,b,p=sol.y; R=e*b-g*(d*a)**2/r**2
 H=(abs(v)**2+w*w*abs(a)**2+abs(p)**2+r*r*abs(R)**2)/2
 J=np.imag(a.conjugate()*v+2*b.conjugate()*p)
 E=(abs(p)**2+nu**2*abs(b)**2)/2/H[0]
 return max(E),max(abs(H/H[0]-1)),max(abs(J-J[0])),sol.y
count=0; maxH=maxJ=0; vals={}
for r in rs:
 for g in [.04,.02,.01]:
  peak,H,J,y=run(r,g);count+=1;maxH=max(maxH,H);maxJ=max(maxJ,J);vals[r,g]=peak
  print('r,g,peak',r,g,peak)
for r in [1.,rc]:
 peak,H,J,y=run(r,.01,2e-12);count+=1;maxH=max(maxH,H);maxJ=max(maxJ,J);print('refine',r,peak,abs(peak-vals[r,.01]));assert abs(peak-vals[r,.01])<1e-5
assert maxH<1e-6 and maxJ<1e-6
assert vals[rc,.01]>.8 and vals[1.,.01]<.2 and vals[1.,.01]<vals[1.,.02]<vals[1.,.04]
print('solves',count,'max relative H drift',maxH,'max J drift',maxJ)
~~~

Physical discriminator: independently measure dispersion and bond nonlinear coefficient in a reciprocal two-polarization mechanical ring with a second propagating doublet. Prepare a circular traveling mode at fixed k and release drive; measure energy in 2k receiver vs stiffness ratio and amplitude. Compare equal-speed, deliberately matched and detuned preparations. Weak coupling at fixed k predicts suppression of conversion at equal speed despite exact internal degeneracy; tune stiffness independently to the measured phase match to recover conversion. Vary N at fixed mode number to observe the collapse of the kinematic mismatch, while distinguishing the simultaneously vanishing strain vertex and keeping dimensional units fixed. Finite packet width, boundary defects, additional branches, damping and symmetry breaking would require separate controls. No arithmetic spectrum or critical-line law emerged. No old project, gates, schedules or workflows changed.

RESUME HERE: determine the joint long-wavelength/weak-nonlinearity scaling when Delta_N tends to zero and the strain vertex vanishes. Derive rather than fit the crossover from dispersion and measured initial energy, then test full lattice sideband perturbations if justified. Do not repeat a fixed-k detuning scan; no general RH conclusion.
