# M2: inversion-pure material readout and C60 face projection
9 December 2026. Candidate conditional result; manager and Independent Audit to review. No gate closure, no RH work, no fitted targets.

## Provenance
Manager handoff 135223Z REPORT.md blob 880c6d6fda1a4e1dcb99804b9e0ee0f628b68c69; initial register blob 684fe61c3156e679f01bcf4f026477f2d08875a2; PROGRAMME, registry, STATE and research-state openings consulted. Prior lane 135254Z private checkpoint, manager 141134Z, audit 144636Z and Dec9 excitation replay read. Original geometry from replay native/nov7.py verified against git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Earlier lane checkpoint documents inspection of all seven Dec8 packages; not all reread this run. No new empirical inputs enter the model.

## Fixed prediction before reading experimental response
For any inversion-equivariant response Y at fixed invariant background, JY(d,q)=Y(-d,q) if d is inversion-odd and q even. The half-difference M=(Y(d,q)-Y(-d,q))/2 is odd, hence P5 M=0 for ALL shapes and amplitudes. This is exact, even for causal history-dependent nonlinear responses provided the entire input history and preparation transform covariantly. Native face inversion gives JP3=-P3, JP5=P5. On the actual native launches from manager, d has even/odd face amplitude ratio 2.620331843376929 owing to the noncentrosymmetric tetrahedron in the collective portal; q is even. Native norms at c=(2+sqrt(5))/3 are (.0858636671,0); at c=sqrt(5)-8/3 they are (0,.1874927509). Removing only the even part of the launch, without renormalizing, gives (.0858636671,0) and (0,0). Therefore pure molecular T1u electric dipole plus Hg quadrupole cannot realize BOTH native settings. The second setting is a double null, not P5 isolation. A material implementation would require independently measured even drive admixture or symmetry breaking, not an adjustable angle/gain to match the signal. The precise tetra/octa opposite launch is not a molecular T1u eigenmode. Random equivariant cubic controls, including complex response coefficients, verify the identity. No Delta inserted.

## Independent material and experimental measurement
Ikeda and Uosaki, J Phys Chem A 112 (2008) 790-793, DOI https://doi.org/10.1021/jp710147g, Figures 2-3 and Table 1, measured room-temperature C60 microcrystal Raman (785 nm CW), IR (KBr) and resonance hyper-Raman (790 nm pulsed, ~1 ps, 0.05 nJ, 14 cm^-1 illumination bandwidth; 30 min CCD exposure). This is an actual paired spectroscopy baseline, not a two-drive experiment. Table 1 reports Hg(1) Raman 271 and HRS 270 cm^-1, T1u(1) IR 526 and HRS 531 cm^-1; Gu(1) HRS 348 cm^-1 (recommended 353). Six Gg and six Gu normal-mode multiplets each exist, so parity/type alone cannot pick a quartet. Gg rows have no reported observed values in this table; blanks are not quantitative zeroes. Ordinary electric-dipole Raman sees even A/H, HRS sees odd modes including Gu. Observed even A/H in HRS are known departures from pure electric-dipole detector selection, interpreted in the paper as possible magnetic-dipole contribution. These do not measure the signed DQ material response or contradict its conditional parity theorem. The reported solid symmetry is approximately molecular Ih with Th perturbation, which retains inversion; actual surfaces, isotopic variation, and drives need separate calibration. Neither HRS nor IR intensities carry the relative complex signs needed here. Screenshot requests on the accessible text mirror failed; these values were transcribed from the parsed Table 1 and cross-checked against the publisher abstract, not digitized from figures. No uncertainty or numerical detection limit for absent Gg peaks was available; no inferred confidence interval. Supporting sources https://doi.org/10.1021/jp012874t (silent-mode assignments) and https://doi.org/10.1103/PhysRevB.50.173 (actual weak silent and combination modes in crystals). Ab initio nonlinear drive study https://doi.org/10.1021/acs.jpclett.7b02573 is simulation, not laboratory response. No qualifying real paired D/Q sign-cycled measurement located.

