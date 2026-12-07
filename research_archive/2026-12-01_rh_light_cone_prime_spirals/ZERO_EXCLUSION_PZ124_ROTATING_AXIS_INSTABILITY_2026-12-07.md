# P-Z124 — 2026-12-07 — Exact count of unstable modes of autonomously co-rotating stiffness axes

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped mechanical result. P1/G1 OPEN. Manager audit requested. Root AGENTS read, state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd openings inspected; current root CI summary 44a61cf5 reports PASS at 9e45f79, not certification of this work. BOARD 3525a638 through P-M131, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999 and CONE_ENERGY 66f5f61a inspected. Direct predecessor P-Z123 b0afff346d45ec22aa89cafbdd6f88190b9360d6 computed stationary flux, not a time-resolved stability result. Board and own main file searched for relative-equilibrium and co-rotation precedents; manager's different slider model and cone-energy mixed wave/rotor Hessian noted. No comprehensive search of auxiliary files or full historical transcripts; no literature novelty claim. No arithmetic inputs or fitted constants, no change to old files, schedules or protected workflows.

## Derivation: actual time-resolved growth, not section flux

Use P-Z122/123 autonomous planar oscillator with m=1 in scaled units, position x, lab velocity v, rotor angles theta_i and momenta L_i=I_i theta_dot_i, g_i>0, I_i>0, w>0:
H=(|v|²+w²|x|²+sum_i [L_i²/I_i+g_i(n_i·x)²])/2.
n_i=(cos theta_i,sin theta_i). Conserved J=x cross v+sum_i L_i. Time unit 1/omega_ref, length ell, energy m ell² omega_ref², inertia m ell², J m ell² omega_ref. Generalize to M finite axes. A nonzero-radius uniformly co-rotating configuration x=R(Omega t)(r,0), theta_i=Omega t+theta_i0 requires each torque vanish separately: n_i parallel or perpendicular to x. Define P the set parallel to x (including antiparallel), d_i=-g_i on P and +g_i otherwise. Torque-free relative equilibrium exists with Omega²=w²+sum_{i in P}g_i, J=Omega(r²+sum I_i), r>0. Thus for chosen positive Omega and fixed J need J/Omega>sum I_i.

In rotating Cartesian frame write x=(r+u,v_t), theta_i'=theta_i0+a_i, dots are physical time derivatives in scaled units. First-order equations:
u''-2Omega v_t'=0;
v_t''+2Omega u'+(sum_i d_i)v_t = r sum_i d_i a_i;
I_i a_i''=d_i r(v_t-r a_i).
The first integrates u'=2Omega v_t+C. For each nonzero characteristic exponent lambda, C=0. In mass-normalized coordinates q=(v_t,sqrt(I_1)a_1,...,sqrt(I_M)a_M), q''=-B q where B is real symmetric:
B00=4Omega²+sum d_i, B0i=Bi0=-r d_i/sqrt(I_i), Bii=r² d_i/I_i, Bij=0 for i,j>0 distinct.
Its quadratic form is exactly
q^T B q = 4Omega² v_t² + sum_i d_i(v_t-r a_i)².
The linear change (v_t,a_i)->(v_t,v_t-r a_i) is invertible because r>0; Sylvester inertia gives exactly |P| negative and M+1-|P| positive eigenvalues, no zero in B. Hence the full linearized first-order system has |P| exponentially growing/decaying pairs, M+1-|P| imaginary pairs and the remaining two zero roots. Nonzero modes automatically have zero first-order perturbations of conserved H and J, since these are linear first integrals of the variational equations. In particular, orthogonal co-rotation of two positive anisotropy axes with nonzero receiver displacement has exactly one growing mode, even at equal g. Two parallel-to-displacement axes have two; all perpendicular has none among nonzero modes. Neutral directions are not evidence for nonlinear stability. If x=0 this argument is singular; free-rotor solutions there are not excluded. No claim about arbitrary time-dependent relative angles, stable periodic motion, nonlinear global chaos or primes. The two-axis orthogonal crossing rate in P-Z123 cannot be interpreted as a stable collective orthogonal clock.

