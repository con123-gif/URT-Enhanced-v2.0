# SC93 — reciprocal impulse spectroscopy of autonomous broadband waves
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped short-time identities and local finite certificate; P1/G1 OPEN. Read root AGENTS, continuity protocol, state/log/protocol opening excerpts, BOARD M91 tail and earlier expanding-ring/Milne keyword matches, and exact SC92 checkpoint 3dc17287c3f227719b55f89619611211f6485fff. Prior SC92 long-time numerical spectral convergence failed; not reclassified. SC91 dispersion scaling and SC92 invariant dark sector remain scoped. SC18 was a prepared two-mode beat port; this is an independently prepared broadband, local response experiment. Full historical transcripts, other auxiliary records and CI not exhaustively retrieved. No literature novelty claim. No changes to old archive, physical gates, protected workflows, schedules or other lanes.

## Exact physical discriminator
Continue SC92's dimensionless conservative three-component lattice model i zdot_a = J_a(2z_a-z_a,next-z_a,prev)+sum_b G_ab (|z_b|²-rho_b) z_a, G=g M, M=((1,1,1),(1,1,-1),(1,-1,0)), rho=(.5,.5,1). Periodic N sites, J_a=κ_a/a_grid² in physical frequency units, g has frequency units with normalized density. Hamiltonian per site is mean sum_a [J_a|z_a,next-z_a|² + .5 (n_a-rho_a) sum_b G_ab(n_b-rho_b)]. Each species action mean n_a and H conserved after preparation. No prime or zeta frequencies. The impulse is a single calibrated phase imprint at t=0, not an external maintained pump. It is an independent spectroscopic probe, not a mechanism claimed to create arithmetic.

Let f_j real, and kick only species a by z_a,j -> exp(-i epsilon f_j) z_a,j. Let F_b(t)=mean f_j n_b,j(t) and R_ba=partial_epsilon F_b(t)|0, comparing trajectories from the same unperturbed state. Define w_a,j=Re(conj(z_a,j) z_a,j+1) at t=0 and symmetric weighted graph Laplacian
L_a v = 2 J_a [w_a,j(v_j-v_j+1)+w_a,j-1(v_j-v_j-1)].
L_a is symmetric in mean inner product but need not positive: coherence w can be negative. Local density continuity is n_dot_j=j_(j-1)-j_j, j_j=2 J_a Im(conj(z_j)z_j+1). Differentiating the kick gives delta n_a_dot(0)=-L_a f and R_aa'(0)=-<f,L_a f>=-2J_a mean w_a,j (f_j+1-f_j)^2. This depends on kinetic bond coherence, not merely density or onsite interaction energy.

For b != a, initial delta z_b and delta zdot_b are zero, because all initial densities unchanged. Differentiate the b equation once: i delta z_b''(0)=G_ba delta n_a'(0) z_b(0); other terms vanish. Thus delta z_b starts with a phase change -i (t²/2) G_ba delta n_a'(0) z_b(0). Its induced density-current response is delta n_b'(t)=-(t²/2) L_b G_ba delta n_a'(0)+O(t³). Integrate, giving the exact leading cross response
R_ba(t)= (t³/6) G_ba <f,L_b L_a f> + O(t⁴).
In particular R_ba(0)=R_ba'(0)=R_ba''(0)=0 and R_ba'''(0)=G_ba <f,L_b L_a f>. The smooth finite-dimensional conservative flow supports Taylor expansion; no uniform continuum remainder claimed. If probes differ, swapping f and h and source/receiver preserves the cubic coefficient by self-adjointness of L_a and symmetric G. This is a short-time reciprocity identity, NOT a claim of full-time reciprocity about arbitrary nonequilibrium states. No equilibrium, stationary spectrum, or temporal Fourier fitting is needed. A uniform field yields L_a proportional to ordinary discrete Laplacian: cubic response scales as product of the two physical dispersions and fourth power of small probe wavenumber; any generic arithmetic interpretation of this coefficient must account for its independent tunability. Signs are not fixed by positive wave action. For even N, staggering one source z_a,j by (-1)^j leaves all densities, interaction energy and species actions exactly unchanged, flips every source bond coherence and L_a sign, hence reverses its direct slope and cross cubic coefficient exactly; it changes kinetic energy and is not a matched total-energy comparison. For an experimental fixed lattice this is a preparation of a different carrier quasimomentum, not a gauge transformation of the Hamiltonian. A density-only threshold cannot determine this early wave response in this model. Scope: does not rule out other dynamics or RH-as-physics.

