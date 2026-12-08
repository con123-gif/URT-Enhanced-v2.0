#!/usr/bin/env python3
# # Q161 annealed transverse and uniform-phase fluctuations; Q124 frequency-dependent history response
# Run 20261208T163417Z. Constructive conditional numerical candidate, not physical gate closure. Manager reproduction requested; no RH work.
# 
# ## Source and coordination
# Read claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading relevant docs/RESEARCH_STATE.md 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d; materialized all seven named Dec 8 archives and inspected their report openings, full preceding spectral normalization 153301Z and sibling source_interactions 162006Z, gauge_pole 162240Z, manager 162127Z private reports. Latest manager public REPORT blob 5a1eb2b4c44628ab10164146b37ed865ed90267c read; latest gauge/source REPORT paths returned 404, recovered from private checkpoint, not assumed publicly present. Source Q125/v61 hashes printed below. Prior.py is unchanged executable source from claude_team/cathedral_bots/spectral_normalization/runs/20261208T153301Z/certificate.py, verified blob 288fa8eb897989e049400153ae73eae186f71760; original definitions execute to independent tail test, not full source rerun. No measured values, frozen target comparison, divisor or fitted coefficient consumed. Legacy diagnostics printed by imported source are not used in new calculation. Source kappa=1/200 is sibling's declared control, not a derived coupling; zero is comparison. Original action and source files unchanged.
# 
# ## Constructive test 1: enlarge the annealed compact chart to 21 coordinates
# Use native Q161 factorized Wilson action S=-1/2 sum_q c_q sum_m log det(h_q(A)^2+kappa^2 mu_m^2), q=(1,2/3,1/3), c=(6,18,18), all 888 squared Q125 chiral masses from all 444 native histories, no spectral divisor. Finite NT=6 NS=2 stable nonflat Astar from gauge-pole worker at kappa=.005. One static parity k=(pi,pi,pi,0); use original path row j (four entries 1/8), u=8j, and nine-dimensional orthonormal basis B orthogonal to u and g=1-exp(-ikD). Exact row conservation. New field A(x)=Astar+b+(-1)^(k.x/pi)(a u+B y), b eleven uniform link phases; parity denotes exp(i k.x), not arbitrary exponent on real space. All ten physical parity link modes and eleven uniform phases included. No other momenta. For an exact action evaluation, momentum folding into 24 eight-dimensional spinor blocks retains all 48 finite sites; direct real-space equivalence verified by preceding worker. Uniform phases now vary inside original folded operator, not through spectral reweighting. Numerical Hessian at fixed Astar positive for both controls on tested subspace; full 481-dimensional Hessian at kappa=.005 was checked by sibling, not rerun here. Gradient FD residual .006 in extensive action; original exact stationarity theorem, floating-point cancellation likely. Astar need not be global minimum; zero-mass control only tested on this subspace.
# 
# At fixed a, integrate all 20 nuisance coordinates y,b with e^-S in a fixed Mahalanobis ellipsoid (radius 8 at a=0). This is a normalized restricted Euclidean measure, not full compact Haar quotient or physical history bath. Differentiation under finite fixed-domain integral gives F''=<S_aa>-Var(S_a), exact assuming smoothness/nonzero determinant. Compact chart may cover gauge-equivalent representatives and nearby wells; no global quotient claim. Joint 21-dimensional ellipsoid yields direct charge-one rectangle character, no ad hoc normalization: for complementary temporal path (i,j), opposite parity neighbor, closed loop angle 2(f_i+f_j); spatial closing links cancel because two-step endpoint has same parity. Average 2 sin²(theta/2) on exact-action importance sample. Contrast Gaussian prediction 1-exp(-ell^T H^-1 ell/2). Local path variance V*(row.u)^2 Var(a), V=48. This finite high-k quantity is not IR coupling or pole.
# 
# Initial Gaussian proposal had poor ESS (8.9/512 joint at kappa=.005); discarded as precise estimate, retained in private first_attempt.py and first_results.txt. Soft uniform eigenvalue about 1.62 compared with other uniform eigenvalues >2220. Adaptation derives proposal from one-dimensional exact action along soft eigenvector, not a measured target. In whitened eigenbasis, t in [-8,8] sampled from piecewise-constant midpoint weights exp(-Esoft(mid)), remaining stiff coordinates standard normals. Truncate same radius-8 ball. Actual importance factor exp(-DeltaS+Esoft(mid)+||z||²/2); exact proposal correction for piecewise-constant density, constants cancel in normalized expectation. Independent scrambled Sobol grids 512 and 1024, two joint and two conditional samples per control. Soft cost is non-Gaussian/periodic; no quartic approximation used. Conditional ESS 889/901, joint ESS 880 (kappa=.005); kappa=0 comparable. All free-energy FD identities pass (relative error <3e-10, internal identity not independent proof of quadrature convergence). Covariance .0843 -> .0864, compared with Gaussian Schur covariance .00130; screened curvature 49988.728 -> 49985.988. Thus toron and other parity fluctuations increase the covariance by a factor ~66 relative to this local Gaussian chart, but absolute effect remains ~1.7e-6 of the diamagnetic term. The two resolutions' joint Wilson losses differ by several percent; no high-precision claim. Fine local variance response .00023224 versus Gaussian .00024002, differences consistent with limited randomized quadrature resolution. Zero-mass control similar. Note conditional and joint ellipsoids differ; neither is unrestricted Haar or the exact marginal of the other. No absolute physical alpha extracted. Full stable larger lattice, global gauge measure, IR Wilson loop scaling, vertex dynamics remain missing. No claim every mode is screened weakly.
# 
# ## Constructive test 2: native Q124 two-time current kernel, without selecting a spectral mass
# Reuse original Q124 reversible graph (444 vertices, 1032 edges), all 312 zero-wedge edges included, native dt=1/13 and declared beta=3 with beta=0 control. Let a,b be forward/reverse rates, c=pi_x a=pi_y b; D0 symmetric discriminant of reversible transition matrix. Oriented increments J_xy are original Q125 exact wedge field. Define v_x=(sum_y c_xy J_xy)/sqrt(pi_x), w0=2 sum_edges c J². At stationarity, zero mean, C(0)=w0. For l>=1, condition on arrival of first edge and departure of last: detailed balance and J_yx=-J_xy give C(l)=-v^T D0^(l-1) v. Thus for normalized eigenvectors q_r, z_r=(q_r.v)^2, eigenvalues lambda_r<1 (stationary vector orthogonal exactly), spectral density
# P(omega)=w0-2 sum_r z_r (cos(omega)-lambda_r)/(1-2 lambda_r cos(omega)+lambda_r²).
# This is exact discrete-time stationary current PSD, no hidden temperature or external target. It reproduces source-worker DC correction but adds the full frequency dependence and finite-window variance. Since D0 PSD (native 13-bit update is positive), each fraction decreases with omega on [0,pi]; P increases there. Zero frequency .198984697523, Nyquist .205461100082 at beta=3; beta=0 gives 4.01567931975 -> 4.77042785705. Four independent finite-window comparisons per beta (2,8,32,64 ticks) using repeated matrix propagation versus spectral sum pass <1e-11; direct lag-one conditioning and PSD positivity controls pass. This is genuine connected internal history current kernel, not 4D electromagnetic current or retarded quantum response. Declared beta not derived; physical time conversion and map from this internal edge current to spatial charge-one Wilson link are missing. No direct identification with P5 population.
# 
# ## Next repair / handoff
# Gauge-pole worker: use adaptive exact soft-coordinate quadrature (not Gaussian toron integration), then gauge-equivalence quotient or periodic toron integration on full compact domain, with commensurate lower physical momenta. At each stable branch calculate both direct rectangle correlator and connected Hessian. Source-interactions worker: derive Ward-compatible spatial coupling of the above time-dependent current kernel from Q124/Q125/NOV7 rather than inserting an effective screening coefficient. Manager: independently replay exact stationary covariance identity and compare gauge normalization; no gate closure until joint space-time charge-one kernel identified. Existing first attempt archived privately; no original changes. No independent manager validation yet.
# 
# ## Reproduction
# From repository checkout or extracted final_selection/charged_native (contains research_archive), save the exact prior certificate at the above path as prior.py alongside this certificate. Run OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT. Dependencies NumPy SciPy SymPy; original source dependencies. No target or measured input in new action. All final assertions passed in sandbox. Exact stdout appended below in publication and preserved separately in private checkpoint.
"""Q161 annealed local transverse/toron response and Q124 dynamic current.
Usage: OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT
prior.py = preceding 153301Z certificate (unchanged).
"""
import sys
from pathlib import Path
exec(compile(Path(__file__).with_name('prior.py').read_text().split('for kap in [0.,1/200]:')[0], 'prior.py','exec'))
from scipy.stats import qmc, norm
from scipy.special import logsumexp
B=null_space(np.stack([1-signs,u]));T=np.column_stack([u,B]);assert B.shape==(11,9) and np.max(abs(row@B))<1e-14
# 10 physical parity coordinates + 11 uniform phases, no gauge direction.
for kap in [1/200,0.]:
 _,jj=np.unique(np.round(mu*kap*kap,12),return_inverse=True);w=np.bincount(jj);m=np.bincount(jj,weights=mu*kap*kap)/w
 def action(z):
  f=T@z[:10];A=Astar+z[10:];out=0.
  for q,c in pairs:
   x=np.exp(1j*(base[ix]+q*A));y=np.exp(1j*(base[iy]+q*A));co=np.cos(q*f);si=1j*np.sin(q*f)
   def fw(v,t):return np.einsum('pj,j,jab->pab',v,t,P)
   def diag(v):
    t=fw(v,co);return (3*r+1-M)*g5+t+t.conj().transpose(0,2,1)
   a=diag(x);b=diag(y);off=fw(y,si)+fw(x,si).conj().transpose(0,2,1)
   h=np.concatenate([np.concatenate([a,off],2),np.concatenate([off.conj().transpose(0,2,1),b],2)],1)
   ev=np.linalg.eigvalsh(h)**2;out-=.5*c*np.sum(np.log(np.maximum(ev[:,:,None]+m,1e-300))*w)
  return out
 s0=action(np.zeros(21));eye=np.eye(21);e=2e-4;H=np.zeros((21,21));grad=np.zeros(21)
 for i in range(21):
  p0=action(e*eye[i]);m0=action(-e*eye[i]);H[i,i]=(p0+m0-2*s0)/e**2;grad[i]=(p0-m0)/(2*e)
  for j in range(i):
   if (i<10)!=(j<10):continue
   H[i,j]=H[j,i]=sum(a*b*action(e*(a*eye[i]+b*eye[j])) for a,b in product([-1,1],repeat=2))/(4*e**2)
 print('kappa',kap,'S0',s0,'gradient norm',np.linalg.norm(grad),'parity eig',np.linalg.eigvalsh(H[:10,:10]),'uniform eig',np.linalg.eigvalsh(H[10:,10:]),flush=True)
 if np.linalg.eigvalsh(H).min()<=0:print('unstable control rejected',flush=True);continue
 C=np.linalg.inv(H);inv=np.linalg.inv(H[1:,1:]);screen=H[0,1:]@inv@H[1:,0];print('Haa',H[0,0],'Gaussian covariance',screen,'Schur',H[0,0]-screen,'path response',V*(row@u)**2*C[0,0],flush=True)
 paths=[]
 for i in np.where(u)[0]:
  j=lookup[tuple(np.r_[1,-1-D[i,1:]])];assert signs[i]==signs[j]==1
  ell=np.zeros(11);ell[i]+=2;ell[j]+=2;paths.append(np.r_[ell@T,np.zeros(11)])
 paths=np.array(paths)
 # Proposal adaptation: the uniform soft eigenvector has a non-Gaussian periodic cost.
 # Exact-action one-dimensional midpoint proposal and Gaussian hard-mode proposal.
 # Retain the same radius-8 ellipsoid; correct every sample by its actual proposal density.
 h0,U0=np.linalg.eigh(H[10:,10:]);soft=np.r_[np.zeros(10),U0[:,0]/np.sqrt(h0[0])]
 edges=np.linspace(-8,8,513);mid=(edges[:-1]+edges[1:])/2;Esoft=np.array([action(t*soft)-s0 for t in mid]);psoft=np.exp(-Esoft-logsumexp(-Esoft));cdf=np.r_[0.,np.cumsum(psoft)];cdf[-1]=1.
 print('soft eigenvalue',h0[0],'soft midpoint cost at 1 sigma',Esoft[np.argmin(abs(mid-1))],'proposal soft rms',np.sqrt(psoft@(mid*mid)),flush=True)
 def sample(cov,dim,power,seed):
  # Soft coordinate is an exact eigenmode of both joint and conditional Hessian.
  vals,Q=np.linalg.eigh(cov);v=soft[-dim:];ix0=np.argmax(abs(Q.T@v));assert abs(abs(Q[:,ix0]@v)/np.linalg.norm(v)-1)<1e-8
  hard=np.delete(Q,ix0,axis=1)*np.sqrt(np.delete(vals,ix0));v0=Q[:,ix0]*np.sqrt(vals[ix0]);assert np.linalg.norm(v0-v)<1e-7 or np.linalg.norm(v0+v)<1e-7
  x=qmc.Sobol(dim,scramble=True,seed=seed).random_base2(power);idx=np.clip(np.searchsorted(cdf,x[:,0],side='right')-1,0,len(mid)-1);f=(x[:,0]-cdf[idx])/psoft[idx];t=edges[idx]+(edges[1]-edges[0])*f
  z=norm.ppf(x[:,1:]);R2=(z*z).sum(1);keep=R2+t*t<=64.;return t[keep,None]*v+z[keep]@hard.T,R2[keep]+2*Esoft[idx[keep]]
 for power,seed in [(9,12),(10,32)]:
  Z,R2=sample(inv,20,power,seed);X=np.c_[np.zeros(len(Z)),Z];de=np.array([action(x)-s0 for x in X]);lw=-de+R2/2;prob=np.exp(lw-logsumexp(lw));ess=1/(prob@prob)
  dx=1e-4;plus=np.array([action(x+dx*eye[0])-s0 for x in X]);minus=np.array([action(x-dx*eye[0])-s0 for x in X]);J=(plus-minus)/(2*dx);dia=(plus+minus-2*de)/dx**2;mean=prob@J;cv=prob@(J-mean)**2;dia=prob@dia;fd=(-logsumexp(-plus+R2/2)-logsumexp(-minus+R2/2)+2*logsumexp(lw))/dx**2
  print('conditional',power,'n',len(X),'ESS',ess,'mean current',mean,'dia',dia,'cov',cv,'screened',dia-cv,'direct FD',fd,'relative error',abs(fd-dia+cv)/abs(dia-cv),'max log weight',lw.max(),flush=True)
  assert abs(fd-dia+cv)<.003*abs(dia-cv)
  X,R2=sample(C,21,power,seed+1);de=np.array([action(x)-s0 for x in X]);lw=-de+R2/2;prob=np.exp(lw-logsumexp(lw));ess=1/(prob@prob)
  loss=prob@(2*np.sin(X@paths.T/2)**2);control=-np.expm1(-np.einsum('ij,jk,ik->i',paths,C,paths)/2);var=prob@(X[:,0]-prob@X[:,0])**2;print('joint',power,'ESS',ess,'Wilson losses',loss,'Gaussian',control,'path variance response',V*(row@u)**2*var,'relative loss',loss/control-1,flush=True)
