# PCE77 — local port loss, constrained spectral weights and nonidentifiability of geometry
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite linear model. P1/G1 OPEN. Manager audit requested through this note. Preflight AGENTS a45bff80 (root instructions; no dedicated AGENTS found), BOARD acc7b80d through M81, PCE76 commit 76301c9d708be610c660bca329e6be40e774b7cc (full diff), main CONE_ENERGY.md (mixed Hessian and root flux moments), docs/RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, continuity 61459cfd, protocol ca67d897, CI summary 53f61e2a (PASS at 119df0a, not certification of PCE77). Searched entire BOARD and main lane note for cospectral/local port terms; earlier PCE73 prepared equitable partition equivalence and PCE76 matched spatial notch are distinct from this unprepared single-site torque. Not an exhaustive auxiliary archive or full historical conversation reconciliation. Standard strongly regular graph pair is known: https://link.springer.com/article/10.1007/s10107-023-01989-7 ; graph construction and spectral identity independently checked exactly below. No novelty claim about graph theory. No old project, gate, protected workflow, registry or schedule changes.

## Exact observable obstruction and calibrated way around it
Use PCE76 native linearized aligned-state equations z''+A z-C q=0, M q''+D q'+H q-C z=f, with O=L+2g Id, A=O^2, C=sqrt(2a) g O^(1/2), H=K+ga Id, g,a>0, connected symmetric weighted graph Laplacian L, K nonnegative elastic Laplacian, M positive diagonal, D positive definite. Units as PCE75/76, hbar=1, time in reference clock units, angular coordinate dimensionless, M inertia and D inertia/time on restoration. Wave damping zero here. Finite normalized wave coordinates, prepared aligned background (not prepared eigenmode). For a single-site unit real harmonic torque e_i at frequency w>0 with exp(-iwt) convention, response is the unique full solution (PCE76). Mean input work equals w Im(q_i)/2=w² q*Dq/2. In fact Im(q_i)>0 for ALL w>0 in a connected graph with n>1: equality forces q=0, then z=-C^(-1)e_i and (A-w² Id)z=0. Commutation/invertibility of C implies Ae_i=w²e_i, hence Oe_i=w e_i by positivity, impossible for a connected L with n>1. Thus a collocated local torque/angle probe with free neighboring rotors can never exhibit a true complex-response zero under these assumptions, even though PCE76 full transfer matrix has exact null directions. Neither a local amplitude dip nor low net work demonstrates intrinsic neutrality. Positive damping is essential to this argument.

Now mechanically clamp every rotor except i (q_j=0 for j!=i; ideal fixed constraints do zero work), leaving the wave couplings untouched. For distinct bare wave frequencies o_j>0, let P_j be their orthogonal projectors, p_j=e_i^T P_j e_i, c_j²=2ag² o_j p_j. Retain only p_j>0. Orthogonal components of z not driven by C e_i are dark, and set to zero by the initial/forced-response convention; they may support undamped homogeneous waves, so do not claim uniqueness in the full clamped dark space. Visible system is exactly a scalar rotor coupled to one wave oscillator per distinct visible eigenvalue, with real coupling c_j. Its clamped response at s=w² is
 chi_i(s) = [H_ii-M_ii s-i sqrt(s) D_ii - sum_j c_j²/(o_j²-s)]^(-1).
Away from visible poles this follows from elimination; at a visible pole the reduced block problem is invertible by the imaginary-work argument, now because all visible frequencies are distinct and c_j>0. Thus chi_i(o_j²)=0 precisely at visible bare modes and d chi_i/ds at o_j² =1/c_j². Dark modes give no compulsory notch. Local slopes determine the independently calibrated spectral weights p_j=1/(2ag² o_j slope_j), with sum p_j=1. Their moments obey sum_j c_j² o_j^(2k)=2ag² (O^(2k+1))_ii for integer k>=0, in particular sum c_j²=2ag²(L_ii+2g). If only torque/displacement calibration is available, absolute scale needs a,g or independent spectral normalization. This is an actual boundary-condition discriminator, not a mere fit: release neighbors without changing L and every exact scalar notch disappears, while clamping allows reconstruction of the visible bare-wave local measure. Finite wave damping, imperfect clamps, probe bandwidth and nonlinearities can spoil exact zeros.