## Actual local execution
OPENBLAS_NUM_THREADS=1 python /tmp/sc93.py, exit 0, NumPy/SciPy. 18 broadband preparations (two power profiles, three phase types, three independent phase draws or deterministic chirp offsets), two paired carrier controls, three mediator dispersions, two independently kicked source species, two kick sizes/tolerances, plus/minus kick trajectories = 480. Each trajectory conserves its own energy; kick injects or removes energy, and different preparations are not assumed equal in total energy. No zeta target fed to dynamics or analysis. Central finite differences at epsilon=1e-3 and 5e-4; time samples .00125,.0025,.005,.01; diagnostic 6 R/t³ vs analytic coefficient (no fits). Both runs use max integration step .001; tolerance and kick jointly refined, not independent timestep/epsilon error decomposition. Local nonlinear trajectories, no late-time spectrum or stationary ensemble claim.

Output:
- max absolute energy discrepancy 1.7763568394002505e-15; max action discrepancy 5.551115123125783e-16.
- max relative direct slope error at t=.00125: 5.173582749252215e-06.
- max relative mediator cubic error at t=.00125: 0.00039242796561355167; at .01: 0.0005671273888102624.
- max kick+solver refinement relative discrepancy at .00125: 0.0004931636892018681. Shortest time is partly limited by subtractive cancellation; not extrapolated to t=0 numerically.
- density-matched low/staggered source, r=1: analytic direct slopes -0.6738320085159073,+0.6738320085159073; cubic coefficients +1.76561719090522,-1.76561719090522; observed +1.7654464556926541,-1.7656063278082001.
- broadband cubic coefficient ranges (r, kicked species 0 / 1): .5: [0.88280859545,0.91748438106] / [-0.93393769251,-0.88873201734]; 1: [1.76561719091,1.83496876212] / [-1.86787538502,-1.77746403468]; 2: [3.53123438181,3.66993752423] / [-3.73575077004,-3.55492806935]. These are finite ranges, not confidence intervals. All final assertions succeeded. No special golden inference; controls show ordinary coherence-weighted response, not arithmetic selection.