# Different route: actual Q124 reversible history current power spectrum.
# Original transition kernel, not new spectral masses. beta=3 archived, beta=0 control.
n=444;i,j=np.array([(i,j) for i,j,b in d['links']]).T;J=np.array([float(d['jfield'][x,y][0])+math.sqrt(5)*float(d['jfield'][x,y][1]) for x,y in zip(i,j)]);E=np.asarray(d['charge']['H'])[d['masks']]
for beta in [3.,0.]:
 pi=np.exp(-beta*(E-E.min()));pi/=pi.sum();s=np.sqrt(pi);a=1/(13*(1+np.exp(beta*(E[j]-E[i]))));b=1/(13*(1+np.exp(beta*(E[i]-E[j]))));c=pi[i]*a;diag=np.bincount(i,a,minlength=n)+np.bincount(j,b,minlength=n)
 D0=np.diag(1-diag);D0[i,j]=D0[j,i]=np.sqrt(a*b);lam,Q=eigh(D0);assert abs(lam[-1]-1)<1e-12 and lam[0]>-1e-12
 v=(np.bincount(i,c*J,minlength=n)-np.bincount(j,c*J,minlength=n))/s;z=(Q.T@v)**2;assert z[-1]<1e-22;lam=lam[:-1];z=z[:-1];rawvar=2*np.sum(c*J**2)
 def psd(omega):return rawvar-2*np.sum(z*(np.cos(omega)-lam)/(1-2*lam*np.cos(omega)+lam*lam))
 # lag>=1 covariance is negative v^T D0^(lag-1) v. Direct two-transition test.
 incoming=-v*s;outgoing=v/s;direct=incoming@outgoing;assert abs(direct+z.sum())<1e-12
 print('history beta',beta,'raw',rawvar,'lag1',direct,'DC',psd(0),'omega/pi and PSD',[(float(x),float(psd(np.pi*x))) for x in [0.,.01,.1,.25,.5,1.]],flush=True)
 # Finite-window independently evaluated via repeated matrix propagation vs eigenmode formula.
 state=v.copy();lags=[]
 for k in range(1,65):lags.append(-v@state);state=D0@state
 for L in [2,8,32,64]:
  direct=rawvar+2*sum((1-k/L)*lags[k-1] for k in range(1,L));spec=rawvar-2*sum((1-k/L)*np.sum(z*lam**(k-1)) for k in range(1,L));assert abs(direct-spec)<1e-11;print('window ticks',L,'variance/tick',direct,flush=True)
 assert min(psd(x) for x in np.linspace(0,np.pi,101))>=0
 print('history finite-frequency controls pass; not 4D current',flush=True)