## Exact nonuniqueness persists even with full local frequency and signed energy records
Take two explicit unweighted geometries on Z4 x Z4. Rook W_R joins distinct sites sharing a row or column. Shrikhande W_S joins differences ±(1,0), ±(0,1), ±(1,1) modulo four. Direct counting gives W^2=4 Id+2 J and W 1=6 1 for each. On 1-perp eigenvalues ±2, multiplicities 6,9 by trace, plus 6 with multiplicity 1. Both are translation transitive, so their diagonal spectral projectors are constant m/16. They are not isomorphic: rook has eight four-cliques (rows and columns), Shrikhande has none (six neighbors of a vertex induce a 6-cycle). Exact enumeration below verifies both clique counts and matrix identities. With L=6 Id-W, K=kappa L, M=m Id, D=d Id, each wave spatial eigenspace is an independent identical 2x2 oscillator block in the two geometries. All single-site collocated force-response functions are exactly equal for both graphs for any positive shared g,a,kappa,m,d. Clamped local spectra and slopes also exactly equal because p_j equal. No parameter fitting to spectra.

Conservative impulse test D=0: initial z=q=z'=0 and q'=e_i/m (unit angular impulse, energy 1/(2m)). Decompose e_i into the orthogonal bare wave eigenspaces; each scalar modal history depends only on o_j and common material constants, multiplied by P_j e_i. Hence q_i(t), and all integrated quadratic sector energies Ew=(||z'||²+z^T A z)/2, Er=(m||q'||²+q^T H q)/2, Ei=-z^T C q, are identical for the two nonisomorphic graphs at every t. Their signed currents Pw=z'^T C q, Pr=q'^T C z and Ei'=-Pw-Pr are identical too; these follow by the equations, E'=0. E is nonnegative by the PCE75 Schur complement, with one common zero mode (L connected, K=kappa L). A single impulse is not an eigenmode preparation, but the aligned background and homogeneous material matrices are prepared. This is a nonidentifiability result even when measuring signed reciprocal energy exchange and local phase-sensitive response, stronger than comparing global spectra alone. It does not imply equal spatially resolved fields: off-diagonal matrix entries of L differ (e.g. root and (0,2) neighbors in rook only). Multi-site excitation/readout or controlled material heterogeneity can separate the geometries. No prime amplitudes or RH assumptions are encoded. A local receiver cannot uniquely infer arithmetic geometry from its spectrum even if it has access to these global signed energy ledgers, within this model. Not a general inverse-problem impossibility, nor new fundamental physics.

