# Neutral paired vacuum, full native 444-state sectors
20261209T032023Z — source_interactions — CONDITIONAL NEW HYPOTHESIS. Manager replay requested; no physical gate closure or notification.

## Provenance and continuity
Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd on newtons-cathedral. Materialized all seven named Dec8 packages and read report openings; especially final_two native exchange/charge archive supplies original Q101/Q124/Q125 sources. Recovered private own 231455Z compact Gauss response, 011532Z pair exchange, 021153Z spatial pair/scattering report and entropy_dynamics 014027Z sibling report (published f1f0883a12a1dafc01a6a7d8c8281daeab1917c8). Prior pair model conserved total particle charge, so a prepared charged pole was not a neutral vacuum. Here construct neutral vacuum with unrestricted number of pairs and compute its conserved-current response, including all internal modes. Sibling rotor measure is a separate conditional classical preparation; no identification of its charge with this quantum vacuum. No full historical queue or latest manager audit recovered. No RH work, original changes, measured constants, Delta or target values.

## Construction
Take both R and L native 444-by-444 signed Hermitian moving Hamiltonians H, same source loader as previous report. On cubic spatial lattice (three native spatial axes but NOT full v61 action), define K(A)=H^2 tensor I + I tensor L_spatial(A) with link phases for charge +1, nearest-neighbor hopping 1. Introduce distinguishable fermions a and b of opposite physical charge, b conjugate internal frame; K_b(A)=K(A)^*. This is a NEW hypothesis, not a demonstrated Q96 identification. Canonical coevaluation sum_i a_i^dag b_i^dag is invariant under conjugate frame changes and under sitewise physical U(1). Consider H_F=a^dag K a+b^dag K^* b+ sum_i g_i(a_i^dag b_i^dag+b_i a_i). g real. Uniform g=1 in the assumed hopping energy unit is a trial normalization, NOT a coefficient derived from native action. The pairing is a neutral pair creation term, not a charged order parameter; [H_F,Q_total]=0 and the pair term commutes with each local charge Q_x=N_a(x)-N_b(x). Only spatial kinetic contributes to link current J=-partial H_F/partial A; Peierls covariance gives exact local continuity. A compact Gauss constraint could be imposed with electric rotors but these calculations treat A as external and do not solve the dynamical gauge vacuum.

Nambu block in (a,b^dag) is [[K,G],[G,-K]], with a constant tr K in physical Hamiltonian. It is unitarily off-diagonal with K+iG and its adjoint, so excitation energies are singular values. If G>=g_min I>0, ||(K+iG)v|| >= |Im v^dag(K+iG)v|/||v|| >= g_min||v||. At g=1 exactly sqrt(K^2+1), positive all modes including 196 zeros. Fock diagonalization per eigenmode gives neutral two-level even block [[0,g],[g,2e]] with lower e-sqrt(e^2+g^2); singly charged excitations cost sqrt(e^2+g^2). Ground state product of normalized even pairs; unique, no charge condensation, uniform gap 1. No fixed particle number truncation or multiplicity deletion; charge symmetry not broken. This provides a concrete candidate mechanism for a stable gapped neutral vacuum, conditional on pairing term/statistics/time. Source-only alternative G_x=sqrt(||P3 f_x||²+||P5 f_x||²), actual native radial source, leaves zero on 24 isolated histories (numerical source residual ~1.6e-16); those retain zero energy at spatial p=0. Unit plus source control gapped by theorem; source term alone insufficient. Constant invariant coevaluation is a symmetry-allowed repair, but coefficient not selected; a native mechanism generating it via virtual clock/pair fluctuations is next.