A directly falsifiable prediction: prepare a freely rotating planar resonator with two independently free calibrated stiffness axes and nonzero circular displacement. Measure Omega, r, I_i, w and g_i; then independently seed an angular/receiver perturbation along B's most negative eigenmode and measure early-time growth lambda=sqrt(-lambda_min(B)); use perpendicular-to-displacement control and both-parallel control at fixed J, adjust radius by the equilibrium equation, not by fitting growth. Inertia partition changes lambda while retaining the unstable-pair count. Uniform, inverse-index power and random stiffness profiles test genericity. Units of lambda are omega_ref. A fixed external servo would change the model. Laboratory complications: axis friction and torque, anisotropy calibration, imperfect initial orbit, finite angle perturbations and finite detection time. No claim of global instability of every possible rotor motion or universality for negative stiffness. This is ordinary autonomous mechanics, not an independently generated arithmetic spectrum.

## Executed local certificate

Local Python NumPy/SciPy, /tmp/pz124.py, exit 0. 24 parameter/alignment configurations (3 stiffness profiles normalized to total 2, 2 inertia splits at total 2, four alignment patterns), each two perturbation sizes, 48 nonlinear DOP853 integrations. J=5,w=1; selected test settings, no fitted physical values. Each initial J corrected exactly up to floating error by a common O(eps²) rotor-speed adjustment; trajectory energies and J sampled at 101 times. Independently differenced 8x8 full rotating-frame vector-field Jacobians match predicted eigenvalues (nearest bidirectional eigenvalue distances, not a rigorous multiplicity certificate; multiplicities follow from the analytic inertia proof). Max distance 7.4187323e-11; all analytic sign-count assertions passed. Max final perturbation relative vector discrepancy 1.2009688e-4, max growth-rate relative discrepancy 1.8371025e-5, growth rates 0.95088335 to 2.14348394, all-perpendicular max relative prediction discrepancy 2.3689631e-5. Max sampled relative energy drift 5.254387e-16; J drift 3.552714e-16. These are finite small-perturbation tests, not global nonlinear bounds. Random seed 124 happened to generate almost equal g values, so that control is weak; power profile independently breaks equality. No independent second nonlinear solver or lab. NumPy warns on 2D cross product but execution succeeded.

