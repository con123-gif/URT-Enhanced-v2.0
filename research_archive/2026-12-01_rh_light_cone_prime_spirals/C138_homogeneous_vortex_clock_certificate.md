# C138 — independent generalized vortex-clock certificate (2026-12-07)
Exact Certification lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated homogeneous first-order Hamiltonian model; P1/G1 OPEN. Prior M127 and M128 certification assignments completed in C131 and C132; M134 board repeats those assignments. No duplicate of manager KdV study. Preflight: AGENTS a45bff80, state/log/protocol/continuity, BOARD through M134, unrelated Cathedral CI summary fa618140 PASS for c9e81e9; prior PCT126 (Euler point-vortex collapse and softened core), PCE92 (global scalar vortex tail, different field model), X45 (wall calibration), C137 (collective phase) and keyword scan of main specialist files/auxiliary titles. PCT126 already establishes the p=1 logarithmic rotation; this is an independent physical-time numerical replay in a different setup and a generalization to homogeneous power-law drift, not novelty of vortex collapse. Full historical/auxiliary retrieval incomplete. No zeta input, arithmetic labels, golden fit, or experimental constants.

## Physical hypothesis and exact scope
Could logarithmic phase and square-root collapse identify a unique physical interaction? Let z_i be dimensionless complex positions, g_i nonzero signed weights, p>=0 an independently specified power in a transverse pair drift, z_i'=i sum_(j!=i) g_j (z_i-z_j)/|z_i-z_j|^(2p). p=1 is ideal planar Euler point-vortex kinematics, other powers are effective first-order Hamiltonian interaction controls, not asserted to be Euler or a microscopic realization. Restore length L, rate Omega and time tau=Omega*t; for p=1 Omega=Gamma0/(2pi L²), g_i=Gamma_i/Gamma0. Other exponents require independently calibrated physical prefactors of the corresponding dimensions. The Hamiltonian is H= -sum g_i g_j F(s_ij)/2, F(s)=s^(1-p)/(1-p) for p!=1, F(s)=log(s) for p=1. Here s_ij=|z_i-z_j|². Indeed z_i'=-(i/g_i) grad_i H in complex gradient notation. Pair cancellation conserves P=sum g_i z_i and I=sum g_i g_j s_ij, since I=G sum g_i |z_i|²-|P|² with G=sum g_i. H conserved by antisymmetric mobility; H need not be positive. No finite-speed propagation assertion.

Consider three distinct squared distances A,B,C with B<A<C satisfying strict triangle inequalities in their square roots. Choose pair weights (u,v,w)=(g1*g2,g1*g3,g2*g3), u=1, by solving v B+w C=-A and v B^(1-p)+w C^(1-p)=-A^(1-p). For p>0 the coefficient matrix is invertible and v,w<0 (A^(-p) is strictly between B^(-p) and C^(-p)); choose g=(sqrt(v/w),sqrt(w/v),-sqrt(v*w)). This deliberately prepares I=0 and H=0 for p!=1, or I=0 and V=sum g_i g_j=0 for p=1. In both cases gradients of H and I in squared distances are independent (their component ratios depend on s^(-p)); both gradients annihilate the distance vector itself by the two constraints. Since both quantities are conserved, all distance derivatives at this point are proportional to the distance vector. Noncollinear geometry then implies an instantaneous similarity motion; for G!=0 center at P/G and z'= (a+i b)z after centering. Compute a,b from relative velocity of one pair. Reflection reverses a and preserves b for this transverse drift; select a<0 when nonzero. Homogeneity and rotational covariance yield the exact similarity solution z(tau)=R exp(i theta) z(0), with
R^(2p)=1+2p a tau, theta=(b/a) log R=[b/(2p a)] log(1-tau/tauc), tauc=-1/(2p a).
Verification by substitution in the full ODE, uniqueness away from collisions. Thus an autonomous logarithmic rotation exists for a continuous range of power-law controls, while radial exponent 1/(2p), phase coefficient b/(2p a), and pitch depend on the interaction and prepared shape. At p=0, all velocities equal i(G z_i-P); distances are exactly constant. Not a proof all nonzero p admit generic collapse, nor a statement of attractivity, finite-core collapse, or physical time being logarithmic. The conserved I,H constraints are imposed at preparation rather than dynamically selected. The exact p=1 prior result is a special case; a square-root radius exponent distinguishes p=1 among these prepared homogeneous similarity solutions, but log phase alone cannot. No prime/critical-line inference.