## Constructive atom-resolved alternative and spring null
C60 truncated icosahedron has 60 radial atomic coordinates at directed edges (i,j) of icosahedron, ideal points (2p_i+p_j)/3. A fixed 20x60 incidence H selects six atoms on each hexagon; each atom belongs to two hexagons. H H^T=6I+2A_face; full rank, min eigenvalue 1.527864045. W=(HH^T)^(-1/2)H defines a whitened radial readout without choosing measured frequencies; it intertwines inversion exactly. B_s=W^T P_s W are rank-4 orthoprojectors. This would be a physically specified readout from measured atom-resolved displacements, not an identification with C60 normal modes or a practical demonstrated instrument. Even with an independently specified equal scalar spring on each of the 90 nearest-neighbor bonds, L=3I-A, neither B_s commutes with L. Frobenius commutators sqrt(2), sqrt(10); each has TWO spectral lines with normalized weights shown below. Thus a geometrically well-defined readout is not a unique dynamical quartet. Equal radial springs are a generic dimensionless control, not real carbon force constants; full vector molecular force constants, mass, bond types and detector response require independent identification. No conversion to cm^-1, Hz or native history stiffness made.

## Next register ticket
M2/R1-PR-C60: owner Physical Observables, checker Independent Audit. For a pure-inversion sample, freeze both shape settings and the double-null prediction; separately prepare an independently calibrated even contribution to the nominal dipole launch if testing the actual native P5 survivor. Measure radial site displacements or independently resolved Gu/Gg quartet amplitudes with common phase reference, parity calibration, inversion-domain/orientation control, odd/even launch purity, frequency/time calibration, repeat covariance and detector mixing calibration. Use manager/audit midpoint-corrected four-phase and LO protocol, with dipole-off, quadrupole-off, non-null and reversed-sign shots. No-drive connected internal three-point correlations separately required for spontaneous preparation; driven scattering is not spontaneous. Closure criterion: real complex mixed amplitudes and uncertainties for both settings and both channels with independently established measurement map, compare native mixed launch and pure-inversion nulls before fitting; distinguish spectral copies. M1: prior continuous ground state remains chirality-only with degenerate local generation spectrum; derive stable non-A4-projective state and actual species current/poles, not arbitrary source coefficients. Charge normalization and hidden preparation remain open. All A-F open. No external CI or independent replay of new code yet. No changes to existing archives or schedules.

## Reproduction
Extract the Python block into test.py; obtain pinned source using git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py; run OPENBLAS_NUM_THREADS=1 python test.py nov7.py. NumPy/SciPy. The private checkpoint retains executed code verbatim. Outputs below are from the local execution; floating roundoff platform dependent.