## Executed local experiment
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1; final exit 0. Five 16-site geometries, exact rook/Shrikhande pair, nearest neighbor ring and inverse-square ring each normalized degree 6, seeded random positive symmetric weights normalized mean degree 6. Same independently chosen material parameters; no fit. 1370 complex forced solves (121-point arbitrary frequency sweep per boundary condition and graph plus exact visible notches and two-sided slopes), five exact linear spectral impulse propagations at 601 samples each, no nonlinear integration. Visible distinct frequencies counts [3,3,9,9,16]. Min local spectral weights [0.0625,0.0625,0.0625,0.0625,0.0002569473201285642]. Max clamped notch magnitude computed 0, minimum positive free input power at visible notches 0.0004041439090918426, max relative slope error 1.8120981841144578e-6, max scalar formula absolute discrepancy 2.6658359842250048e-15, max absolute moment residual 2.8421709430404007e-12. Max total-energy drift 3.247402347028583e-14. Pair max discrepancies [q_i,Ew,Er,Ei,Pw,Pr,free complex response,clamped complex response] = [7.405187574249794e-14,3.232969447708456e-13,8.171241461241152e-14,2.3447910280083306e-13,1.538769112130467e-13,4.440892098500626e-14,2.8543745438774784e-15,8.98431693707247e-15]. Ordinary ring, inverse-square and random controls differ from rook by max over local displacement and sector energies respectively .481194357092508,.3875603827518924,.5025551696690845. All final assertions passed. Earlier automatic scipy solve selected an inappropriate structure for reduced complex system and produced real q at w=.2 despite nonzero D; energy-work assertion caught it, explicitly general solver used thereafter. Initial pair tolerance failed due to tiny numerical nonzero common zero eigenvalue; final propagation sets exactly the analytically known zero after checking near-zero and positive gap, not altering other eigenvalues. No tolerance relaxed. Exact spectral solutions, not independently time-stepped, no interval certificate. Units nondimensional; laboratory implementation would need independent calibrated clamps, negligible wave loss, weak drive, and transducer phase calibration. No independent audit or physical identification yet. No notification warranted.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh, solve
from itertools import combinations
rng=np.random.default_rng(771205)
n=16; I=np.eye(n); g=.83; a=1.13; m=1.4; kap=.72; damp=.32
pts=list(np.ndindex(4,4)); J=np.ones((n,n))
R=np.array([[int(i!=j and (x==u or y==v)) for j,(u,v) in enumerate(pts)] for i,(x,y) in enumerate(pts)])
S=np.array([[int(((u-x)%4,(v-y)%4) in {(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}) for u,v in pts] for x,y in pts])
for W in [R,S]:
 assert np.array_equal(W@W,4*I+2*J) and np.all(W.sum(1)==6)
def cliques(W): return sum(all(W[i,j] for i,j in combinations(c,2)) for c in combinations(range(n),4))
assert [cliques(W) for W in [R,S]]==[8,0]
r=abs(np.arange(n)[:,None]-np.arange(n));r=np.minimum(r,n-r)
W0=3.*(r==1); Wp=np.where(r>0,np.maximum(r,1)**-2.,0.); Wp*=6/Wp.sum(1)[0]
Wr=rng.uniform(.1,2,(n,n));Wr=(Wr+Wr.T)/2;np.fill_diagonal(Wr,0);Wr*=6/Wr.sum(1).mean()
Ws=[R,S,W0,Wp,Wr]; labels=['rook','Shrikhande','ring','inverse-square','random']
series=[]; metrics=[]; nsolve=0; t=np.linspace(0,30,601); e=I[:,0]; grid=np.linspace(.2,12,121)
for label,W in zip(labels,Ws):
 L=np.diag(W.sum(1))-W; O=L+2*g*I; om,V=eigh(O); A=O@O; C=(V*(np.sqrt(2*a)*g*np.sqrt(om)))@V.T; H=kap*L+g*a*I
 B=np.block([[A,-C/np.sqrt(m)],[-C/np.sqrt(m),H/m]])
 ev,U=eigh(B);assert abs(ev[0])<1e-10 and ev[1]>1e-6; ev[0]=0; freq=np.sqrt(ev); s0=np.r_[np.zeros(n),e/np.sqrt(m)]; b=U.T@s0
 F=t[None,:]*np.sinc(freq[:,None]*t[None,:]/np.pi); x=U@(b[:,None]*F);v=U@(b[:,None]*np.cos(freq[:,None]*t[None,:])); z,q=x[:n],x[n:]/np.sqrt(m); zd,qd=v[:n],v[n:]/np.sqrt(m)
 Ew=.5*(np.sum(zd*zd,axis=0)+np.sum(z*(A@z),axis=0)); Er=.5*(m*np.sum(qd*qd,axis=0)+np.sum(q*(H@q),axis=0)); Ei=-np.sum(z*(C@q),axis=0)
 energyerr=np.max(abs(Ew+Er+Ei-1/(2*m))); assert energyerr<1e-10
 pw=np.sum(zd*(C@q),axis=0);pr=np.sum(qd*(C@z),axis=0)
 groups=[]
 for k,w in enumerate(om):
  if not groups or abs(w-groups[-1][0])>1e-9:groups.append([w,0.])
  groups[-1][1]+=V[0,k]**2
 o,p=np.array(groups).T; assert min(p)>1e-12 and abs(sum(p)-1)<1e-12
 c=np.sqrt(2*a*g*g*o*p); A1=np.diag(o*o); H1=H[0,0]
 momenterr=max(abs(sum(c*c)-2*a*g*g*O[0,0]),abs(np.dot(c*c,o*o)-2*a*g*g*(O@O@O)[0,0]));assert momenterr<1e-8
 def free(w):
  global nsolve
  nsolve+=1
  T=np.block([[A-w*w*I,-C],[-C,H-(m*w*w+1j*w*damp)*I]])
  z,q=np.split(solve(T,np.r_[np.zeros(n),e],assume_a="gen"),2)
  power=.5*w*q[0].imag; loss=.5*w*w*damp*np.vdot(q,q).real
  assert abs(power-loss)<1e-9*max(1,loss) and power>0
  return q[0],power
 def clamp(w):
  global nsolve
  nsolve+=1
  T=np.block([[A1-w*w*np.eye(len(o)),-c[:,None]],[-c[None,:],np.array([[H1-m*w*w-1j*w*damp]])]])
  y=solve(T,np.r_[np.zeros(len(o)),1.],assume_a="gen"); q=y[-1]
  assert abs(.5*w*q.imag-.5*w*w*damp*abs(q)**2)<1e-9*max(1,.5*w*w*damp*abs(q)**2),(label,w,q)
  return q
 cl=[]; fl=[]; slopes=[]
 for j,w in enumerate(o):
  q=clamp(w); f,pow=free(w); cl.append(abs(q)); fl.append(pow)
  h=1e-6*min(1,c[j]**2); qp=clamp(np.sqrt(w*w+h)); qm=clamp(np.sqrt(w*w-h)); err=abs(c[j]**2*(qp-qm)/(2*h)-1);slopes.append(err)
 assert max(cl)<1e-9 and min(fl)>0 and max(slopes)<2e-4,(label,max(cl),min(fl),max(slopes))
 fs=np.array([free(w)[0] for w in grid]);cs=np.array([clamp(w) for w in grid])
 cc=1/(H1-m*grid**2-1j*grid*damp-np.sum(c[:,None]**2/(o[:,None]**2-grid[None,:]**2),axis=0)); cerr=np.max(abs(cs-cc));assert cerr<1e-8
 series.append((x[n]/np.sqrt(m),Ew,Er,Ei,pw,pr,fs,cs))
 metrics.append((label,len(o),min(p),energyerr,max(cl),min(fl),max(slopes),cerr,momenterr))
pair=[np.max(abs(u-v)) for u,v in zip(series[0],series[1])];assert max(pair)<1e-10
controls=[max(np.max(abs(series[0][k]-s[k])) for k in [0,1,2,3]) for s in series[2:]];assert min(controls)>1e-3
print('graphs',len(Ws),'forced solves',nsolve,'time samples each',len(t),'cliques',cliques(R),cliques(S))
for row in metrics:print(row)
print('pair max differences [q0,Ew,Er,Ei,Pw,Pr,free,clamp]',pair)
print('control differences',controls)
~~~

RESUME HERE: do not repeat scalar notch or local spectral inverse tests. Check whether the first native nonlinear signed response to a single localized perturbation separates the cospectral pair, by identifying a coefficient depending on common-neighbor configurations beyond the linear adjacency algebra; alternatively follow newer manager handoff. A strong result would show exact order of first distinct physical observable, independently check with amplitude refinement and conservation, or establish a symmetry protection. No assertion of RH-specific physics or universal nonidentifiability.