# === Exact captured stdout ===
# Ground state theorem: phi-centre gives 60, 30+30; robust 1<t<3: PASS
# All five 190-cochain Hodge-Dirac Tr D²=720, Tr D⁴=3456: PASS
# Full H64 source isometry and native 18/16 hidden energies: EXACT PASS
# Moving chiral source: every minimal edge exactly ±8/√15, skew and zero divergence: EXACT PASS
# Ground network 30+30 rectified icosahedron; charpoly λ^12(λ²+5)^4(λ²+8)^5: EXACT PASS
# Spontaneous triplet contact spectrum: 1/2, (15±√5)/20 for ALL 60: PASS
# golden epsilon 0.0032521976748036952 per-track delta 0.000135508236450153976
# CONDITIONAL 24-step signed current: 0.00325219765489755466
# CONDITIONAL 24-step entropy production: 8.81399137604988185e-07
# Exact resolvent of iB: 12/z + 8z/(z²-5) + 10z/(z²-8)
# Unitary 24-return trace: 12 + 8cos(√5 ε) + 10cos(2√2 ε)
# PHYSICAL ARF STATUS: OPEN; no photon/fermion source-to-current identification
# MOVING CATHEDRAL ARF CANDIDATE CERTIFICATE: PASS
# Exact 444 Q(phi) source norm-square classes Counter({(np.int64(32), np.int64(-16)): 180, (np.int64(24), np.int64(-12)): 120, (np.int64(40), np.int64(-12)): 120, (np.int64(48), np.int64(-16)): 24})
# All 1032 original charged Q96 links unitary+Ward, residual 4.010176434476845e-16 4.443370959115839e-16 minimum dot -0.3568220897730901
# CPTP charge-preserving 444*96 Kraus instrument: conditional PASS
# No singular charged axis at barrier; no physical time or 4D alpha claim
# Q124 NATIVE CHARGED BARRIER EXTENSION: PASS
# EXACT 1032 original all-five hidden wedge currents Counter({(False, Fraction(0, 1), Fraction(-8, 5)): 240, (False, Fraction(0, 1), Fraction(8, 5)): 240, (False, Fraction(0, 1), Fraction(0, 1)): 240, (False, Fraction(4, 1), Fraction(12, 5)): 120, (False, Fraction(-4, 1), Fraction(-12, 5)): 120, (True, Fraction(0, 1), Fraction(0, 1)): 72})
# EXACT nonzero amplitude ratio phi^2 and sum J^2 4608*sqrt(5) + 16896
# EXACT Tr(Hch^2) on 444 x 96 884736*sqrt(5) + 3244032
# All 1032 Q96 charged intertwiners; 720 nonzero source-weighted blocks: PASS
# source hashes 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
# static k [3.14159265 3.14159265 3.14159265 0.        ] Wilson row [0.    0.    0.    0.    0.    0.125 0.125 0.125 0.125 0.    0.   ] integer source direction [0 0 0 0 0 1 1 1 1 0 0] history sum squares 108799.20496127623
# kappa 0.005 S0 -4806396.744677602 gradient norm 0.005985979400797967 parity eig [ 11530.58338422  11662.29172671  11692.63039094  11950.77903582
#   12031.73186809  12467.68554032  35003.89268064  49996.14355352
#  451918.302657   580566.18714336] uniform eig [1.62374196e+00 2.22026769e+03 2.22027790e+03 2.58665638e+03
#  3.57662444e+03 4.41184593e+03 4.41185991e+03 5.27722883e+03
#  2.86869864e+05 2.86869900e+05 5.23481788e+05]
# Haa 49996.143206954 Gaussian covariance 0.0012974925247300887 Schur 49996.141909461476 path response 0.000240018520263642
# soft eigenvalue 1.6237419576771313 soft midpoint cost at 1 sigma 0.5482549713924527 proposal soft rms 3.7226734149030998
# conditional 9 n 454 ESS 447.373360933279 mean current -0.003887953812736481 dia 49988.81238219727 cov 0.08429258864888993 screened 49988.72808960862 direct FD 49988.728078709246 relative error 2.1803664757489222e-10 max log weight 0.5118216040479862
# joint 9 ESS 439.2716510711211 Wilson losses [0.0003323  0.00032321 0.00032321 0.0003323 ] Gaussian [0.00032731 0.00032731 0.00032731 0.00032731] path variance response 0.00024089042336764254 relative loss [ 0.01524922 -0.01252915 -0.01252915  0.01524922]
# conditional 10 n 901 ESS 888.7546214638029 mean current -0.001411736785955088 dia 49986.07425000581 cov 0.0864050524242679 screened 49985.987844953386 direct FD 49985.987833700565 relative error 2.2511953344025233e-10 max log weight 0.4859453605273174
# joint 10 ESS 880.2969203018324 Wilson losses [0.00031607 0.00032688 0.00032688 0.00031607] Gaussian [0.00032731 0.00032731 0.00032731 0.00032731] path variance response 0.00023223630999491803 relative loss [-0.0343477  -0.00132542 -0.00132542 -0.0343477 ]
# kappa 0.0 S0 -4803376.202654398 gradient norm 0.005992703008256013 parity eig [ 11548.85154247  11681.60295922  11710.89523018  11970.68648954
#   12056.21357601  12492.04035026  35069.10190948  50094.16525906
#  452683.57446825 581410.61937579] uniform eig [1.61060258e+00 2.22540079e+03 2.22541453e+03 2.58998462e+03
#  3.58177533e+03 4.42016986e+03 4.42017373e+03 5.28500619e+03
#  2.87089612e+05 2.87089620e+05 5.24297713e+05]
# Haa 50094.16490793228 Gaussian covariance 0.0013152451603737582 Schur 50094.163592687124 path response 0.00023954886436614324
# soft eigenvalue 1.610602575522897 soft midpoint cost at 1 sigma 0.25346744153648615 proposal soft rms 3.7319782793766065
# conditional 9 n 453 ESS 445.87646298658274 mean current 0.000540127137427267 dia 50081.61605412497 cov 0.09756142027020931 screened 50081.5184927047 direct FD 50081.518480915576 relative error 2.3539868660983365e-10 max log weight 0.5705547154195987
# joint 9 ESS 441.4134235636016 Wilson losses [0.00032525 0.00032862 0.00032862 0.00032525] Gaussian [0.00032672 0.00032672 0.00032672 0.00032672] path variance response 0.00023985202584506394 relative loss [-0.00451245  0.00579958  0.00579958 -0.00451245]
# conditional 10 n 900 ESS 887.0335466894243 mean current -0.0017703515659900288 dia 50084.01572478563 cov 0.08625421060520871 screened 50083.92947057503 direct FD 50083.92945917705 relative error 2.2757750694905704e-10 max log weight 0.7635593543352641
# joint 10 ESS 884.3161437019982 Wilson losses [0.00032088 0.00032814 0.00032814 0.00032088] Gaussian [0.00032672 0.00032672 0.00032672 0.00032672] path variance response 0.0002367794941566268 relative loss [-0.01788422  0.00435942  0.00435942 -0.01788422]
# history beta 3.0 raw 0.20448857817905888 lag1 -0.0008264842159159332 DC 0.19898469752305414 omega/pi and PSD [(0.0, 0.19898469752305414), (0.01, 0.19903548598605417), (0.1, 0.2018700015570787), (0.25, 0.20446400260197622), (0.5, 0.20526501595902322), (1.0, 0.20546110008237367)]
# window ticks 2 variance/tick 0.20366209396314294
# window ticks 8 variance/tick 0.20114391298567993
# window ticks 32 variance/tick 0.19955738640712098
# window ticks 64 variance/tick 0.19927104508050555
# history finite-frequency controls pass; not 4D current
# history beta 0.0 raw 4.71237027725555 lag1 -0.05359161211578228 DC 4.015679319750377 omega/pi and PSD [(0.0, 4.015679319750377), (0.01, 4.041579965422748), (0.1, 4.606790737110159), (0.25, 4.741067628607931), (0.5, 4.7652226947214595), (1.0, 4.770427857047648)]
# window ticks 2 variance/tick 4.658778665139768
# window ticks 8 variance/tick 4.432990300807357
# window ticks 32 variance/tick 4.156519859415939
# window ticks 64 variance/tick 4.086435386215304
# history finite-frequency controls pass; not 4D current

