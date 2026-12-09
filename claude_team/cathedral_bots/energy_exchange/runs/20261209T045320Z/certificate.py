#!/usr/bin/env python3
"""
Cathedral energy exchange: mode-resolved reversible collision operator with elastic completion
2026-12-09T045320Z. CONDITIONAL CONSTRUCTION / local execution / manager reproduction required.
No measured inputs, target population or frozen gain used. No physical gate closed.

Provenance: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd (relevant opening).
NOV7 research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified in GitHub and local private archive.
Seven Dec8 packages materialized, report headings/relevant sections checked, final-two native
exchange section and original NOV7 code read. Private checkpoint filename search yielded zero
matches; retry Cathedral returned older general records. Latest energy_exchange/runs/20261209T034756Z/certificate.py read in full.
Sibling hidden_selector/runs/20261209T034049Z/README.md, source_interactions/runs/20261209T041140Z
bundle header and manager 20261209T041945Z bundle header read. Bundle bodies not unpacked.
Prior MB closure assumed common sector fugacities; now test their emergence from a mode-resolved network.

Assumptions (not native physical identifications): canonical Lorentzian complex fields z=sqrt(2)phi,
y=sqrt(2)chi, 3D continuum, clock internal 24 ring, positive-charge dilute MB distribution,
one fugacity per branch and clock, uniform polarization within each group, common kinetic
temperature from instantaneous momentum redistribution, ideal gas energy. Replace target-inserting
P5 gain by unity (symmetric hypothesis), omit entropy feedback, inactive portal modes,
antiparticles and higher-order processes. Native units only. Q=.001 and E/Q=3 are independent
initial-condition controls, not selected physical values. No fitted quantities.

Let G_s,ij=Tr(P_s (H_i Hadamard H_j))/4, H_i=R U_i U_i^T R^T, R=C Plinear.
For each clock-conserving unordered daughter pair a,b and parent c with mass M>ma+mb,
rest partial width is G_s,ij sqrt(lambda(M^2,ma^2,mb^2))/(4 pi N M^3) times
(2-delta_ab), from canonical cubic amplitude 2sqrt(2) Tpair/sqrt(N), parent flux,
ordered-pair factor and two-body invariant phase space. Decay/inverse creation reaction
density J=Gamma K1(M/T)/K2(M/T) Z_c (u_a u_b-u_c), u_i=n_i/Z_i,
Z_i=d_i m_i^2 T K2(m_i/T)/(2pi^2). This integrates the same matrix element and
energy delta for both directions. Branch-clock resolved: 2990 unordered allowed nonzero
channels; 180 participating groups, 60 isolated vertex groups. Modular row reduction
over F_1009 gives rank 179 (lower bound over Q; charge conservation upper bound).
No common fugacity for isolated groups follows from cubic decays alone.

CONSTRUCTIVE REPAIR: include 191 selected elastic reactions from the native bare quartic
contact term (under the symmetric gain hypothesis), rather than impose intrasector number
redistribution. For every nonlowest branch i, clock k, use (i,k)+(0,0) <-> (0,k)+(0,0).
For lowest branch use (0,k)+(0,0) <-> (0,k-1)+(0,1), k=2..23, plus
(0,23)+(0,1) <-> 2(0,0). These conserve charge and total clock mod 24, connect branches
and remove real-valued clock-number invariant via umklapp. Relative momenta may change
to conserve physical energy. Bare amplitude summed over polarizations and symmetry factors:
B_ab,cd=16 Tr(P_h X_ab P_h X_cd)/(N^2 (1+delta_ab)(1+delta_cd)),
X_ab=H_branch(a) Hadamard H_branch(b). Factor 4/N in amplitude from 2!2! and
canonical normalization of the original .25 ||h||^2 contact term. All tested strengths
positive. Integer combined stoichiometry S has exact modular rank 239 of 240, hence
charge vector q=(1 for vertices,2 for parents) spans ker S^T. This is exact rank of
numerically selected channel list; positivity and spectral classification are numerical.

For elastic channels, integrate two invariant two-body phase spaces in total momentum P:
gamma(T)=B T/(8pi^3) integral_{smin}^infty sqrt(s) K1(sqrt(s)/T)
 Phi2_ab(s) Phi2_cd(s) ds, Phi2=sqrt(lambda(s,ma^2,mb^2))/(8pi s).
This follows from d^4P/(2pi)^4, d^3P/(2E_P), and integral d^3P exp(-E_P/T)/(2E_P)
=2pi sqrt(s) T K1. Both directions use identical gamma; net flux gamma(u_a u_b-u_c u_d).
96-point Laguerre after sqrt(s)=threshold+Tx; independent 48-point comparison.
Selected reaction subset, not a complete collision operator. Bare contact-only rate is
not generally the full Born rate because virtual history exchange interferes; thus the
computed absolute relaxation gap is conditional, not a physical time prediction.

SECOND ROUTE / robustness: for off-shell tree exchange at charge-two clock k, the
canonical cubic vertex and propagator modify P_h in the contact amplitude to
sum_s [1+2/(s-M_s(k)^2)]P_s (unit gain, standard Lorentzian sign convention).
No t/u diagrams with two positive unit-charge incoming particles at this cubic vertex.
Test 191 channels at sqrt(s)=2 or 4 times maximum of both pair thresholds and parent masses.
All remain positive. Since amplitude tends to nonzero contact at large s, each has
a nonempty open high-energy interval contributing to the exact positive collision measure,
without using resonant production/decay twice. Full pole-subtracted rate not computed.
This supplies a repair path to retain rank even including virtual history exchange.

Let n_dot=S J, T_dot=-(epsilon^T S J)/C, epsilon_i=3T+m_i K1/K2,
C=sum n_i d epsilon_i/dT>0 (energy variance/T^2). Exact dQ/dt=dE/dt=0
within this ideal gas closure. Each reaction satisfies entropy production
gamma (u^in-u^out) log(u^in/u^out)>=0 (decay gamma as above). At an interior
fixed point entropy production vanishes, so S^T log u=0 and u_i=z^q_i.
This is derived rather than imposed on mode groups. At fixed Q solve
Q=Z_v z+2 Z_parent z^2. The energy is strictly increasing with T at fixed Q:
dE/dT=C+[sum n_i epsilon_i^2-(sum q_i n_i epsilon_i)^2/(sum q_i^2 n_i)]/T^2>0
by Cauchy-Schwarz. Therefore the positive equilibrium is unique if E in its range.
H=diag(1/n)+epsilon epsilon^T/(T^2 C) is constrained negative entropy Hessian.
With positive equilibrium conductance vector L, W=S diag(L) S^T,
J_linear=-W H, similar to negative semidefinite symmetric matrix with exactly one
null direction on full space; strictly stable on charge-fixed tangent. Global
attraction not asserted; three positive initial compositions tested. Linear-noise
approximation only: covariance Cn=H^-1-H^-1 q q^T H^-1/(q^T H^-1 q);
J Cn+Cn J^T+2W=0, q^T Cn=0. Correlations are equilibrium classical Gaussian
fluctuations, not exact quantum correlations. Momentum closure and its relaxation
are unproved. Long-lived slow modes appear; no autonomous energy/density selection,
P5 fraction not a universal hidden occupation. Neither gate closed.

Initial direct-quadrature run completed first two integrations then timed out before
third. Optimized using positive log spline on .30..70 (81 points), shared in both
directions; midpoint comparison and trajectory-domain checks. Final all passed,
including off-shell control. Numerical tolerances and random seed are computational
controls, not physical parameters. No fresh CI or independent manager audit.

NEXT: use full pole-subtracted (or strictly nonresonant high-energy) Born rate on
these rank-completing channels and derive momentum redistribution and polarization
density-matrix dynamics without common kinetic-temperature closure. Then assess
coherent pumping from native action rather than select Q,E or impose a flux.
No RH work; no original file/registry/workflow changes.

REPRODUCE: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
Dependencies Python3, numpy, scipy, mpmath, git; verifies original blob.
Actual local final stdout:
decay channels active isolated exact modular rank 2990 180 60 179
decay widths range 2.1991138800723956e-10 0.0012577905690843146
elastic channels strength range and combined rank 191 6.058239717798579e-06 0.0029441363085784787 239
off-shell amplitude strength factor 2.0 6.249578087415749e-06 0.0031352023234536594
off-shell amplitude strength factor 4.0 6.10108333026808e-06 0.0029828593368215195
quadrature relative 48/96 0.0001882126397727557
T* P5 fraction max fugacity gap 0.4490452866555842 0.609005717038435 0.0034850934731538554 1.1206378564407982e-15
elastic density range 6.562686443664082e-17 1.6507512969238839e-12
covariance conservation Lyapunov 7.178298246336289e-20 1.3278551963445851e-15
elastic interpolation midpoint error 9.649108180243005e-07
P3 rich T0 0.44905542408603716 steps 303 Qerr 6.661338147750939e-16 Eerr 2.1715849604642123e-09 max relative pop err 1.3218502958878275e-08 P5 0.6090057175064395
P5 rich T0 0.4490760371448281 steps 321 Qerr 2.220446049250313e-15 Eerr 9.256391949226857e-10 max relative pop err 5.853772466757334e-09 P5 0.6090057172456863
nonuniform reservoir T0 0.44087033981227947 steps 760 Qerr 1.3322676295501878e-15 Eerr 3.49169333493012e-10 max relative pop err 8.000478057823557e-11 P5 0.6090057170412
ALL ASSERTIONS PASSED
"""
import sys,subprocess
from pathlib import Path
import numpy as np
from scipy.sparse import csc_matrix
from scipy.special import kve, roots_laguerre
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
p=Path(sys.argv[1]);assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0];ns={};exec('\n'.join(x for x in raw.splitlines() if not x.startswith(('Delta=','eta='))),ns);assert 'Delta' not in ns
K=ns['D']@ns['D']+ns['Cbridge'];ids=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];w,U=np.linalg.eigh(K[np.ix_(ids,ids)]);R=ns['C']@ns['Plinear'];groups=[]
for i,x in enumerate(w):
 if not groups or abs(x-w[groups[-1][0]])>1e-8:groups.append([i])
 else:groups[-1].append(i)