Physical discriminator: calibrate transverse pair drift exponent and normalization independently; track three labeled positions, center, distance ratios, local angular rate and distance to a finite-time extrapolation, using only pre-core intervals. Change initial shape and independently calibrated kernel; compare phase and radial exponents, and fixed-weight controls. p!=1 requires a real implementation of the effective Hamiltonian mobility, not assumed from actual vortices; finite-core, boundaries, dissipation, compressibility and measurement bandwidth limit application. No lab validation.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/c138.py, Python NumPy/SciPy DOP853, 12 similarity configurations (six exponents including one seeded random exponent, two shapes) at two tolerances and five fixed-weight controls at two tolerances =34 final integrations, 801 or 501 samples. Both final tolerances and max steps refined. Full complex positions integrated in physical tau, no scaling or prescribed phase in solver. Similarity endpoint R=.18. p values .5,.75,1,1.5,2,1.1596802765890812. Shape 1 phase coefficients -11.097330146752883,-4.93420984302872,-2.777222499398356,-1.2368051437567902,-.6980362790173287,-2.066143300501328; shape 2 -17.876225720230273,-7.94548797772293,-4.4697561941087285,-1.9871649118019679,-1.1183590798184273,-3.323850565901196. Radius exponents 1,2/3,1/2,1/3,1/4,.43115331880147945. Max absolute sampled conserved-ledger drift 1.2995086652378442e-14 (not normalized across differing energies), max scaled trajectory discrepancy 4.349405673690749e-8, two-resolution scaled discrepancy 4.33084553843734e-8, max unwrapped phase discrepancy 3.501446599329938e-8. All final assertions passed. Controls common window 0.40 of reference p=1 collapse time: max distance-ratio departures uniform 2.44249e-15, fixed-strength powers p=.6 and 1.4: .03648629771,.07691824706, changed strengths p=1: .13022997146, random exponent 1.47813091576 and changed strengths .19816677069. Control refinement differences <=2.73e-15. Initial attempt with control window .85 of reference collapse time failed refinement assertion; shortened common control window explicitly (not a claim of convergence or exclusion at later times); final control run additionally refined max step. Investigator-selected shapes, strengths derived to impose invariants, one random exponent and fixed perturbations, not statistical ensemble, no independent algorithm or CI/lab replay. No substantial new fundamental discovery or decisive falsification of broader RH-as-physics hypothesis. Next: independently calibrated regularization and generic preparation, rather than retuning weights to guarantee similarity. Manager audit requested; board not edited.