Replay of executed calculation:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
rng=np.random.default_rng(124)
profiles={'flat':np.ones(2),'power':np.arange(1,3,dtype=float)**(-.8),'random':rng.uniform(.4,1.6,2)}
profiles={n:2*a/a.sum() for n,a in profiles.items()}
J,w=5.,1.
R=np.array([[0.,-1.],[1.,0.]])
errs=[];drifts=[];jacerrs=[];rates=[];phaseerrs=[];jdrifts=[];nrun=0
for name,g in profiles.items():
 for I in [np.array([1.,1.]),np.array([.4,1.6])]:
  for parallel in [np.array([True,False]),np.array([False,True]),np.array([False,False]),np.array([True,True])]:
   d=g*np.where(parallel,-1,1);Om=np.sqrt(w*w+g[parallel].sum());r=np.sqrt(J/Om-I.sum());theta=np.where(parallel,0.,np.pi/2)
   M=np.zeros((3,3));M[0,0]=4*Om**2+d.sum();M[0,1:]=M[1:,0]=-r*d/np.sqrt(I);M[1:,1:]=np.diag(r*r*d/I)
   ev,Q=np.linalg.eigh(M);assert np.sum(ev<0)==parallel.sum()
   z0=np.r_[r,0.,0.,0.,theta,0.,0.]
   def f(t,z):
    x,v,a,b=z[:2],z[2:4],z[4:6],z[6:];n=np.array([np.cos(a),np.sin(a)]).T;np_=n@R.T;proj=n@x
    return np.r_[v,-2*Om*(R@v)+(Om**2-w*w)*x-(g*proj)@n,b,-g*proj*(np_@x)/I]
   def energy(z):
    x,v,a,b=z[:2],z[2:4],z[4:6],z[6:];n=np.array([np.cos(a),np.sin(a)]).T;vl=v+Om*R@x
    return (vl@vl+w*w*(x@x)+np.sum(g*(n@x)**2)+np.sum(I*(b+Om)**2))/2, np.cross(x,vl)+I@(b+Om)
   assert np.max(abs(f(0,z0)))<1e-13
   h=1e-5;F=np.column_stack([(f(0,z0+h*e)-f(0,z0-h*e))/(2*h) for e in np.eye(8)])
   act=np.sort_complex(np.linalg.eigvals(F));target=np.r_[0j,0j,np.sqrt(-ev+0j),-np.sqrt(-ev+0j)]
   err=max(np.max(np.min(abs(act[:,None]-target[None,:]),axis=0)),np.max(np.min(abs(act[:,None]-target[None,:]),axis=1)));jacerrs.append(err);assert err<2e-5
   for eps in [1e-6,1e-5]:
    if parallel.any():
     lam=np.sqrt(-ev[0]);q=Q[:,0];v,a=q[0],q[1:]/np.sqrt(I);u=2*Om*v/lam
     delta=np.r_[u,v,lam*u,lam*v,a,lam*a];T=np.log(30)/lam
     prediction=lambda t: delta*np.exp(lam*t)
    else:
     freq=np.sqrt(ev[0]);q=Q[:,0];v,a=q[0],q[1:]/np.sqrt(I)
     delta=np.r_[0.,v,2*Om*v,0.,a,0.,0.];T=2*np.pi/freq*1.25
     def prediction(t):
      co,si=np.cos(freq*t),np.sin(freq*t);return np.r_[2*Om*v/freq*si,v*co,2*Om*v*co,-freq*v*si,a*co,-freq*a*si]
    init=z0+eps*delta; E0,J0=energy(init);init[6:]+=(J-J0)/I.sum();E0,J0=energy(init)
    sol=solve_ivp(f,(0,T),init,t_eval=np.linspace(0,T,101),rtol=2e-12,atol=2e-13,method='DOP853');assert sol.success;nrun+=1
    normerr=np.linalg.norm((sol.y[:,-1]-z0)/eps-prediction(T))/np.linalg.norm(prediction(T));errs.append(normerr);assert normerr<.025
    Ejs=np.array([energy(z) for z in sol.y.T]);drifts.append(np.max(abs(Ejs[:,0]-E0))/E0);jdrifts.append(np.max(abs(Ejs[:,1]-J))/J)
    if parallel.any():
     qhist=np.vstack((sol.y[1],np.sqrt(I)[:,None]*(sol.y[4:6]-theta[:,None])));amp=q@qhist
     rate=np.log(abs(amp[-1]/amp[0]))/T;rates.append((lam,rate,abs(rate/lam-1)));assert abs(rate/lam-1)<.01
    else:phaseerrs.append(normerr)
   print(name,I,parallel.astype(int),'ev',ev,'J',J,'max last errs',errs[-2:])
assert max(drifts)<1e-9 and max(jdrifts)<1e-9
print('runs',nrun,'jac max',max(jacerrs),'err max',max(errs),'growth relative max',max(x[2] for x in rates),'growth range',min(x[0] for x in rates),max(x[0] for x in rates),'stable err max',max(phaseerrs),'energy max',max(drifts),'J max',max(jdrifts))
~~~

RESUME HERE: P1/G1 OPEN. Manager audit requested of fixed-J linearization, signed quadratic-form inertia, zero-root qualification and whether this closes the specific co-rotating orthogonal-clock hypothesis. Retire this rotor family as a direct arithmetic generator (does not exclude other nonstationary models). Next distinct test should use an independently generated protected temporal mode or physical input-output transfer with an arithmetic-specific discriminator, not another rotor threshold or static flux. Arithmetic echo tail remains unpaid; no substantial fundamental discovery or decisive falsification of broad hypothesis. No routine user notification. Historical retrieval incomplete, model and parameters investigator-selected, no independent lab/CI verification.
