# PS69 — same exponential volume law, different physical propagation threshold
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact periodic-cusp radial threshold result. No claim of literature novelty, empirical discovery, or RH conclusion. Manager audit requested.

Preflight: read root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md latest M75 tail, SCATTERING.md first 13000 chars (9a87e9996518b22effdd7c7beec0081ad5611d57), and full PS68 at b4f5d21234178870dd26b775821d5adc2d8e3bc9. Nested AGENTS.md returned 404. Recovered relevant dated discussion: Nov 30 native cusp normalization and Robin boundary counterexamples; PS9 modular/nonarithmetic threshold comparison, PS10 twist changes returns but not threshold, PS33 transverse dimension controls exponential decay exponent. No periodic corrugation/flux result found in retrieved discussion. Other historical notes not exhaustively recovered. PS68 fine controls remain incomplete. Rather than repeat that nonlinear sweep, selected a native independently derived propagation threshold and actual open-port energy flux. This is a radial scalar experiment, not yet the manager's desired coupled transverse port experiment. No Cathedral queue, old gate, shared board, registry, protected workflow or schedule changes. General background: universal threshold scattering behavior is established, e.g. Wojcik et al. Phys Rev Lett 127, 277401 (2021), https://doi.org/10.1103/PhysRevLett.127.277401 ; our calculation concerns the movement of the edge itself, not novelty of square-root branch behavior.

## Native geometry and exact obstruction
Dimensionless longitudinal coordinate z, physical arclength b*z, circumference 2pi*r0*r(z). Metric ds²=b² dz²+r0² r(z)² dy², periodic angle y. Wave speed c; dimensionless time c*t_phys/b. Straight lead z<0 with r=1; right semi-infinite cusp r=exp(-z+u(z)-u(0)), u smooth real periodic of period P. No imposed potential, no prime or zeta amplitudes. The radius is continuous across z=0; slope need not be. Use zero angular mode of the scalar Laplace-Beltrami wave equation psi_tt=(r psi_z)_z/r. Natural matching is psi and r psi_z continuous. Energy proportional to integral r(psi_t²+psi_z²)/2 with boundary flux -r psi_t psi_z; no dissipation or external work in the medium. Time harmonic convention exp(-i omega t), E=omega², physical frequency c*sqrt(E)/b in radians per second. E is a squared dimensionless frequency, NOT input energy, resonance decay rate, or the RH critical line.