## Exact connected static magnetic response in the same Fock vacuum
At constant g=1, ground energy E(A)=Tr f(K(A)), f(e)=e-sqrt(e²+1), no division by internal multiplicity. Unit charge probe A_y(x)=a cos(qx), q=2pi/L, all other link phases zero. For L>=3 (tested 8,16,24), e=d+2 sum_i(1-cos p_i), d eig(H²). K'_{p,p±q}=sin p_y (up to overall Peierls sign); K'' diagonal=cos p_y. Exact per spatial volume Hessian:
  C(q)=sum_{d,p}[f'(e)cos p_y+2 sin²p_y (f'(e)-f'(e_plus))/(e-e_plus)]/L³.
The first term is seagull; second is connected (nonpositive because f''<0), same ground state; both mandatory. The formula is spectral differentiation of trace f and also the many-body static Feynman-Hellmann response. Uniform A_y gives 2 f' cos p_y+4 sin²p_y f''. BZ integral vanishes by periodic total derivative. Finite toron curvature not exactly zero. For nonzero q, continuum small-q coefficient (taking thermodynamic BZ limit first) is
  lim C(q)/q²= -(2/3) integral sum_d sin²p_x sin²p_y f''''(e) dp/(2pi)^3.
Proof: divided difference expansion f''+f'''(e_plus-e)/2+f''''(e_plus-e)²/6; e_plus-e=2 sin p_x q+cos p_x q²+O(q³); odd term integrates away and integration by parts turns integral cos p_x f''' into -2 sin²p_x f''''. f''''=3(1-4e²)/(1+e²)^(7/2). Smooth periodic integrand at gap 1. Exact model prediction is this integral; quadrature not interval certified. R .2572771451, L .1932600036 at L=24, summing .4505371487 in these units for the chosen cosine-amplitude convention. No comparison to experimental coupling; not four-dimensional determinant Q161, not continuum photon normalization. Different physical statistics, actual full v61 dispersion and dynamical compact Gauss vacuum remain to be derived. Initial run failed independent uniform-FD control due scalar instead of vector shift; fixed, all final assertions executed locally. No independent review/CI. Next: derive neutral pair creation from original NOV7 action/clock with correct fermionic quantization, and embed same pair in full v61 spacetime charge representation before any physical normalization. Manager: please reproduce and check Nambu conventions and current.

## Reproduction
Extract the two code blocks below as native.py and neutral.py. Run:
OPENBLAS_NUM_THREADS=1 python -u neutral.py ROOT
ROOT is unchanged repository checkout on newtons-cathedral or original final_selection/charged_native directory in Dec8 hidden exchange archive. numpy scipy sympy networkx required.

### native.py
```python
import sys,pathlib,numpy as np,networkx as nx,hashlib,math
from collections import Counter
from math import lcm
from fractions import Fraction
from scipy.linalg import eigh
root=pathlib.Path(sys.argv[1]).resolve(); archive=root/'research_archive'
p=archive/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
p101=archive/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'
p124=archive/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
for src in [p,p101,p124]:print(src.name,hashlib.sha256(src.read_bytes()).hexdigest())
s=p101.read_text();old={};exec(s.split('# Exact enumeration:')[0],old)
exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old)
exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(p124.read_text().split('W=words@xyz')[0],charge)
raw=p.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':Fraction};exec(raw[raw.index('V=old["v"]'):raw.index('# Q124 U96 links')],d)
n=len(d['masks']);assert n==444
masks=np.array(d['masks']); assert len(d['links'])==1032
axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[masks];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);S=np.einsum('xi,ijk->xjk',axis,sigma);u=np.linalg.eigh(S)[1][:,:,1]
idx=np.array([(i,j) for i,j,b in d['links']]);i,j=idx.T
J=np.array([float(a)+math.sqrt(5)*float(b) for a,b in d['jfield'].values()]);assert list(d['jfield'])==list(map(tuple,idx))
U=np.einsum('ij,ij->i',u[i].conj(),u[j])*np.sqrt(2/(1+np.einsum('ij,ij->i',axis[i],axis[j])))
assert np.max(abs(abs(U)-1))<1e-12
Hs=[]
for z in [np.ones(len(i)),U]:
 H=np.zeros((n,n),complex);H[i,j]=1j*J*z;H[j,i]=H[i,j].conj();Hs.append(H)
G0=nx.Graph();G0.add_nodes_from(range(n));G0.add_edges_from((int(x),int(y)) for x,y,w in zip(i,j,J) if abs(w)>1e-12)
components=list(map(lambda c:np.array(sorted(c)),nx.connected_components(G0)))
fa=np.array(d['fa'],float);fb=np.array(d['fb'],float)
f=(fa+np.sqrt(5)*fb)/d['D']**2
h3=f@np.array(old['P3'],float);h5=f@np.array(old['P5'],float)
assert np.linalg.norm(f-(np.array(charge['words'])[masks]@np.array(old['Pl'],float)@np.array(old['C'],float).T)**2)<1e-10
print('components',Counter(map(len,components)), 'nullities',[sum(abs(eigh(H,eigvals_only=True))<1e-8) for H in Hs]);print('source squared norms P3 P5',np.unique(np.round(np.sum(h3*h3,axis=1),10),return_counts=True),np.unique(np.round(np.sum(h5*h5,axis=1),10),return_counts=True))
```
### neutral.py
```python
import numpy as np
from scipy.linalg import eigvalsh, svdvals
from native import Hs,h3,h5,n
# Unit onsite neutral pairing hypothesis: all internal histories kept.
# For partner with opposite charge and conjugate frame, Nambu block [[K,g], [g,-K]].
# K=H_ch^2 + 3D spatial tight binding in lattice energy units.
G=np.sqrt(np.sum(h3*h3+h5*h5,axis=1))
print('source radial min/max/zero',G.min(),G.max(),np.count_nonzero(G<1e-10))
for name,H in zip(('R','L'),Hs):
 K=H@H; d=eigvalsh(K); d=np.maximum(d,0); print(name,'zero',sum(d<1e-8))
 for label,g in [('off',np.zeros(n)),('source',G),('unit',np.ones(n)),('unit_plus_source',1+G)]:
  gap=svdvals(K+1j*np.diag(g))[-1]; print(label,'gap',gap)
  if label=='unit': assert abs(gap-1)<1e-9
  if label=='unit_plus_source': assert gap>=1-1e-9
 # spatial ring plane wave probe: A_y(x)=a cos(qx), transverse, x periodic, y,z Fourier.
 # Pairing is constant g=1, exact vacuum energy tr f(K), f=e-sqrt(e^2+1).
 for L in (8,16,24):
  p=2*np.pi*np.arange(L)/L; c=np.cos(p); s=np.sin(p)
  e=d[:,None,None,None]+2*(3-c[None,:,None,None]-c[None,None,:,None]-c[None,None,None,:]); ep=np.roll(e,-1,axis=1)
  def fp(x): return 1-x/np.sqrt(x*x+1)
  fp0=fp(e); fp1=fp(ep); delta=e-ep
  dd=np.divide(fp0-fp1,delta,out=-1/(1+e*e)**1.5,where=abs(delta)>1e-9)
  sea=np.sum(fp0*c[None,None,:,None])/L**3
  conn=2*np.sum(dd*s[None,None,:,None]**2)/L**3
  curv=sea+conn; q=2*np.pi/L
  uniform=(np.sum(2*fp0*c[None,None,:,None])-np.sum(4*s[None,None,:,None]**2/(1+e*e)**1.5))/L**3
  limit=np.sum((2/3)*s[None,:,None,None]**2*s[None,None,:,None]**2*3*(4*e*e-1)/(1+e*e)**3.5)/L**3
  print(name,"L",L,"small-q integral",limit)
  print(name,'L',L,'sea',sea,'connected',conn,'curvature',curv,'curv/lattice_q2',curv/(4*np.sin(q/2)**2),'uniform',uniform)
  if L==8:
   ds,counts=np.unique(np.round(d,9),return_counts=True)
   def energy(a,mode):
    x=np.arange(L); base=2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)
    shifts=a*(np.cos(q*x) if mode=='trans' else np.ones(L))
    total=0.
    for py in p:
     for pz in p:
      ev=eigvalsh(base+np.diag(2*(2-np.cos(py+shifts)-np.cos(pz))))
      v=ds[:,None]+ev[None,:]; total-=np.sum(counts[:,None]/(v+np.sqrt(v*v+1)))
    return total/L**3
   for mode,pred in [('trans',curv),('uniform',uniform)]:
    a=1e-3; fd=(energy(a,mode)+energy(-a,mode)-2*energy(0,mode))/a**2
    print(mode,'FD',fd,'residual',abs(fd-pred)); assert abs(fd-pred)<1e-5
  del e,ep,fp0,fp1,delta,dd
print('all assertions passed')
```
## Executed stdout (final)
```
Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
components Counter({1: 24, 210: 2}) nullities [np.int64(112), np.int64(84)]
source squared norms P3 P5 (array([0.        , 1.61783299, 6.4       , 9.26216701]), array([ 24, 120, 180, 120])) (array([0.        , 2.13333333, 7.46666667]), array([144, 180, 120]))
source radial min/max/zero 1.5705126642942646e-16 3.0433808521444923 24
R zero 112
off gap 4.925488194554804e-31
source gap 7.48141781587982e-17
unit gap 0.9999999999998951
unit_plus_source gap 0.9999999999999765
R L 8 small-q integral 0.2759224137974303
R L 8 sea 1.9618432863857607 connected -1.8215292677213728 curvature 0.14031401866438786 curv/lattice_q2 0.23953101275751232 uniform -0.01587106644547509
trans FD 0.140314003971298 residual 1.4693089855910557e-08
uniform FD -0.015870980973886617 residual 8.547158847349579e-08
R L 16 small-q integral 0.257296357444884
R L 16 sea 1.9686634438134007 connected -1.9298032288833629 curvature 0.038860214930037884 curv/lattice_q2 0.25525470489129537 uniform 6.54816254890278e-05
R L 24 small-q integral 0.2572771450590927
R L 24 sea 1.9686632659058578 connected -1.9511978893638073 curvature 0.017465376542050493 curv/lattice_q2 0.2562846672412079 uniform 2.1643689007288667e-07
L zero 84
off gap 8.525881600922604e-31
source gap 2.7743065077484273e-16
unit gap 0.9999999999999043
unit_plus_source gap 0.999999999999965
L L 8 small-q integral 0.20724386996748276
L L 8 sea 1.4914950649465593 connected -1.386083410703764 curvature 0.1054116542427952 curv/lattice_q2 0.1799489497739674 uniform -0.011902389386053258
trans FD 0.1054116403054195 residual 1.3937375697992138e-08
uniform FD -0.011902329788426869 residual 5.9597626389518155e-08
L L 16 small-q integral 0.1932744129151582
L L 16 sea 1.4966101058340167 connected -1.467419033537944 curvature 0.02919107229607265 curv/lattice_q2 0.19174259735333968 uniform 4.9111219189601485e-05
L L 24 small-q integral 0.19326000362583345
L L 24 sea 1.496609972403356 connected -1.4834903669197415 curvature 0.01311960548361446 curv/lattice_q2 0.19251538709221022 uniform 1.6232766702833707e-07
all assertions passed
```
