# Connected current covariance on compact native Wilson ensemble
2026-12-09T103356Z. Conditional worker candidate, manager reproduction requested; no physical closure. No RH work.

## Provenance and scope
Read STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, opening RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d and acceleration 4107762f38fb4e83a1fdc84644a709bf345456b4. Read all seven Dec8 archive report openings, final-two detailed report and original source. Private search did not recover direct recent spectral-worker checkpoints; prior obstruction/mass reweighting not duplicated. Read sibling source_interactions 20261208T231455Z fd2497cca9794ea6776d26a7a81f3daffb0666b3 and gauge_pole 20261209T101703Z commit aa18f2fc5b84afeda0e0c3be2c2aad0c9e264ae5. No exhaustive archive/CI audit.

A: Q161 original source prefix SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366, including original Q101/Q124/Q125 888 chiral eigenvalues, native v61 11 links, spin matrices and charge multiplicities. Reuse gauge-pole's diagnostic k=1/256, not a derived physical scale. No Delta inserted into mass scale, no divisor, no measured input. Upstream source prefix prints archived diagnostics, unused in calculation. Native R_EXACT and M_EXACT are inherited source constants, not re-derived. Haar on compact period-6pi link torus, determinant-only conditional measure. Weight is bounded nonnegative product of integer powers of determinants, positive on an open set, hence finite positive normalization. This is not a derived primitive physical measure.

For S_i(A)=-c_i/2 sum_m log det(H_q(A)^2+(k e_m)^2), independently shift sectors A+t_i d. F=-log integral. J_i=d.S_i, K_i=d².S_i. F_ij=delta_ij E K_i-Cov(J_i,J_j). Common shift of every sector gives F(t+c1)=F(t) exactly by Haar translation. Thus every row of F_ij sums to zero, E K_i=sum_j Cov(J_i,J_j), F_ii=sum_(j != i) Cov(J_i,J_j). At zeros of determinant derive identities by differentiating smooth product, rather than log. This gives a nontrivial Monte Carlo convergence diagnostic and covariance row-sum control variate. Does NOT mean physical electromagnetic charge is zero: an actual external Wilson insertion is an observable, not an integration-variable shift. Relative shifts can have nonzero stiffness but are not common electromagnetic response.

At positive saddle, h_i=H_i d; Gaussian covariance h_i^T H^-1 h_j, common cancellation. Construct 1024 actual charge-one closed four-step temporal paths, 64 per site, each two pairs of complementary native time links. Two-step displacement (2,-1,-1,-1), four-step displacement wraps periodic lattice. All integer rows C G=0. Primitive momentum (pi,pi,pi,0) corresponds to physical (0,pi,pi,0), not low momentum. O=V^-1/2 sum_x (-1)^(x0+x1+x2) mean_path exp(i C_path A). Linear source d=weighted mean C/4, norm 1/4. Average Wilson phases AFTER exponentiation. Compare Gaussian connected variance of actual O with quotient HMC.

Independent search found a higher local branch than gauge-pole worker (action -1602392.6574 rather than -1605201.5857), 161 positive Hessian directions, min 4.4113, gradient .00923, not certified stationary/global minimum. Two 128-trajectory HMC chains, 112 retained each, accept 1/.96094. Common-shift covariance residual 4.50/2.40 versus total contact ~16.12; not converged. Actual Wilson variance .00224974/.00259348 versus Gaussian .00313176; do NOT interpret ratios as verified screening. This is frozen chiral source, not integrated history+vertex dynamics, no alpha calculated. Next use exact translation diagnostic and sector-covariance control variate, gauge-pole's lower-action branch, larger volume and actual low-k Wilson two-loop correlation. HMC step/seed chosen numerically, no physical parameter fitting.