B=[]
for g in groups:
 Z=R@U[:,g];H=Z@Z.T
 if np.trace(H)>1e-10:B.append((w[g[0]],len(g),H))
l=np.array([a for a,d,H in B]);d=np.array([d for a,d,H in B]);P=np.array([ns['P3'],ns['P5']]);G=np.array([[[np.trace(q@(H*J))/4 for _,_,J in B] for _,_,H in B] for q in P]);assert G.min()>-1e-12
N=ns['N'];k=np.arange(N);r=ns['r'];theta=ns['theta'];sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*k/N));m=np.sqrt(l[:,None]+sh(1));M=np.sqrt(np.array([18,16])[:,None]+sh(2));v=m.size;mass=np.r_[m.ravel(),M.ravel()];deg=np.r_[np.repeat(d,N),np.full(2*N,4)];D=len(mass);charge=np.r_[np.ones(v),np.full(2*N,2)]
A=[];B2=[];C=[];rates=[]
for s in range(2):
 for j in k:
  for n in k:
   for i in range(len(l)):
    for h in range(len(l)):
     a=i*N+n;b=h*N+(j-n)%N;c=v+s*N+j;z,x,y=mass[[c,a,b]]
     if x+y>=z or G[s,i,h]<1e-14 or a>b:continue
     val=G[s,i,h]*np.sqrt((z*z-(x+y)**2)*(z*z-(x-y)**2))/(N*z**3*4*np.pi)*(1 if a==b else 2)
     A.append(a);B2.append(b);C.append(c);rates.append(val)