Reproduction (save as /tmp/sc93.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=32; ell=16.; J=(N/ell)**2; rho=np.array([.5,.5,1.]); M=np.array([[1.,1.,1.],[1.,1.,-1.],[1.,-1.,0.]])
phi=(1+np.sqrt(5))/2; rng=np.random.default_rng(931205); js=np.fft.fftfreq(N)*N; ids=np.flatnonzero((abs(js)<=4)&(js!=0)); f=np.cos(2*np.pi*3*np.arange(N)/N)
# independent source/receiver/mediator preparations, same species actions
Z=[]; labels=[]
for p in (0,2):
 for kind in ('random','golden','nongolden'):
  for rep in range(3):
   phase=rng.uniform(0,2*np.pi,(3,len(ids))) if kind=='random' else 2*np.pi*(phi**-2 if kind=='golden' else np.sqrt(2)-1)*(js[ids][None,:]**2+(np.arange(3)[:,None]+rep)*js[ids])
   h=np.zeros((3,N),complex);h[:,ids]=(1+abs(js[ids]))**(-p/2)*np.exp(1j*phase);h/=np.linalg.norm(h,axis=1,keepdims=True)
   z=np.sqrt(rho[:,None])*(1+.12*N*np.fft.ifft(h,axis=-1));z*=np.sqrt(rho[:,None]/np.mean(abs(z)**2,axis=-1,keepdims=True));Z.append(z);labels.append((p,kind,rep))
# identical density and local interaction energy; deliberately distinct kinetic energy
Z.extend([Z[0].copy(),Z[0].copy()]);Z[-1][0]*=(-1.)**np.arange(N);labels.extend([('pair','low'),('pair','staggered')]);Z=np.array(Z)
roll=lambda x,d:np.roll(x,d,axis=-1)

def L(z,j,v):
 w=np.real(z.conj()*roll(z,-1));return 2*j*(w*(v-roll(v,-1))+roll(w,1)*(v-roll(v,1)))
def simulate(z,r,a,eps,rtol):
 j=J*np.array([1.,1.,r]);g=1.;G=g*M
 def rhs(t,y):
  x=y.reshape(3,N);return (-1j*(j[:,None]*(2*x-roll(x,1)-roll(x,-1))+(G@(abs(x)**2-rho[:,None]))*x)).ravel()
 def H(x):
  n=abs(x)**2-rho[:,None];return np.mean(np.sum(j[:,None]*abs(x-roll(x,-1))**2+.5*n*(G@n),axis=0))
 ts=np.array([0,.01,.005,.0025,.00125]);ts=np.sort(ts)
 out=[]; en=0.; act=0.
 for s in [-1,1]:
  x=z.copy();x[a]*=np.exp(-1j*s*eps*f);h0=H(x)
  sol=solve_ivp(rhs,(0,ts[-1]),x.ravel(),t_eval=ts,method='DOP853',rtol=rtol,atol=rtol/20,max_step=.001)
  assert sol.success
  x=sol.y.T.reshape(-1,3,N);en=max(en,max(abs(H(v)-h0) for v in x));act=max(act,np.max(abs(np.mean(abs(x)**2,axis=-1)-rho)))
  out.append(np.mean(abs(x)**2*f,axis=-1))
 R=(out[1]-out[0])/(2*eps)
 La=L(z[a],j[a],f);slope=-np.mean(f*La);third=np.array([np.nan if b==a else G[b,a]*np.mean(f*L(z[b],j[b],La)) for b in range(3)])
 direct=R[1:,a]/ts[1:];cross=6*R[1:]/ts[1:,None]**3
 return slope,third,direct,cross,en,act
maxen=0.;maxact=0.;maxs=0.;maxt=0.;maxref=0.;ratios=[];pair=[];count=0
for z,label in zip(Z,labels):
 for r in (.5,1.,2.):
  for a in (0,1):
   b=2; x=simulate(z,r,a,1e-3,2e-12); y=simulate(z,r,a,5e-4,3e-14);count+=4
   slope,third,direct,cross,en,act=y
   maxen=max(maxen,en,x[4]);maxact=max(maxact,act,x[5]);maxs=max(maxs,abs(direct[0]-slope)/abs(slope));maxt=max(maxt,abs(cross[0,b]-third[b])/abs(third[b]));maxref=max(maxref,abs(cross[0,b]-x[3][0,b])/abs(third[b]));ratios.append((label,r,a,third[b],cross[0,b],cross[-1,b]))
   if label[0]=='pair' and r==1 and a==0:pair.append((label,slope,third[b],cross[0,b]))
print('trajectories',count,'max abs H',maxen,'action',maxact,'slope relative',maxs,'cubic relative',maxt,'kick+solver refinement relative',maxref)
print('pair',pair)
print('cubic coefficient ranges by r and source')
for r in (.5,1.,2.):
 for a in (0,1):
  vals=[q[3] for q in ratios if q[1]==r and q[2]==a and q[0][0]!='pair'];print(r,a,min(vals),max(vals))
print('max cubic relative by t endpoints',max(abs(q[4]/q[3]-1) for q in ratios),max(abs(q[5]/q[3]-1) for q in ratios))
assert maxen<1e-9 and maxact<1e-10 and maxs<.03 and maxt<.04 and maxref<.01
assert pair[0][1]*pair[1][1]<0 and pair[0][2]*pair[1][2]<0
~~~

## Manager handoff / RESUME HERE
Independent audit: check cubic sign using continuity and tangent variation, then test different readout/kick profiles and longer graph distance only if it yields a useful propagation-law discriminator. Exact prediction is local and short-time; no claim of global relaxation, universal frequency ratios, prime emergence, or new fundamental physical discovery. Investigator selected Hamiltonian, lattice, perturbation shapes and times. No matched total energy, no laboratory data, no independent CI, no late-time convergence. Next distinct step: separate actual frequency-generation mechanism from passive reciprocal spectroscopy; consider autonomous evolving geometry and test whether spectrum changes in a way not accounted for by independently measured kinetic bond coherence, rather than another chirp or long-time FFT sweep. No routine notification.