B: independent construction with NOV7 original 190/H64/24 geometry and nonlinear source, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Execute geometry prefix with unused Delta/eta definitions removed. New explicitly conditional discrete vertex ensemble: all 4096 sign words of 12 vertices projected into native 8D portal, omit two zero projections, normalize to unit norm, retain word multiplicity, enumerate 24 Fourier modes, 98256 states. First 64 antipodal words had only roundoff hidden source, repaired with mixed parity. Not a derivation of physical vertex measure. Cases decoupled, original unit P3 term alone, unit P3/P5 extension (hypothesis). Omit original Delta-dependent entropy/second gain rather than insert target. NOT original full action. At fixed generic total phase Phi integrate all 64*24 complex history amplitudes, including two zero-energy Hbits channels lifted by nonzero clock holonomy. With A=Hbits+r²L, b from native nonlinear vertex source, conditional y mean mu=A^-1b, complex covariance 2A^-1. Free energy adds logdet A - b* A^-1 b/2. Conditional current mean Tr(A^-1A')+mu*A'mu/2, contact same with A'', variance Tr[(A^-1A')²]+mu*A'A^-1A'mu by complex Gaussian Wick. Include geometry clock current/contact, sum normalized discrete weights. Total covariance=mean conditional variance+variance conditional current. Nine FD comparisons passed. At Phi=pi/2 F'' ~ -4, mostly original two history zero modes. Unit mixed source barely changes result. Fixed-phase measure cannot freely integrate through charge-two zero holonomy; no stable saddle, no external Q161 map. Next derive compact history measure/confinement without deleting charged modes, and embed source into actual Wilson current. No independent CI or manager reproduction yet.

## Reproduce
Extract first Python code block as certificate.py and second as clock.py. Dependencies NumPy SciPy SymPy and original source dependencies. ROOT = original branch checkout or extracted Dec8 final_selection/charged_native. Run:
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py ROOT
    OPENBLAS_NUM_THREADS=1 python clock.py ROOT/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
For the second command the NOV7 file can also be taken from the original-action Dec8 archive. Code copied from executed local files; minor formatting of reproduction copy does not change algorithm. Full stdout follows. Original source assertions passed; final checks passed but explicit sampling convergence criterion failed. Last digits platform dependent. Manager please independently reproduce both identities and lower-saddle low-k observable before any physical claim. Original sources, RH archives and schedules unchanged.

## certificate.py
```python
#!/usr/bin/env python3
"""Conditional Q161 current covariance on gauge-pole Haar ensemble.
Run OPENBLAS_NUM_THREADS=1 python certificate.py ROOT, ROOT original checkout
or extracted final_selection/charged_native. k=1/256 inherited diagnostic only.
"""
import numpy as np
from itertools import product
from pathlib import Path
from scipy.optimize import minimize
from scipy.linalg import null_space
import sys,hashlib
src=Path(sys.argv[1]).resolve()/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
raw=src.read_text().split('# Fix: source-native KMS')[0];assert '# Fix: source-native KMS' in src.read_text()
print('source SHA256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
ns={'__file__':str(src),'__name__':'native_prefix'};exec(compile(raw,str(src),'exec'),ns)
D,F,B,g5,r=[ns[x] for x in ['D','F','B','g5','r']];M=float(ns['v'].M_EXACT);e=np.r_[ns['er'],ns['el']];qms=[(1.,6),(2/3,18),(1/3,18)]
assert len(e)==888 and sum(c*q*q for q,c in qms)==16
k=1/256;mm=(k*e)**2;_,ix=np.unique(np.round(mm,13),return_inverse=True);w=np.bincount(ix);m=np.bincount(ix,weights=mm)/w
T=g5@F;assert np.max(abs(g5@B-T.conj().transpose(0,2,1)))<1e-12
shape=np.array([2,2,2,2]);sites=np.array(list(product(*(range(n) for n in shape))));V=len(sites);L=11*V
x=np.repeat(np.arange(V),11);l=np.tile(np.arange(11),V);y0=sites[x]+D[l];sg=(-1.)**(y0[:,0]//shape[0]);y=np.ravel_multi_index((y0%shape).T,shape)
a=4*x[:,None,None]+np.arange(4)[None,:,None];b=4*y[:,None,None]+np.arange(4)[None,None,:];t=sg[:,None,None]*T[l];base=np.kron(np.eye(V),(3*r+1-M)*g5).astype(complex)
G=np.zeros((L,V));G[np.arange(L),x]=1;G[np.arange(L),y]-=1
# closed charge-one physical-time Wilson paths (two complementary pairs).
lookup={tuple(d):i for i,d in enumerate(D)};loops=[]
for v in range(V):
 for i,j in product(range(3,11),repeat=2):
  ip=lookup[tuple(np.array([2,-1,-1,-1])-D[i])];jp=lookup[tuple(np.array([2,-1,-1,-1])-D[j])]
  row=np.zeros(L);z=v
  for edge in [i,ip,j,jp]:
   row[11*z+edge]+=1;z=y[11*z+edge]
  assert z==v;loops.append(row)
C=np.array(loops);assert np.max(abs(C@G))==0
# primitive k=(pi,pi,pi,0); physical k=(0,pi,pi,0).
phase=(-1.)**(sites[:,0]+sites[:,1]+sites[:,2])/np.sqrt(V)
weights=np.repeat(phase/64,64);d=(weights@C)/4
assert np.linalg.norm(G.T@d)<1e-14 and np.linalg.norm(d)>0
print('volume loops source norm',V,len(C),np.linalg.norm(d),flush=True)
def calc(A):
 vals=[];gs=[]
 for q,c in qms:
  h=base.copy();u=t*np.exp(1j*q*A[:,None,None]);np.add.at(h,(a,b),u);np.add.at(h,(b,a),u.conj())
  E,U=np.linalg.eigh(h);den=E[:,None]**2+m;vals.append(-.5*c*np.sum(np.log(den)@w))
  R=(U*(E*((1/den)@w)))@U.conj().T
  gs.append(-2*c*np.sum((R[b,a]*u*1j*q).real,axis=(1,2)))
 return np.array(vals),np.array(gs)
def vg(A):
 s,g=calc(A);return s.sum(),g.sum(0)
def obs(A):return weights@np.exp(1j*(C@A))
rng=np.random.default_rng(173);toron=D@(3*np.pi/(2*shape)*np.array([0,1,1,1]));A=np.tile(toron,V)
# Reuse gauge-pole candidate, independently optimized.
res=minimize(vg,A+rng.normal(0,.005,L),jac=True,method='L-BFGS-B',options={'maxiter':300,'gtol':1e-7,'ftol':1e-14});A=res.x
U=null_space(G.T);eps=2e-5
J=U.T@np.column_stack([(vg(A+eps*v)[1]-vg(A-eps*v)[1])/(2*eps) for v in U.T]);assert np.linalg.norm(J-J.T)/np.linalg.norm(J)<1e-6;J=(J+J.T)/2;ev=np.linalg.eigvalsh(J);assert ev[0]>0
print('saddle',res.fun,'grad',np.linalg.norm(res.jac),'inertia',len(ev),'min max',ev[[0,-1]],flush=True)
h=(calc(A+eps*d)[1]-calc(A-eps*d)[1])/(2*eps);K=h@d
cov=(h@U)@np.linalg.solve(J,(h@U).T);response=np.diag(K)-cov
assert abs(response.sum())<2e-5*max(K.sum(),1)
Dobs=(weights*np.exp(1j*(C@A))*1j)@C@U
pred=np.vdot(Dobs,np.linalg.solve(J,Dobs)).real
print('gaussian contact',K,'cov',cov,'relative Hessian',response,'common',response.sum(),'Wilson variance',pred,flush=True)
P=U@np.linalg.solve(np.linalg.cholesky(J).T,np.eye(len(J)))
for seed in [805,806]:
 rng=np.random.default_rng(seed);A1=A.copy();s,g=vg(A1);curr=[];sea=[];ob=[];accept=0
 for it in range(128):
  v0=rng.normal(size=len(J));v=v0.copy();a1=A1.copy();f=s;gg=g.copy();step=.17;steps=int(rng.integers(7,15))
  v-=step/2*(P.T@gg)
  for j in range(steps):
   a1+=step*(P@v);f,gg=vg(a1);v-=step*(P.T@gg)*(.5 if j==steps-1 else 1.)
  if np.log(rng.random())<-(f-s+(v@v-v0@v0)/2):A1=a1;s=f;g=gg;accept+=1
  if it>=16:
   v1,gr=calc(A1);cur=gr@d;cur2=(calc(A1+eps*d)[1]-calc(A1-eps*d)[1])@d/(2*eps)
   curr.append(cur);sea.append(cur2);ob.append(obs(A1))
 curr=np.array(curr);sea=np.array(sea);ob=np.array(ob)
 COV=np.cov(curr,rowvar=False,bias=True);S=sea.mean(0);R=np.diag(S)-COV;W=np.mean(abs(ob-ob.mean())**2)
 print('chain',seed,'accept',accept/128,'N',len(ob),'current means',curr.mean(0),'contact',S,'cov',COV,'relative response',R,'common residual',R.sum(),'Wilson var',W,'ratio',W/pred,flush=True)
 print('halves common contact-cov',[(s1.mean(0).sum()-np.var(c1.sum(1))) for s1,c1 in zip(np.array_split(sea,2),np.array_split(curr,2))],'Wilson halves',[np.var(v) for v in np.array_split(ob,2)],flush=True)
 assert np.isfinite(R).all() and np.isfinite(W)
print('completed all numerical checks',flush=True)

```
## clock.py
```python
#!/usr/bin/env python3
"""Independent finite conditional clock/history+vertex ensemble; explicit NEW truncation.
Run python clock.py path/to/cathedral_constructed_joint_dynamics_2026_11_07.py.
Never evaluate its Delta-dependent terms. Original P3 source and geometry retained;
P5 unit gain and discrete vertex measure are hypotheses, not original full action.
"""
import numpy as np,sys,hashlib
from pathlib import Path
from scipy.special import logsumexp
src=Path(sys.argv[1]);raw=src.read_text().split('# For any 50-component complex vertex scalar')[0]
# Unused original Delta and eta definitions removed, no numerical rail input.
raw='\n'.join(s for s in raw.splitlines() if not s.startswith(('Delta=','eta=')))
ns={'__file__':str(src),'__name__':'geometry'};exec(compile(raw,str(src),'exec'),ns)
print('NOV7 SHA256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
C,P3,P5,Uh,Hbits,Iico,Eglobal,Plinear,r,N,D,Cbridge,geom,names,pairs=[ns[s] for s in ('C','P3','P5','Uh','Hbits','Iico','Eglobal','Plinear','r','N','D','Cbridge','geom','names','pairs')]
assert N==24
P=np.zeros((190,50))
for name in names:
 g=geom[name];o,v,vo=g['offset'],g['V'],g['v_offset'];P[o:o+v,vo:vo+v]=np.eye(v)
# All 12-vertex Ising words; mixed parity permits both source quartets.
words=1-2*((np.arange(4096)[:,None]>>np.arange(12))&1)
v=words@Iico@Eglobal.T;keep=np.linalg.norm(v,axis=1)>1e-10;v=v[keep];v=v/np.linalg.norm(v,axis=1,keepdims=True);z=v@P.T;print('nonzero projected words',len(v))
geo=.5*N*np.einsum('ni,ij,nj->n',z,D@D+Cbridge,z);norm=np.sum(z*z,axis=1)
f=(v@Plinear.T@C.T)**2
h3=np.sum((f@P3)**2,axis=1);h5=np.sum((f@P5)**2,axis=1)
assert np.max(h3)>1e-5 and np.max(h5)>1e-5
print("unit vertex source squared norm ranges",h3.min(),h3.max(),h5.min(),h5.max())
energies,deg=np.unique(np.rint(np.linalg.eigvalsh(Hbits)).astype(int),return_counts=True);assert energies.tolist()==[0,10,16,18] and deg.tolist()==[2,12,30,20]
w=2*np.pi*np.arange(N)/N
# exact conditional integral over all 64 complex history modes, all 24 frequencies.
# Vertex states restricted to z(t)=z_s exp(i w_m t), equal counting measure.
def calc(phase,g3,g5):
 t=phase/N;ang=2*t-w;L=2*r*r*(1-np.cos(ang));Lp=4*r*r/N*np.sin(ang);Lpp=8*r*r/N**2*np.cos(ang)
 A=energies[:,None]+L;assert A.min()>0
 ld=np.sum(deg[:,None]*np.log(A));J0=np.sum(deg[:,None]*Lp/A);K0=np.sum(deg[:,None]*Lpp/A);V0=np.sum(deg[:,None]*(Lp/A)**2)
 d=t-w;S=geo[:,None]+N*r*r*norm[:,None]*(1-np.cos(d));J=r*r*norm[:,None]*np.sin(d);K=r*r/N*norm[:,None]*np.cos(d);V=np.full_like(S,V0)
 J+=J0;K+=K0;S+=ld
 for en,h,g in [(18,h3,g3),(16,h5,g5)]:
  ix=(2*np.arange(N))%N;a=en+L[ix];ap=Lp[ix];app=Lpp[ix];b2=N*g*g*h[:,None]
  S+=.25*b2-.5*b2/a;J+=.5*b2*ap/a**2;K+=.5*b2*app/a**2;V+=b2*ap**2/a**3
 p=np.exp(-S-logsumexp(-S));assert abs(p.sum()-1)<1e-11
 current=np.sum(p*J);contact=np.sum(p*K);within=np.sum(p*V);between=np.sum(p*(J-current)**2);response=contact-within-between
 return -logsumexp(-S),current,contact,within,between,response,1/np.sum(p*p)
for label,g3,g5 in [('decoupled',0,0),('native_P3_only',1,0),('unit_both_extension',1,1)]:
 for phase in [np.pi/3,np.pi/2,2*np.pi/ns['phi']**2]:
  out=calc(phase,g3,g5);eps=1e-3;lp=calc(phase+eps,g3,g5)[0];lm=calc(phase-eps,g3,g5)[0];fd=(lp+lm-2*out[0])/eps**2
  assert abs((lp-lm)/(2*eps)-out[1])<1e-4 and abs(fd-out[5])<1e-4
  print(label,'phase',phase,'free energy, current, contact, within, between, response, effective vertex states',out,'FD',fd,flush=True)
print('all conditional clock derivative checks passed')

```
## Exact stdout: certificate.py
```text
source SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366
Ground state theorem: phi-centre gives 60, 30+30; robust 1<t<3: PASS
All five 190-cochain Hodge-Dirac Tr D²=720, Tr D⁴=3456: PASS
Full H64 source isometry and native 18/16 hidden energies: EXACT PASS
Moving chiral source: every minimal edge exactly ±8/√15, skew and zero divergence: EXACT PASS
Ground network 30+30 rectified icosahedron; charpoly λ^12(λ²+5)^4(λ²+8)^5: EXACT PASS
Spontaneous triplet contact spectrum: 1/2, (15±√5)/20 for ALL 60: PASS
golden epsilon 0.0032521976748036952 per-track delta 0.000135508236450153976
CONDITIONAL 24-step signed current: 0.00325219765489755466
CONDITIONAL 24-step entropy production: 8.81399137604988185e-07
Exact resolvent of iB: 12/z + 8z/(z²-5) + 10z/(z²-8)
Unitary 24-return trace: 12 + 8cos(√5 ε) + 10cos(2√2 ε)
PHYSICAL ARF STATUS: OPEN; no photon/fermion source-to-current identification
MOVING CATHEDRAL ARF CANDIDATE CERTIFICATE: PASS
Exact 444 Q(phi) source norm-square classes Counter({(np.int64(32), np.int64(-16)): 180, (np.int64(24), np.int64(-12)): 120, (np.int64(40), np.int64(-12)): 120, (np.int64(48), np.int64(-16)): 24})
All 1032 original charged Q96 links unitary+Ward, residual 4.010176434476845e-16 4.443370959115839e-16 minimum dot -0.3568220897730901
CPTP charge-preserving 444*96 Kraus instrument: conditional PASS
No singular charged axis at barrier; no physical time or 4D alpha claim
Q124 NATIVE CHARGED BARRIER EXTENSION: PASS
EXACT 1032 original all-five hidden wedge currents Counter({(False, Fraction(0, 1), Fraction(-8, 5)): 240, (False, Fraction(0, 1), Fraction(8, 5)): 240, (False, Fraction(0, 1), Fraction(0, 1)): 240, (False, Fraction(4, 1), Fraction(12, 5)): 120, (False, Fraction(-4, 1), Fraction(-12, 5)): 120, (True, Fraction(0, 1), Fraction(0, 1)): 72})
EXACT nonzero amplitude ratio phi^2 and sum J^2 4608*sqrt(5) + 16896
EXACT Tr(Hch^2) on 444 x 96 884736*sqrt(5) + 3244032
All 1032 Q96 charged intertwiners; 720 nonzero source-weighted blocks: PASS
ORIGINAL 192/528 v61 with seven real charges: gauge + Ward orders 1,2 PASS
Q125a source-derived coherent charged Wilson join: PASS
Physical time, relative kinetic scale and stable 4D photon residue OPEN
Q125 original 444-sector charged spectra 444 444
volume loops source norm 16 1024 0.25
saddle -1602392.6574073182 grad 0.009228363180447889 inertia 161 min max [4.41132591e+00 1.34872198e+04]
gaussian contact [8.31212957 5.35198207 2.49282472] cov [[4.89729068 2.09234267 1.32249621]
 [2.09234267 2.47650501 0.78313439]
 [1.32249621 0.78313439 0.38719412]] relative Hessian [[ 3.41483888 -2.09234267 -1.32249621]
 [-2.09234267  2.87547706 -0.78313439]
 [-1.32249621 -0.78313439  2.1056306 ]] common -4.067372660898627e-09 Wilson variance 0.003131757609553157
chain 805 accept 1.0 N 112 current means [-0.13514965  0.01625781 -0.02989649] contact [8.2889191  5.33780429 2.4914348 ] cov [[3.55611093 1.39553861 0.94815655]
 [1.39553861 1.96676393 0.56586992]
 [0.94815655 0.56586992 0.2796034 ]] relative response [[ 4.73280817 -1.39553861 -0.94815655]
 [-1.39553861  3.37104036 -0.56586992]
 [-0.94815655 -0.56586992  2.21183141]] common residual 4.496549776429796 Wilson var 0.0022497375021809022 ratio 0.7183625882534049
halves common contact-cov [np.float64(4.277183701790827), np.float64(5.22711626390848)] Wilson halves [np.float64(0.00227306938840137), np.float64(0.002147461570685207)]
chain 806 accept 0.9609375 N 112 current means [-0.09144388  0.00601506 -0.01991233] contact [8.29097778 5.33645896 2.49139044] cov [[4.49222589 1.61187157 1.16715974]
 [1.61187157 2.08373838 0.62775286]
 [1.16715974 0.62775286 0.33270229]] relative response [[ 3.79875189 -1.61187157 -1.16715974]
 [-1.61187157  3.25272059 -0.62775286]
 [-1.16715974 -0.62775286  2.15868815]] common residual 2.3965922883798347 Wilson var 0.0025934753413447828 ratio 0.8281213505903553
halves common contact-cov [np.float64(-1.5356438763105302), np.float64(6.36935274364569)] Wilson halves [np.float64(0.0034368748866832133), np.float64(0.001736166190659229)]
completed all numerical checks

```
## Exact stdout: clock.py
```text
NOV7 SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
nonzero projected words 4094
unit vertex source squared norm ranges 1.5064854173625324e-31 1.3959235378792845 2.102888841390532e-31 0.35555555555555646
decoupled phase 1.0471975511965976 free energy, current, contact, within, between, response, effective vertex states (np.float64(4324.536697382161), np.float64(2.3096795585811005), np.float64(5.180930156837403), np.float64(10.459481851479772), np.float64(0.05462077958363162), np.float64(-5.333172474226001), np.float64(185.44888496713997)) FD -5.333173248800449
decoupled phase 1.5707963267948966 free energy, current, contact, within, between, response, effective vertex states (np.float64(4325.112222321546), np.float64(0.0003216148201758128), np.float64(3.847594541884903), np.float64(7.792815184816085), np.float64(0.054779253634282654), np.float64(-3.999999896565465), np.float64(187.50104746548337)) FD -3.9999977161642164
decoupled phase 2.399963229728653 free energy, current, contact, within, between, response, effective vertex states (np.float64(4323.543193538774), np.float64(-4.3662044500928054), np.float64(8.614000898973284), np.float64(17.325634631255774), np.float64(0.0550131487318037), np.float64(-8.766646881014294), np.float64(190.61421848598974)) FD -8.766653991187923
native_P3_only phase 1.0471975511965976 free energy, current, contact, within, between, response, effective vertex states (np.float64(4324.6322060399), np.float64(2.309679641215782), np.float64(5.180931699902697), np.float64(10.459481901646605), np.float64(0.05462222472933245), np.float64(-5.33317242647324), np.float64(154.06402804137292)) FD -5.333175067789853
native_P3_only phase 1.5707963267948966 free energy, current, contact, within, between, response, effective vertex states (np.float64(4325.207731027001), np.float64(0.0003217102682097203), np.float64(3.847596083963486), np.float64(7.792815235291683), np.float64(0.05478074517485054), np.float64(-3.9999998965030477), np.float64(155.76887389063214)) FD -3.99999953515362
native_P3_only phase 2.399963229728653 free energy, current, contact, within, between, response, effective vertex states (np.float64(4323.638702314625), np.float64(-4.366204385585202), np.float64(8.614002439595433), np.float64(17.32563468218632), np.float64(0.05501470880357245), np.float64(-8.766646951394458), np.float64(158.35515872903008)) FD -8.766652172198519
unit_both_extension phase 1.0471975511965976 free energy, current, contact, within, between, response, effective vertex states (np.float64(4324.632252713841), np.float64(2.3096796408337825), np.float64(5.180931692561046), np.float64(10.459481901431955), np.float64(0.05462221782340032), np.float64(-5.3331724266943095), np.float64(154.04964797767093)) FD -5.333173248800449
unit_both_extension phase 1.5707963267948966 free energy, current, contact, within, between, response, effective vertex states (np.float64(4325.207777700721), np.float64(0.0003217098268496686), np.float64(3.8475960766247903), np.float64(7.792815235072833), np.float64(0.054780738054022976), np.float64(-3.9999998965020658), np.float64(155.75433476829372)) FD -3.9999977161642164
unit_both_extension phase 2.399963229728653 free energy, current, contact, within, between, response, effective vertex states (np.float64(4323.638748988021), np.float64(-4.366204385885732), np.float64(8.614002432268915), np.float64(17.325634681977036), np.float64(0.05501470136539238), np.float64(-8.766646951073513), np.float64(158.34037831111553)) FD -8.766653991187923
all conditional clock derivative checks passed

```