a,b,c=map(np.array,[A,B2,C]);rates=np.array(rates);S=np.zeros((D,len(a)),dtype=np.int64);j=np.arange(len(a));np.add.at(S,(a,j),-1);np.add.at(S,(b,j),-1);np.add.at(S,(c,j),1);act=np.any(S,axis=1)
def rankmod(A,p=1009):
 A=A.copy()%p;rank=0
 for j in range(A.shape[1]):
  nz=np.flatnonzero(A[rank:,j]);
  if not len(nz):continue
  i=rank+nz[0];A[[rank,i]]=A[[i,rank]];A[rank]=A[rank]*pow(int(A[rank,j]),-1,p)%p
  A[rank+1:]=(A[rank+1:]-A[rank+1:,j,None]*A[rank])%p;rank+=1
  if rank==A.shape[0]:break
 return rank
print('decay channels active isolated exact modular rank',len(a),sum(act),sum(~act),rankmod(S[act]));assert rankmod(S[act])==sum(act)-1
print('decay widths range',rates.min(),rates.max())
# Bare contact term: symmetric unit-gain hypothesis, NOT original selected action.
Ph=P.sum(axis=0);Hs=np.array([[Ph@(H*J)@Ph for _,_,J in B] for _,_,H in B]);ea=[];eb=[];ec=[];ed=[];msq=[]
def edge(i,j,k,l):
 assert (i+j-k-l)%N==0
 # total over polarizations; unordered identical species factors
 w=16/N**2*np.trace(Hs[i//N,j//N]@Hs[k//N,l//N])/((1+(i==j))*(1+(k==l)))
 assert w>1e-14
 ea.append(i);eb.append(j);ec.append(k);ed.append(l);msq.append(w)
for i in range(1,len(B)):
 for j in range(N):edge(i*N+j,0,j,0)
for j in range(2,N):edge(j,0,j-1,1)
edge(N-1,1,0,0)
ea,eb,ec,ed=map(np.array,[ea,eb,ec,ed]);msq=np.array(msq);Se=np.zeros((D,len(ea)),dtype=np.int64);j=np.arange(len(ea));np.add.at(Se,(ea,j),-1);np.add.at(Se,(eb,j),-1);np.add.at(Se,(ec,j),1);np.add.at(Se,(ed,j),1)
St=np.c_[S,Se];assert np.all(charge@St==0);rk=rankmod(St);print('elastic channels strength range and combined rank',len(ea),msq.min(),msq.max(),rk);assert rk==D-1
# Off-shell s-channel virtual history exchange, avoiding on-shell double counting.
# Parent poles have charge two and total clock momentum (a+b) mod N.
# This is an independent Born-amplitude existence check, not an integrated rate.
for factor in [2.,4.]:
 vals=[]
 for i,j,k0,l0 in zip(ea,eb,ec,ed):
  kk=(i+j)%N; ss=(factor*max(mass[i]+mass[j],mass[k0]+mass[l0],M[:,kk].max()))**2
  Pfull=sum((1+2/(ss-M[t,kk]**2))*P[t] for t in range(2))
  X=B[i//N][2]*B[j//N][2];Y=B[k0//N][2]*B[l0//N][2]
  vals.append(16/N**2*np.trace(Pfull@X@Pfull@Y)/((1+(i==j))*(1+(k0==l0))))
 print('off-shell amplitude strength factor',factor,min(vals),max(vals));assert min(vals)>1e-14
St=csc_matrix(St);thr=np.maximum(mass[ea]+mass[eb],mass[ec]+mass[ed]);x32,w32=roots_laguerre(48);x64,w64=roots_laguerre(96)
def elastic(T,x=x64,w=w64):
 E=thr[:,None]+T*x;ss=E**2
 def phase(i,j):return np.sqrt(np.maximum(0,(1-(mass[i,None]+mass[j,None])**2/ss)*(1-(mass[i,None]-mass[j,None])**2/ss)))/(8*np.pi)
 return msq*T*T/(4*np.pi**3)*np.exp(-thr/T)*((E**2*kve(1,E/T)*phase(ea,eb)*phase(ec,ed))@w)
def therm(T):
 x=mass/T;Z=deg*mass**2*T*kve(2,x)*np.exp(-x)/(2*np.pi**2);R=kve(1,x)/kve(2,x);ep=3*T+mass*R;cv=3-x*x*(R*R+3*R/x-1);return Z,ep,cv,R
Q=.001;E0=3*Q
def eq(T):
 Z,e,cv,R=therm(T);z=2*Q/(Z[:v].sum()+np.sqrt(Z[:v].sum()**2+8*Z[v:].sum()*Q));n=Z*z**charge;return n,n@e
Tstar=brentq(lambda T:eq(T)[1]-E0,.04,5);nstar,E=eq(Tstar);Z,e,cv,R=therm(Tstar);z=nstar/Z
err=np.max(abs(elastic(Tstar,x32,w32)/elastic(Tstar)-1));print('quadrature relative 48/96',err);assert err<.003
# local conductance and covariance on fixed Q,E surface.
L=np.r_[rates*R[c]*nstar[c],elastic(Tstar)*z[ea]*z[eb]];H=np.diag(1/nstar)+np.outer(e,e)/(Tstar**2*(nstar@cv));W=(St.multiply(L)@St.T).toarray();J=-W@H;val=np.linalg.eigvalsh(np.linalg.cholesky(H).T@W@np.linalg.cholesky(H));gap=val[1];print('T* P5 fraction max fugacity gap',Tstar,nstar[v+N:].sum()/nstar[v:].sum(),z.max(),gap);print('elastic density range',elastic(Tstar).min(),elastic(Tstar).max());assert gap>0 and abs(val[0])<1e-8*val[-1]
Hi=np.linalg.inv(H);cov=Hi-np.outer(Hi@charge,Hi@charge)/(charge@Hi@charge);res=np.linalg.norm(J@cov+cov@J.T+2*W)/np.linalg.norm(2*W);print('covariance conservation Lyapunov',np.linalg.norm(cov@charge),res);assert res<1e-8
# Positive rate interpolation, shared by forward and inverse. Independent midpoint check.
Ts=np.linspace(.30,.70,81); spline=CubicSpline(Ts,np.log(np.array([elastic(t) for t in Ts])),axis=0); interp=lambda T:np.exp(spline(T))
err=max(np.max(abs(interp(t)/elastic(t)-1)) for t in (Ts[:-1]+Ts[1:])/2);print("elastic interpolation midpoint error",err);assert err<1e-5
# Use dimensionless populations n/Q and t*gap. T evolves autonomously.
def rhs(t,y):
 n=y[:-1]*Q;T=y[-1];Z,e,cv,R=therm(T);u=n/Z
 flux=np.r_[rates*R[c]*Z[c]*(u[a]*u[b]-u[c]),interp(T)*(u[ea]*u[eb]-u[ec]*u[ed])]
 dn=St@flux;return np.r_[dn/Q,-e@dn/(n@cv)]/gap
rng=np.random.default_rng(64024)
for label,mult in [('P3 rich',np.r_[np.ones(v),np.full(N,5.),np.full(N,.2)]),('P5 rich',np.r_[np.ones(v),np.full(N,.2),np.full(N,5.)]),('nonuniform reservoir',rng.uniform(.2,3,D))]:
 n=nstar*mult;n*=Q/(charge@n);T=brentq(lambda T:n@therm(T)[1]-E0,.04,5);y0=np.r_[n/Q,T];sol=solve_ivp(rhs,[0,40],y0,method='BDF',rtol=2e-8,atol=1e-12);assert sol.success,sol.message
 qerr=np.max(abs(charge@sol.y[:-1]-1));ener=max(abs(Q*y[:-1]@therm(y[-1])[1]-E0)/E0 for y in sol.y.T);n1=sol.y[:-1,-1]*Q;rel=np.max(abs(n1/nstar-1));print(label,'T0',T,'steps',len(sol.t),'Qerr',qerr,'Eerr',ener,'max relative pop err',rel,'P5',n1[v+N:].sum()/n1[v:].sum());assert sol.y[-1].min()>=Ts[0] and sol.y[-1].max()<=Ts[-1];assert qerr<1e-7 and ener<2e-6 and rel<2e-3 and sol.y[:-1].min()>-1e-12
print('ALL ASSERTIONS PASSED')