# === Initial Gaussian proposal captured stdout (not used as precision result) ===
# Ground state theorem: phi-centre gives 60, 30+30; robust 1<t<3: PASS
# All five 190-cochain Hodge-Dirac Tr D²=720, Tr D⁴=3456: PASS
# Full H64 source isometry and native 18/16 hidden energies: EXACT PASS
# Moving chiral source: every minimal edge exactly ±8/√15, skew and zero divergence: EXACT PASS
# Ground network 30+30 rectified icosahedron; charpoly λ^12(λ²+5)^4(λ²+8)^5: EXACT PASS
# Spontaneous triplet contact spectrum: 1/2, (15±√5)/20 for ALL 60: PASS
# golden epsilon 0.0032521976748036952 per-track delta 0.000135508236450153976
# CONDITIONAL 24-step signed current: 0.00325219765489755466
# CONDITIONAL 24-step entropy production: 8.81399137604988185e-07
# Exact resolvent of iB: 12/z + 8z/(z²-5) + 10z/(z²-8)
# Unitary 24-return trace: 12 + 8cos(√5 ε) + 10cos(2√2 ε)
# PHYSICAL ARF STATUS: OPEN; no photon/fermion source-to-current identification
# MOVING CATHEDRAL ARF CANDIDATE CERTIFICATE: PASS
# Exact 444 Q(phi) source norm-square classes Counter({(np.int64(32), np.int64(-16)): 180, (np.int64(24), np.int64(-12)): 120, (np.int64(40), np.int64(-12)): 120, (np.int64(48), np.int64(-16)): 24})
# All 1032 original charged Q96 links unitary+Ward, residual 4.010176434476845e-16 4.443370959115839e-16 minimum dot -0.3568220897730901
# CPTP charge-preserving 444*96 Kraus instrument: conditional PASS
# No singular charged axis at barrier; no physical time or 4D alpha claim
# Q124 NATIVE CHARGED BARRIER EXTENSION: PASS
# EXACT 1032 original all-five hidden wedge currents Counter({(False, Fraction(0, 1), Fraction(-8, 5)): 240, (False, Fraction(0, 1), Fraction(8, 5)): 240, (False, Fraction(0, 1), Fraction(0, 1)): 240, (False, Fraction(4, 1), Fraction(12, 5)): 120, (False, Fraction(-4, 1), Fraction(-12, 5)): 120, (True, Fraction(0, 1), Fraction(0, 1)): 72})
# EXACT nonzero amplitude ratio phi^2 and sum J^2 4608*sqrt(5) + 16896
# EXACT Tr(Hch^2) on 444 x 96 884736*sqrt(5) + 3244032
# All 1032 Q96 charged intertwiners; 720 nonzero source-weighted blocks: PASS
# source hashes 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
# static k [3.14159265 3.14159265 3.14159265 0.        ] Wilson row [0.    0.    0.    0.    0.    0.125 0.125 0.125 0.125 0.    0.   ] integer source direction [0 0 0 0 0 1 1 1 1 0 0] history sum squares 108799.20496127623
# kappa 0.005 S0 -4806396.744677602 gradient norm 0.005985979400797967 parity eig [ 11530.58338422  11662.29172671  11692.63039094  11950.77903582
#   12031.73186809  12467.68554032  35003.89268064  49996.14355352
#  451918.302657   580566.18714336] uniform eig [1.62374196e+00 2.22026769e+03 2.22027790e+03 2.58665638e+03
#  3.57662444e+03 4.41184593e+03 4.41185991e+03 5.27722883e+03
#  2.86869864e+05 2.86869900e+05 5.23481788e+05]
# Haa 49996.143206954 Gaussian covariance 0.0012974925247300887 Schur 49996.141909461476 path response 0.000240018520263642
# conditional 8 n 256 ESS 14.04997795416819 mean current -0.06098417632996269 dia 50013.38802143283 cov 0.05334335410878521 screened 50013.334678078725 direct FD 50013.33466676527 relative error 2.2620865328647563e-10 max log weight 4.838940545726311
# joint 8 ESS 17.234164942909334 Wilson losses [0.0002607  0.00022333 0.00022333 0.0002607 ] Gaussian [0.00032731 0.00032731 0.00032731 0.00032731] path variance response 0.00018232940472351816 relative loss [-0.20350181 -0.31769412 -0.31769412 -0.20350181]
# conditional 9 n 512 ESS 72.94862381316025 mean current -0.05409028869955319 dia 49974.1234894241 cov 0.08550717087454202 screened 49974.03798225323 direct FD 49974.03796878075 relative error 2.695894506957365e-10 max log weight 4.088406888766977
# joint 9 ESS 8.900190090199725 Wilson losses [0.00026926 0.00024638 0.00024638 0.00026926] Gaussian [0.00032731 0.00032731 0.00032731 0.00032731] path variance response 0.00015173778820845818 relative loss [-0.17734401 -0.24725836 -0.24725836 -0.17734401]
# kappa 0.0 S0 -4803376.202654398 gradient norm 0.005992703008256013 parity eig [ 11548.85154247  11681.60295922  11710.89523018  11970.68648954
#   12056.21357601  12492.04035026  35069.10190948  50094.16525906
#  452683.57446825 581410.61937579] uniform eig [1.61060258e+00 2.22540079e+03 2.22541453e+03 2.58998462e+03
#  3.58177533e+03 4.42016986e+03 4.42017373e+03 5.28500619e+03
#  2.87089612e+05 2.87089620e+05 5.24297713e+05]
# Haa 50094.16490793228 Gaussian covariance 0.0013152451603737582 Schur 50094.163592687124 path response 0.00023954886436614324
# conditional 8 n 256 ESS 14.030570745506969 mean current -0.06123862701815505 dia 50111.52395972234 cov 0.05346257304058283 screened 50111.4704971493 direct FD 50111.470485880716 relative error 2.2487035033007958e-10 max log weight 4.836058325875294
# joint 8 ESS 17.26033330739326 Wilson losses [0.00026039 0.00022281 0.00022281 0.00026039] Gaussian [0.00032672 0.00032672 0.00032672 0.00032672] path variance response 0.0001820327439425449 relative loss [-0.20302792 -0.31804119 -0.31804119 -0.20302792]
# conditional 9 n 512 ESS 72.79897156448612 mean current -0.05435914511454293 dia 50072.09659939462 cov 0.08578944089495366 screened 50072.010809953725 direct FD 50072.01079667567 relative error 2.6517925238986854e-10 max log weight 4.08748215995619
# joint 9 ESS 9.056564101871201 Wilson losses [0.00026978 0.00024701 0.00024701 0.00026978] Gaussian [0.00032672 0.00032672 0.00032672 0.00032672] path variance response 0.00015211384278854137 relative loss [-0.17428097 -0.24396699 -0.24396699 -0.17428097]
# history beta 3.0 raw 0.20448857817905888 lag1 -0.0008264842159159332 DC 0.19898469752305414 omega/pi and PSD [(0.0, 0.19898469752305414), (0.01, 0.19903548598605417), (0.1, 0.2018700015570787), (0.25, 0.20446400260197622), (0.5, 0.20526501595902322), (1.0, 0.20546110008237367)]
# window ticks 2 variance/tick 0.20366209396314294
# window ticks 8 variance/tick 0.20114391298567993
# window ticks 32 variance/tick 0.19955738640712098
# window ticks 64 variance/tick 0.19927104508050555
# history finite-frequency controls pass; not 4D current
# history beta 0.0 raw 4.71237027725555 lag1 -0.05359161211578228 DC 4.015679319750377 omega/pi and PSD [(0.0, 4.015679319750377), (0.01, 4.041579965422748), (0.1, 4.606790737110159), (0.25, 4.741067628607931), (0.5, 4.7652226947214595), (1.0, 4.770427857047648)]
# window ticks 2 variance/tick 4.658778665139768
# window ticks 8 variance/tick 4.432990300807357
# window ticks 32 variance/tick 4.156519859415939
# window ticks 64 variance/tick 4.086435386215304
# history finite-frequency controls pass; not 4D current
