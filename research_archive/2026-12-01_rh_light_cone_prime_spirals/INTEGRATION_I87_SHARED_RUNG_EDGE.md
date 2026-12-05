# P-I87 — shared structural resonance and optical edge: passive spring loading (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped model and asymptotics; local numerical certificate executed; independent manager audit requested. P1/G1 OPEN. Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 1b52819e7cb5dc4c2ddc5cd6b5ed421654f8cb4e (M87 audit I86 and assignment), manuscript 9e5723c2, obligations f1b44be5, I86 85996f1e. Latest CI summary d1a84917 run 47504333458 at 52e43ba predates this work. Previous I82 positive ungrounded two-rail structure, I84–86 alignment obstruction and current conversation recovered. Full original discussions and auxiliary files not exhaustively recovered; no priority claim.

Native model: two identical infinite rails of unit masses and longitudinal spring stiffness 1 in reference units. Each pair of rail sites has an identical transverse rung spring Delta/2 (Delta>0). Add an identical isolated source dimer with the very same rung spring and masses. Connect each source mass to corresponding rail masses at fixed finite support with identical positive weak springs g a_j, a_j>=0, A=sum a_j>0. No grounding or negative stiffness. The exact Hamiltonian is sum of kinetic energy and positive spring difference squares, so energy and total momentum conserved; exchange symmetry splits acoustic and optical sectors. In normalized antisymmetric coordinates the stiffness is Delta I + L_graph, where L_graph is the ordinary weighted graph Laplacian including pendant source site. Acoustic sector is L_graph. This is a genuine common origin: uniform changes of rung stiffness or mass shift bare source resonance and bulk optical cutoff together, no equality of two independent parameters is imposed beyond uniform identical rungs. Bare uncoupled source at squared frequency Delta. Yet loading with positive bonds generates a source diagonal shift g A. Common absolute displacement is free. Initial antisymmetric source unit momentum and zero displacements gives E_mech=1/2, zero total momentum, no prepared incident spectrum. Source spectral measure is normalized energy measure in p-i sqrt(H)q coordinates; not monochromatic transmission. All statements below use dimensionless E=omega² in units of rail stiffness/mass, z=E-Delta, g dimensionless. Physical frequency shift is g A/(2 sqrt(Delta)) times reference frequency at leading order. Only optical sector excited, so no intersector transfer claimed.

Exact source resolvent: free optical graph lead L_0=2I-shift-shift^*, on support G_ij(z)=c(z) r(z)^|i-j|, c(z)=1/sqrt(z(z-4)) with branch ~1/z at infinity, r(z)=(2-z+sqrt(z(z-4)))/2. For upper boundary 0<z<4, c=-i/v, v=sqrt(z(4-z)), r=e^(ik), k=2 asin(sqrt(z)/2). Set D=diag(a), R=G-c 11^T, C=I-g R D, A_g=a^T C^-1 1=A+O(g). R is bounded as z->0 (fixed support; also on upper-half-plane near zero). Dressed G_tilde=(I-g G D)^-1 G. Source m(z)=[z-g A-g² a^T G_tilde a]^-1. Identity (I-g GD)^-1 1=1+g G_tilde a and rank-one inverse give
 m(z)=1/[z-1/B(z)], B(z)=1/(g A_g)-c(z).
Equivalent m=-B/(1-z B). This includes backaction of all links on lead and source; not an omitted loading term.

Main prediction: at z=g A+g^(3/2) w with Im w>0, c~ -i/(2 sqrt(g A)), A_g=A+O(g), so 1/B=g A-i g^(3/2) A^(3/2)/2+O(g²) uniformly on compact upper-plane w. Hence g^(3/2)m(g A+g^(3/2)w)->1/(w+i A^(3/2)/2). This is normalized Cauchy transform (in upper half plane), so full weak convergence of the recentered source probability measure, including asymptotically vanishing weight outside increasingly large recentered windows. The natural source line is shifted above cutoff by order g and has width order g^(3/2), NOT the earlier g^4 aligned window. On-shell densities converge locally uniformly in real w by the same expansion. This excludes native alignment in this positive direct-bond architecture despite exact shared bare rung origin, not all possible passive architectures. A native common rung shift leaves z unchanged; a nonuniform source-only rung perturbation shifts bare source independently and is not protected by exchange symmetry alone.

Stronger edge result: at z=g^4 x, x>0, g² B -> i/(2 sqrt(x)), zB->0, so g² rho(g^4 x)->1/(2 pi sqrt(x)), rho=-Im m/pi. For 0<x<=C0 fixed, |g² B|<=C(1+x^-1/2) and |zB|=O(g² sqrt(x)+g³ x) uniformly, hence dominated convergence. There is no atom at z=0: L_graph is nonnegative and a zero eigenvector would have equal displacement on every connected bond, hence be constant and not square summable. No spectrum below 0. Inside this sufficiently small open interval the displayed analytic boundary resolvent has no pole: denominator 1-zB bounded away from zero, C invertible and G finite for each z>0. Local Stieltjes inversion gives only the density there (analytic boundary locally). Thus the exact source energy fraction in 0<=z<=C0 g^4 satisfies
 mu_g([0,C0 g^4])/g² -> sqrt(C0)/pi.