Executed replay (final script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp

rng=np.random.default_rng(138)
P=np.array([[0,1],[0,2],[1,2]])

def distances(z):return abs(z[P[:,0]]-z[P[:,1]])**2

def vel(z,g,p):
    D=z[:,None]-z[None,:]; s=abs(D)**2; np.fill_diagonal(s,1.)
    return 1j*np.sum(D*s**(-p)*g[None,:],axis=1)

def ledger(z,g,p):
    s=distances(z); w=g[P[:,0]]*g[P[:,1]]
    H=-.5*np.dot(w,np.log(s)) if p==1 else -.5*np.dot(w,s**(1-p))/(1-p)
    return np.array([H,np.dot(w,s),np.dot(g,z).real,np.dot(g,z).imag])

def setup(p,s):
    A,B,C=s; u=1.; v,w=np.linalg.solve([[B,C],[B**(1-p),C**(1-p)]],[-A,-A**(1-p)])
    assert v<0 and w<0
    g=np.array([np.sqrt(v/w),np.sqrt(w/v),-np.sqrt(v*w)])
    x=(A+B-C)/(2*np.sqrt(A));z=np.array([0,np.sqrt(A),x+1j*np.sqrt(B-x*x)],complex)
    z-=np.dot(g,z)/sum(g)
    ab=(vel(z,g,p)[1]-vel(z,g,p)[0])/(z[1]-z[0])
    if ab.real>0:z=z.conj();ab=(vel(z,g,p)[1]-vel(z,g,p)[0])/(z[1]-z[0])
    assert ab.real<0
    assert max(abs(vel(z,g,p)-ab*z))<2e-13
    return g,z,ab

maxcons=maxerr=maxref=maxclock=maxres=0.
rows=[]
for p in [.5,.75,1.,1.5,2.,float(rng.uniform(.3,1.8))]:
 for s in ([1.44,1.,2.25],[1.21,1.,1.69]):
    g,z,ab=setup(p,s); a,b=ab.real,ab.imag
    Rmin=.18; tc=-1/(2*p*a); T=tc*(1-Rmin**(2*p)); t=np.linspace(0,T,801)
    R=(1-t/tc)**(1/(2*p));theta=b/a*np.log(R);pred=z[:,None]*R*np.exp(1j*theta)
    out=[]
    for tol in [1e-10,1e-12]:
      sol=solve_ivp(lambda t,y:vel(y,g,p),(0,T),z,t_eval=t,rtol=tol,atol=tol*.02,method='DOP853',max_step=T/(100 if tol==1e-10 else 200))
      assert sol.success
      y=sol.y; E=np.array([ledger(zz,g,p) for zz in y.T]); er=np.max(abs(E-E[0])); maxcons=max(maxcons,er)
      err=np.max(abs(y-pred)/R);out.append(y)
      phase=np.unwrap(np.angle((y[1]-y[0])/(z[1]-z[0])))
      assert max(abs(np.diff(theta)))<np.pi
      clock=max(abs(phase-theta));maxclock=max(maxclock,clock)
      maxerr=max(maxerr,err)
      assert err<2e-5 and er<2e-7 and clock<2e-5
    re=np.max(abs(out[0]-out[1])/R);maxref=max(maxref,re)
    rows.append((p,s,g.tolist(),a,b,tc,b/(2*p*a),1/(2*p),max(abs(out[1]-pred).ravel()),er,re))
p0=1.;g,z,ab=setup(p0,[1.44,1.,2.25]);T=-.40/(2*ab.real); t=np.linspace(0,T,501)
controls=[]
for name,p,h in [('uniform',0.,g),('generic_power',.6,g),('generic_power2',1.4,g),('random_strength',1.,g*np.array([1.03,.91,1.08])),('random_power',float(rng.uniform(.3,1.8)),g*np.array([.95,1.04,.94]))]:
 out=[]
 for tol in [1e-10,1e-12]:
  sol=solve_ivp(lambda t,y:vel(y,h,p),(0,T),z,t_eval=t,rtol=tol,atol=tol*.02,method='DOP853',max_step=T/(100 if tol==1e-10 else 200))
  assert sol.success
  y=sol.y; E=np.array([ledger(zz,h,p) for zz in y.T]); er=np.max(abs(E-E[0])); assert er<2e-7
  D=np.array([distances(zz) for zz in y.T]); shape=np.max(abs(D/D[:,[0]]-D[0]/D[0,0])); out.append(y)
 re=np.max(abs(out[0]-out[1]));print('control check',name,shape,er,re);assert re<2e-6
 if name=='uniform':assert shape<1e-9 and max(abs(D-D[0]).ravel())<1e-9
 else:assert shape>1e-3
 controls.append((name,p,shape,er,re))
print('rows: p, squared distances, circulations, a,b,tc, log-clock pitch, radius exponent, fine absolute error, ledger error, refinement')
for row in rows:print(row)
print('controls',controls)
print('max all similarity runs',maxcons,maxerr,maxref,maxclock)
~~~