```python
import hashlib,sys,numpy as np
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes(); blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert blob=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
P3,P5,C,F=[s[k] for k in ('P3','P5','C','Plinear')]; F=C@F
p=s['points']; neg=np.argmin(np.linalg.norm(p[:,None,:]+p[None,:,:],axis=2),axis=1); faces=[tuple(np.flatnonzero(r)) for r in C]; opp=[faces.index(tuple(sorted(neg[list(f)]))) for f in faces];J=np.eye(20)[opp];I=np.eye(20); O=(I-J)/2;E=(I+J)/2
assert np.linalg.norm(J@P3+P3)+np.linalg.norm(J@P5-P5)<1e-12
D=np.zeros(50)
for n,sign in [('tetrahedron',1),('octahedron',-1)]:
 g=s['geom'][n];D[g['v_offset']:g['v_offset']+g['V']]=sign*g['Pdip'][:,0]
D/=np.linalg.norm(D); d=F@D
G=s['geom']['dodecahedron']; x,y,z=s['unitrows'](G['points']).T
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3,0.]:
 Q=np.zeros(50);Q[G['v_offset']:G['v_offset']+G['V']]=x*x-y*y+c*(x*x+y*y-2*z*z);Q/=np.linalg.norm(Q);q=F@Q
 assert np.linalg.norm(O@q)<1e-12
 def obs(d,q):
  B=((d+q)**2-(-d+q)**2)/2
  return [float(np.linalg.norm(P@B)) for P in (P3,P5)]
 print('c',c,'native',obs(d,q),'parity pure projection (no renormalization)',obs(O@d,E@q))
 assert obs(O@d,E@q)[1]<1e-12
 if c==(2+np.sqrt(5))/3:assert obs(d,q)[1]<1e-12
 if c==np.sqrt(5)-8/3:assert obs(d,q)[0]<1e-12 and obs(d,q)[1]>0.18
print('native dipole even/odd ratio',np.linalg.norm(E@d)/np.linalg.norm(O@d))
rng=np.random.default_rng(901);err=0;peak=0
for _ in range(256):
 A=rng.normal(size=(20,20))+1j*rng.normal(size=(20,20));B=rng.normal(size=(20,20));u=O@rng.normal(size=20);v=E@rng.normal(size=20)
 def f(w):return A@(w*w)+B@(w*w*w)+w
 def Y(w):return (f(w)+J@f(J@w))/2
 m=(Y(u+v)-Y(-u+v))/2;err=max(err,np.linalg.norm(P5@m));peak=max(peak,np.linalg.norm(P3@m))
assert err<1e-10 and peak>1; print('random equivariant cubic mixed even max',err,'odd max',peak)
for t in [0,.001,.01,.1,1]:
 print('admixture',t,'P5 norm c=0',obs(O@d+t*E@d,E@q)[1])
print('PASS; pure inversion readout forbids the P5 mixed signal at BOTH settings; cannot identify native D with pure T1u.')
from scipy.linalg import eigh
from scipy.spatial.distance import cdist
edges=[(i,j) for i in range(12) for j in range(12) if abs(np.linalg.norm(p[i]-p[j])-2)<1e-10];assert len(edges)==60
R=np.array([(2*p[i]+p[j])/3 for i,j in edges]);dist=cdist(R,R);bond=min(dist[dist>1e-8]);A=(abs(dist-bond)<1e-10).astype(float);assert np.all(A.sum(1)==3)
H=np.array([[int(i in f and j in f) for i,j in edges] for f in faces]);assert np.all(H.sum(0)==2) and np.all(H.sum(1)==6)
G=H@H.T; e,V=eigh(G); W=(V/np.sqrt(e))@V.T@H;assert np.linalg.norm(W@W.T-I)<1e-12
J60=np.eye(60)[[edges.index((neg[i],neg[j])) for i,j in edges]];assert np.linalg.norm(W@J60-J@W)<1e-12
L=3*np.eye(60)-A; vals,U=eigh(L)
for P in (P3,P5):
 B=W.T@P@W;assert abs(np.trace(B)-4)<1e-12
 print('C60 radial projector rank',np.linalg.matrix_rank(B,tol=1e-10),'spring commutator norm',np.linalg.norm(L@B-B@L))
 seen=[]
 for a in np.unique(np.round(vals,10)):
  ids=abs(vals-a)<1e-8; weight=np.trace(U[:,ids].T@B@U[:,ids]); 
  if weight>1e-9:seen.append((float(a),float(weight/4)))
 print('normalized radial spectral measure (equal-spring control)',seen)
 assert abs(sum(w for a,w in seen)-1)<1e-12
print('C60 face-readout Gram minimum eigenvalue',min(e),'bond',bond,'PASS')
```

```text
c 1.4120226591665965 native [0.08586366707487104, 1.0818186445211028e-16] parity pure projection (no renormalization) [0.08586366707487102, 2.660518141812133e-17]
c -0.4305986891668767 native [1.1755711729008673e-16, 0.18749275085449987] parity pure projection (no renormalization) [1.0933520401902734e-16, 2.1843377875199762e-17]
c 0.0 native [0.05301735334239358, 0.17923760402242223] parity pure projection (no renormalization) [0.053017353342393596, 3.516828309942324e-17]
native dipole even/odd ratio 2.620331843376929
random equivariant cubic mixed even max 6.577402438720968e-14 odd max 105.22287324866372
admixture 0 P5 norm c=0 3.516828309942324e-17
admixture 0.001 P5 norm c=0 0.0001792376040224012
admixture 0.01 P5 norm c=0 0.0017923760402242372
admixture 0.1 P5 norm c=0 0.017923760402242223
admixture 1 P5 norm c=0 0.1792376040224222
PASS; pure inversion readout forbids the P5 mixed signal at BOTH settings; cannot identify native D with pure T1u.
C60 radial projector rank 4 spring commutator norm 1.4142135623730956
normalized radial spectral measure (equal-spring control) [(1.4384471872, 0.9850712500726666), (5.5615528128, 0.014928749927334064)]
C60 radial projector rank 4 spring commutator norm 3.1622776601683786
normalized radial spectral measure (equal-spring control) [(2.0, 0.8333333333333334), (5.0, 0.1666666666666667)]
C60 face-readout Gram minimum eigenvalue 1.5278640450004206 bond 0.6666666666666666 PASS
```