The leading coefficient is independent of A and contact shape for every FIXED positive A, fixed support; limits A->0 or support->infinity do not commute or follow. No spectral atom at the cutoff or arithmetic spectrum. Energy in this window is vanishing, not a universal 1/2 fraction. This is a quantitative physical obstruction beyond fixed externally chosen detuning: native reciprocal positive spring loading itself displaces the resonance. For comparison, uncoupled source g=0 has all its energy at the cutoff. Uniformly varying all rungs preserves bare equality but does not remove the loading term. Generic power profiles and random contacts test universality of the asymptotic within the model, not universality of RH.

Executed local NumPy certificate OPENBLAS_NUM_THREADS=1 python /tmp/i87.py, exit 0. Nine contact profiles: one-site, uniform, inverse power, golden, sparse, four seeded random profiles; three g values .01,.0025,.000625; varied total stiffness A. 31,563 on-shell density evaluation points, each with two independent linear elimination formulations, including midpoint refinements on x=u² in cutoff window C0=4. Maximum relative-scaled resolvent discrepancy 8.831740735969161e-11; at smallest g maximum recentered density discrepancy relative to peak 0.02731441954864054; max relative scaled cutoff mass discrepancy 9.294267577786286e-10 against 2/pi; max absolute refinement discrepancy 6.86306567132533e-12. All programmed assertions passed. Finite-g compact windows only; no certified interval arithmetic, full-energy quadrature, finite-time evolution, laboratory validation or CI replay. The asymptotic edge coefficient is insensitive to contact shape; golden profile not exceptional. At g=.01 largest recentered discrepancy .121607 (not a failed assertion; assertion tests smallest g). No arbitrary fit.

Exact replay:
~~~python
import numpy as np
rng=np.random.default_rng(871205); phi=(1+np.sqrt(5))/2
profiles=[np.array([1.]),np.ones(5),np.arange(1,6.)**-1,phi**-np.arange(5.),np.array([1.,0.,.5,0.,2.])]+[rng.uniform(.15,1.8,5) for _ in range(4)]
profiles=[a/a.sum()*A for a,A in zip(profiles,[1,1,1,1,1.4,.7,.9,1.2,1.6])]
def densities(a,g,z):
 A=a.sum(); v=np.sqrt(z*(4-z)); k=2*np.arcsin(np.sqrt(z)/2); c=-1j/v
 dist=np.abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:]); R=c[:,None,None]*np.expm1(1j*k[:,None,None]*dist)
 C=np.eye(len(a))-g*R*a[None,None,:]; b=np.linalg.solve(C,np.ones((len(z),len(a),1)))[:,:,0]; Ag=b@a
 B=1/(g*Ag)-c; m=-B/(1-z*B)
 G=c[:,None,None]*np.exp(1j*k[:,None,None]*dist)
 X=np.linalg.solve(np.eye(len(a))-g*G*a[None,None,:],(G@a)[:,:,None])[:,:,0]
 md=1/(z-g*A-g*g*(X@a))
 assert np.all(m.imag<0)
 err=np.max(abs(m-md)/(1+abs(m)))
 return -m.imag/np.pi,err
maxid=0; maxcenter=0; maxedge=0; maxref=0; count=0
for a in profiles:
 A=a.sum(); W=A**1.5/2
 for g in [.01,.0025,.000625]:
  x=np.linspace(-2,2,401); z=g*A+g**1.5*x; p,e=densities(a,g,z); count+=len(z);maxid=max(maxid,e)
  pred=W/(np.pi*(x*x+W*W)); error=np.max(abs(g**1.5*p-pred))/pred.max()
  vals=[]
  for N in [256,512]:
   u=(np.arange(N)+.5)*2/N; z=g**4*u*u; p,e=densities(a,g,z);count+=len(z);maxid=max(maxid,e)
   vals.append(np.mean(2*u*g**2*p)*2)
  maxref=max(maxref,abs(vals[0]-vals[1])); target=2/np.pi
  if g==.000625:
   maxcenter=max(maxcenter,error);maxedge=max(maxedge,abs(vals[-1]/target-1))
  print('A',A,'g',g,'center error',error,'edge scaled mass',vals[-1])
print('count',count,'identity',maxid,'center',maxcenter,'edge',maxedge,'ref',maxref)
assert maxid<2e-5 and maxcenter<.12 and maxedge<.01 and maxref<1e-5
~~~

Physical discriminator: prepare antisymmetric localized impulse at dimer, independently calibrate identical rung stiffness/mass, rail dispersion and link stiffness. Measure source velocity autocorrelation or source spectral energy (squared-frequency density), varying g on a log scale without retuning rungs. Compare center shift gA, Cauchy halfwidth g^(3/2) A^(3/2)/2, and near-edge energy fraction sqrt(C0) g²/pi. Independent measurements of the source spectral density and cutoff needed; finite rails require observation times and sizes adequate to resolve the relevant windows, and do not inherit continuum result automatically. Test symmetry-breaking source rung drift and finite support dependence separately. Chosen uniform materials, linear springs, exact exchange symmetry and infinite rails; no dynamical selection of uniformity and no arithmetic modes.

RESUME HERE: Manager audit requested for exact loaded Schur complement, full recentered weak limit, edge atom exclusion and uniform near-edge integration. The source resonance and optical edge have common bare origin but reciprocal loading destroys g^4 alignment. Next obligation: derive whether positive mass/inertial link or constrained internal translation can suppress the O(g) source diagonal loading without imposing cancellation, then examine autonomous intersector flux (present model has symmetry-decoupled sectors). Avoid repeating generic profile scans. No fundamental physical discovery or decisive broad falsification. Previous research, protected workflows, gates and schedules unchanged.