Conjugation f=sqrt(r)*psi gives H=-d²/dz²+a²+a', a=r'/2r=(-1+u')/2, so H=A†A for A=d/dz-a. On the infinite periodic right bulk, band minimum is the lowest periodic eigenvalue E0 on a cell: the absolute-value diamagnetic inequality bounds every Bloch fiber energy below by the periodic ground energy, attained at zero quasimomentum. The half-line interface may affect discrete modes, not the bulk band edges. Uniform cusp u=0 has E0=1/4. All perturbed profiles have the SAME exponential area shrink rate lim -log(r(z))/z=1.

Exact strict result for every nonconstant smooth periodic u:
    exp(-osc u)/4 <= E0 < 1/4.
Proof: let f=exp(u/2)*v with periodic v. Then Af=exp(u/2)*(v'+v/2). The quotient ||Af||²/||f||² is at least exp(-osc u) times the unweighted quotient, which is >=1/4 by integrating the derivative cross term over the period. For the trial v=1 the weighted quotient is exactly 1/4. Equality at the infimum would force this trial to be a ground eigenfunction, but H exp(u/2)=(1/4-u'/2)exp(u/2), not an eigenfunction unless u is constant. Thus the inequality is strict for nonconstant u. This does not contradict constant negative curvature threshold theorems: K=-r''/(b² r) is no longer constant. It refutes only the mechanism that mean exponential volume law by itself fixes the exact 1/4 propagation threshold.

For u=epsilon*w, zero mean w and fixed period, nondegenerate periodic perturbation about the constant ground state gives
 V=1/4+epsilon*(w''-w')/2+epsilon²*w'^2/4,
 E0=1/4-epsilon²*mean(w²)/4+O(epsilon³).
Proof using Fourier modes exp(i q_n z), q_n=2pi*n/P: the first-order mean vanishes. Second-order diagonal term sum q_n² |w_n|²/4 minus virtual-excitation term sum (q_n⁴+q_n²)|w_n|²/(4 q_n²) equals -sum |w_n|²/4. This leading shift is independent of corrugation wavelengths at fixed RMS, not of the full geometry beyond leading order. For cosine or matched RMS random Fourier control mean(w²)=1/2, shift coefficient 1/8. Real physical prediction: two smooth guides with the same exponential shrink rate and different corrugation have different transmission onset; weak corrugations with equal logarithmic-radius variance shift onset equally to leading order. The physical angular frequency edge is (c/b)*sqrt(E0). A calibrated long low-loss axisymmetric guide with independently measured b,c,r(z) can test this by sweeping a radial wave and measuring net transmitted energy; finite lengths permit tunneling and round trips, so compare thickness convergence, not exact zero finite-guide transmission. No specific fabricated material assumed.

## Open-port experiment
Solve f''=(V-E)f over one cell for two independent initial conditions. Real monodromy M has det M=1 by Wronskian conservation. In the interior of a passband choose Bloch eigenvector (f,f') with positive current Im(conj(f)*f'); outgoing impedance Z=f'/f. Natural matching to straight lead at z=0 gives Y=Z-a(0), R=(ik-Y)/(ik+Y), k=sqrt(E). The physical transmitted flux relative to incident flux is T=Im(Y)*|1+R|²/k=1-|R|². The flux equality is algebraically guaranteed given Y; the independent determinant and band-edge cross-check below verify different parts of the numerical solve. It is actual steady-state port flux in the ideal semi-infinite periodic cusp, not an independently integrated pulse flux.
Controls: unmodulated exponential (T=0 below E=.25), and power-law radius r=(1+z)^-1, which has V=3/[4(1+z)²], asymptotic threshold zero, outgoing f=sqrt(1+z)*HankelH1_order1(k(1+z)); hence Y=1+k H1'(k)/H1(k). Also smooth random-phase *periodic* log-radius perturbation (not stochastic disorder on the half-line), Fourier weights proportional to [1,1/2,1/4,1/8], same mean square as cos(z). P=2pi, seed 6901, epsilon=.025,.05,.25,.5,1, selected not fitted. Bulk edge located by trace M=2 and independent Hermitian Fourier Galerkin matrix with modes -16..16 and -32..32. First attempt used the midpoint between E0 and .25; 9 cases passed but random epsilon=1 hit a higher stopband, no propagating Bloch eigenvector. Did not waive the positive current assertion: changed the sampling frequency for ALL cases to E=E0+0.1*(.25-E0), i.e. nearer the first edge, and reran. This sampling uses the independently computed edge, not a blind frequency prediction.

Executed in local Python container with numpy/scipy, DOP853 at rtol 2e-9 and 2e-12. Final ten rows all assertions passed, plus separate executed Fourier eigensolver cross-check for all ten. Columns kind, epsilon, E0, T at sampled E, T power-law control:
cos .025 .2499218955929593 .01111439854196467 .8707567080136129
cos .05 .24968782918016683 .022083492401293554 .870684772470734
cos .25 .24238731079406922 .10253318627366331 .8683952030718703
cos .5 .22168782098630566 .17844133663843248 .8613776705354961
cos 1 .1609535234747523 .2389264700232636 .8347638143569303
random .025 .24992143924496887 .011232228759843452 .8707565678514259
random .05 .2496841362461161 .022552455921022212 .8706836368051006
random .25 .2419068959639024 .11326933495010831 .8682413447060472
random .5 .2181440373941108 .2130841952017966 .8600906145437478
random 1 .14418450512663014 .30771164058878603 .8251780058101754
Unmodulated T=0 in all cases. Max edge shift between ODE tolerances 5.15e-11, max independent Fourier vs ODE discrepancy 3.94e-13; max determinant error 7.15e-13; flux balance max 4.45e-16. Scaled weak shift (.25-E0)/epsilon² in [.12486,.12635], prediction .125. No interval certification or physical apparatus. No arithmetic statistics or zeta resonance emergence tested. Geometry changed by design, not dynamically generated. Random profile is repeated and does not test localization. Scalar radial decoupling is exact for this axisymmetric model, not a proof about general transverse couplings.

Reproduction (OPENBLAS_NUM_THREADS=1 python ps69.py; main and Fourier checks executed separately, combined here):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import hankel1, h1vp
P=2*np.pi
rng=np.random.default_rng(6901)
ph=rng.uniform(0,2*np.pi,4)
w=np.array([1.,.5,.25,.125]); w/=np.linalg.norm(w)
n=np.arange(1,5)
def shape(z,kind):
 if kind=='cos': return np.cos(z),-np.sin(z),-np.cos(z)
 t=n*z+ph
 return np.dot(w,np.cos(t)), -np.dot(w*n,np.sin(t)), -np.dot(w*n*n,np.cos(t))
def coeff(z,e,kind):
 _,d,dd=shape(z,kind); a=(-1+e*d)/2
 return a*a+e*dd/2
def mon(E,e,kind,tol):
 def fun(z,y):
  m=y.reshape(2,2); return (np.array([[0.,1.],[coeff(z,e,kind)-E,0.]])@m).ravel()
 return solve_ivp(fun,[0,P],np.eye(2).ravel(),rtol=tol,atol=tol*.01,method='DOP853').y[:,-1].reshape(2,2)
def edge(e,kind,tol):
 grid=np.linspace(0,.25,51); vals=[np.trace(mon(E,e,kind,tol))-2 for E in grid]
 i=next(i for i in range(1,len(grid)) if vals[i]<0 and vals[i-1]>0)
 return brentq(lambda E:np.trace(mon(E,e,kind,tol))-2,grid[i-1],grid[i],xtol=1e-13)
def port(E,e,kind,tol):
 k=np.sqrt(E); M=mon(E,e,kind,tol); eig,vec=np.linalg.eig(M.astype(complex)); jflux=np.imag(np.conj(vec[0])*vec[1]); j=np.argmax(jflux)
 assert jflux[j]>1e-9 and abs(abs(eig[j])-1)<1e-6
 Z=vec[1,j]/vec[0,j]; a=(-1+e*shape(0,kind)[1])/2
 Y=Z-a; R=(1j*k-Y)/(1j*k+Y); tr=Y.imag/k*abs(1+R)**2
 return tr,abs(abs(R)**2+tr-1),abs(np.linalg.det(M)-1),float(np.trace(M)),float(Y.imag)
def power(E):
 k=np.sqrt(E)
 Y=1+k*h1vp(1,k)/hankel1(1,k);R=(1j*k-Y)/(1j*k+Y);tr=Y.imag/k*abs(1+R)**2
 return tr,abs(abs(R)**2+tr-1)
def uniform(E):
 k=np.sqrt(E); Z=1j*np.sqrt(E-.25) if E>.25 else -np.sqrt(.25-E)
 Y=Z+.5; R=(1j*k-Y)/(1j*k+Y);return Y.imag/k*abs(1+R)**2
if __name__=='__main__':
 for kind in ['cos','random']:
  for e in [.025,.05,.25,.5,1.]:
   a=edge(e,kind,2e-9); b=edge(e,kind,2e-12); E=b+.1*(.25-b)
   t,err,det,trace,j=port(E,e,kind,2e-12); t0=uniform(E); tp,ep=power(E)
   print(kind,e,'edge',b,'edge_error',abs(a-b),'scaled_shift',(.25-b)/e**2,'E',E,'flux',t,'uniform',t0,'power',tp,'budget',max(err,ep),'det',det,'trace',trace,flush=True)
   assert 0<b<.25 and abs(a-b)<1e-7 and t>0 and t0==0 and tp>0 and max(err,ep,det)<1e-8
   if e<=.05:assert abs((.25-b)/e**2-.125)<.002
 print('ALL ASSERTIONS PASSED')
 for kind in ['cos','random']:
  for e in [.025,.05,.25,.5,1.]:
   z=np.arange(512)*P/512;v=np.fft.fft([coeff(x,e,kind) for x in z])/512
   a=edge(e,kind,2e-12);out=[]
   for N in [16,32]:
    j=np.arange(-N,N+1);mat=np.diag(j*j)+v[(j[:,None]-j[None,:])%512];out.append(np.linalg.eigvalsh(mat)[0])
   print(kind,e,*out,abs(out[-1]-a))
   assert abs(out[-1]-a)<1e-9 and abs(out[-1]-out[0])<1e-6
```

## RESUME HERE
Manager audit: verify strict variational inequality and independent Fourier coefficient; note scoped falsification of mean exponential law as threshold selector, not a broad falsification of RH-as-physics. Do not send routine notification. Next: test a truly transverse symmetry-breaking geometric modulation with independent material parameters and reciprocal interchannel flux; compare against nonperiodic controls. PS68 incomplete fine-grid controls remain explicitly incomplete. No CI run or independent manager audit claimed. No arithmetic-specific discovery. P1/G1 open.
