# Cone Energy — dark-sector protection versus physical sideband ratios (2026-12-02)

Preflight: root AGENTS.md and docs/CONTINUITY_PROTOCOL.md read; manager BOARD.md latest P-M29 directs protected measurable rotor ratios, no generic gaps. CONE_ENERGY.md PCE-HESSIAN and own prior CONE_ENERGY_PROTECTED_ROTOR_RATIO_OBSTRUCTION_2026-12-02.md (commit 019c117ace7519c18144bf8c368b6e929653a4cd) read; latter already excludes bright ratios under independent inertia variation and proposes dark-sector route. This is a distinct extension to a reflection-protected wave probe, not repetition of that no-go. Earlier full transcripts and separate specialist notes not exhaustively recovered. Dedicated separate file only; no changes to previous work, gates, workflows or schedules. New physical premise chosen here: independently tunable onsite energy at a symmetry-fixed vertex.

## Exact observable and obstruction

Use the same conservative graph-wave/rotor Hamiltonian as PCE-HESSIAN, now with real onsite terms included in A: H=-a^* A(theta) a + P^2/(2I), N=||a||^2 fixed, i adot=partial H/partial a*, canonical rotor equations. Dimensionless units J0 and hbar/J0 as before. All off-diagonal hopping strengths positive at theta=0, connected graph, finite real onsite energies. Add a large scalar shift to A for Perron-Frobenius if necessary. The lowest fixed-action energy is -Lambda N at positive Perron r, where Lambda is the largest eigenvalue of A(0); phases zero and rotor momentum zero. Diagonal terms do not alter the phase screening identity. The reduced Hamiltonian about the relative equilibrium has m=Q^T(Lambda Id-A)Q, c=Q^T C, D=2 w r_u r_v for one chord, C=-sqrt(2)w r_v e_u+sqrt(2)w r_u e_v, Q orthonormal basis of r-perp. The mass-normalized squared-frequency matrix is
L=[[m^2, sqrt(m)c/sqrt(I)],[c^T sqrt(m)/sqrt(I),D/I]].
Positive definiteness follows as in PCE-HESSIAN by a fixed-phase connected spanning subgraph, with the global phase/action pair removed. Our graph has two mirrored paths joining common hubs, with a movable chord phase on the hub-to-hub edge. No arithmetic or zeta data are model inputs.

More generally let a reflection R fix both chord endpoints and commute with the real symmetric hopping/onsite matrix A. Its unique positive Perron vector is even. Every odd vector is zero at fixed sites, orthogonal to r and to C. Hence the odd-sector eigenvectors u_j with A u_j=nu_j u_j are exact rotor-dark wave modes; L has squared eigenvalue (Lambda-nu_j)^2 with zero rotor component, for every I. Distinct odd eigenvalues give distinct positive relative sideband frequencies omega_j=Lambda-nu_j. A phase-sensitive wave receiver on opposite branches sees the odd modes even when the rotor receiver cannot. For a mass-normalized generalized force f in the odd sector the exact collocated susceptibility is sum_j |<f,u_j>|^2/(omega_j^2-omega^2) (unit canonical mass coordinates; physical drive and receiver must be calibrated to those coordinates). No cancellation of positive pole weights.

Now vary a single onsite diagonal matrix element delta at a reflection-fixed hub h. This preserves the entire reflection symmetry, and the odd block A_- is literally unchanged, since every odd vector vanishes at h. But Hellmann-Feynman gives Lambda'(delta)=r_h^2/N>0 at every finite delta (connected positive hopping). Thus
d omega_j/d delta=r_h^2/N,
omega_j-omega_k=nu_k-nu_j,
d log(omega_j/omega_k)/d delta=(r_h^2/N)(1/omega_j-1/omega_k).
For any distinct odd sideband frequencies the ratio derivative is nonzero. This is an exact obstruction to protecting distinct relative sideband ratios by reflection plus inertia darkness alone, even with a symmetry-preserving perturbation. Conversely the frequency differences are exactly protected against this hub perturbation and inertia, because the odd block does not change. This is ordinary linear spectral decoupling, not evidence of a prime hierarchy. Branch couplings change the differences themselves. Laboratory distinction: the underlying bare odd carrier frequencies in the original Schrödinger-like equation are -nu_j, whereas omega_j are positive beat frequencies relative to the independently measured Perron carrier -Lambda. A common onsite shift of the whole graph is just a frequency reference change, but this local hub shift changes the measured beat. Do not claim the bare odd carrier ratios vary under the hub perturbation.

Exact additional nodal control: even a reflection-breaking onsite perturbation at a site where a particular u_j has zero amplitude leaves A u_j=nu_j u_j exactly. It remains orthogonal to the new Perron vector and vanishes on the two chord endpoints, so its rotor darkness survives (assuming connected hopping and unique Perron vector). Therefore symmetry breaking by itself need not brighten a dark mode. Non-nodal breaking is not guaranteed to brighten every mode; measured residues below are a finite example, not a universal exponent.

## Executed controlled experiment

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 24 models (3,5,8 sites per branch; uniform, three normalized position-power-law strengths and four independent seeded mirrored random controls each, with random mirrored onsite terms). Five hub detunings [-2,-.5,0,.5,2], two inertias [.3,3]; 240 full reduced eigenproblems plus eight nodal/non-nodal symmetry-breaking checks. Max squared-frequency matching error 9.592326932761353e-14; max dark eigenvector residual 1.4469978722130881e-12; max invariant difference error 8.881784197001252e-16; max independent finite-difference derivative error 1.8963957487683203e-10; max relative off-pole response discrepancy 1.2319034681240737e-12. All final assertions passed. Initial unnormalized power-law weights (1,2,...,k+1)^(-p) produced an unresolved lowest bright squared-frequency -4.263256414560601e-14 at k=8,p=2,delta=2,I=.3, with Perron amplitude as small as 1.63e-7. This failed positivity assertion is retained explicitly as a numerical conditioning limitation, not physical instability or proof. Final controls used (1+j/(k+1))^(-p) to keep the unrelated bright gap resolvable. No claim about that unresolved numerical eigenvalue.

For five-site branches, ratio largest/smallest odd relative frequency at successive detunings:
uniform: 13.01773047,10.33321439,8.96346377,7.39737515,3.74389204.
power1: 12.54461398,6.85558209,5.40887325,4.29331913,2.52428673.
random0: 26.94954830,24.02131462,22.02707883,18.80614224,5.66913948.
Uniform consecutive signed differences (ordered by increasing nu): -.73205081,-1,-1,-.73205081. power1: -.56572349,-.70243435,-.70243435,-.56572349. random0: -1.11606681,-.91403938,-.87484143,-1.06807876. These are not universal across material controls.
For uniform five-site branch middle odd mode, single branch site 1 detunings 0,.001,.01,.1 give rotor participation 1.53e-31,8.05e-16,7.98e-12,7.24e-8, respectively; overlaps with original projected mode >.9988. Site 2 is a node of that eigenvector: same perturbations retain overlap 1 within roundoff and participation <2e-31. No claim of universal fourth-power brightening.

Physical test: independently calibrate hopping, local hub detuning and carrier, prepare phase-coherent equal-branch system with hub chord rotor, drive/read opposite branch antisymmetric signals and rotor angle separately. Alter inertia at fixed onsite terms, then vary hub onsite term at fixed inertia, and compare absolute relative beat shifts to the measured carrier shift, and differences to unperturbed odd-block spectrum. Predict dark receiver residues zero, all odd beat shifts identical, relative ratios drift while differences stay fixed. Perturb a mapped nodal versus non-nodal site as an independent control. Laboratory bandwidth, damping, nonlinearity, mode crossings, and changed material parameters not modeled; no hardware or CI run. No inference of logarithmic or RH-specific law.

## Reproduction (executed locally)

```python
import numpy as np
from scipy.linalg import eigh, null_space
rng=np.random.default_rng(20261202)
def model(k,mode):
 n=2*k+2; h0,h1=0,n-1
 e=[(h0,1)]+[(i,i+1) for i in range(1,k)]+[(k,h1)]
 if mode=='uniform': w=np.ones(k+1)
 elif mode.startswith('power'): w=(1+np.arange(0,k+1,dtype=float)/(k+1))**(-float(mode[5:]))
 else:w=rng.uniform(.5,1.5,k+1)
 A=np.zeros((n,n))
 def mirror(i):return i+k if 1<=i<=k else i
 for (i,j),g in zip(e,w):
  for u,v in [(i,j),(mirror(i),mirror(j))]:A[u,v]=A[v,u]=g
 A[h0,h1]=A[h1,h0]=.7
 if mode.startswith('random'):
  d=rng.uniform(-.3,.3,k); A[np.arange(1,k+1),np.arange(1,k+1)]=d; A[np.arange(k+1,2*k+1),np.arange(k+1,2*k+1)]=d
 U=np.zeros((n,k)); U[np.arange(1,k+1),np.arange(k)]=1/np.sqrt(2); U[np.arange(k+1,2*k+1),np.arange(k)]=-1/np.sqrt(2)
 return A,U
maxspec=maxdark=maxgap=maxder=maxresponse=0.;count=0; examples=[]
for k in [3,5,8]:
 for mode in ['uniform','power0.5','power1','power2','random0','random1','random2','random3']:
  A,U=model(k,mode); odd=U.T@A@U; nu,V=eigh(odd); ref=None;ratios=[]
  for delta in [-2.,-.5,0.,.5,2.]:
   B=A.copy();B[0,0]+=delta; eig,Q0=eigh(B); Lam=eig[-1];r=abs(Q0[:,-1])*np.sqrt(len(B));M=Lam*np.eye(len(B))-B;Q=null_space(r[None,:]);m=Q.T@M@Q;v,W=eigh(m);root=(W*np.sqrt(v))@W.T
   C=np.zeros(len(B));C[0]=-np.sqrt(2)*.7*r[-1];C[-1]=np.sqrt(2)*.7*r[0];D=2*.7*r[0]*r[-1];b=root@Q.T@C
   omega=Lam-nu; assert np.min(omega)>0
   assert np.linalg.norm(U.T@r)<1e-10 and np.linalg.norm(U.T@C)<1e-10
   for I in [.3,3.]:
    L=np.block([[m@m,b[:,None]/np.sqrt(I)],[b[None,:]/np.sqrt(I),np.array([[D/I]])]])
    ev,Z=eigh(L);assert ev[0]>0,(k,mode,delta,I,ev[0], D, np.linalg.eigvalsh(m)[0], r)
    dark=np.vstack([Q.T@U@V,np.zeros((1,k))]);err=np.max(abs(L@dark-dark*omega**2));maxdark=max(maxdark,err);assert err<1e-10
    er=max(np.min(abs(ev-x*x)) for x in omega);maxspec=max(maxspec,er);assert er<1e-10
    x=.17*ev[0]; f=dark@np.ones(k)/np.sqrt(k); resp=f@np.linalg.solve(L-x*np.eye(len(L)),f); pred=np.mean(1/(omega**2-x));er=abs(resp/pred-1);maxresponse=max(maxresponse,er);assert er<1e-9
    count+=1
   gaps=np.diff(omega);ref=gaps if ref is None else ref;er=np.max(abs(gaps-ref));maxgap=max(maxgap,er);assert er<1e-12
   h=1e-5; E=np.zeros_like(B);E[0,0]=h;fd=(eigh(B+E,eigvals_only=True)[-1]-eigh(B-E,eigvals_only=True)[-1])/(2*h);er=abs(fd-r[0]**2/len(B));maxder=max(maxder,er);assert er<1e-8
   ratios.append(omega[0]/omega[-1])
  assert np.all(np.diff(ratios)<0)
  if k==5 and mode in ['uniform','power1','random0']:examples.append((mode,ratios,ref.tolist()))
print('models',24,'eigensystems',count,'max errors',maxspec,maxdark,maxgap,maxder,maxresponse)
for e in examples:print(e)
A,U=model(5,'uniform');nu,V=eigh(U.T@A@U);target=2
for site in [1,2]:
 for eps in [0,.001,.01,.1]:
  B=A.copy();B[site,site]+=eps;ev,Q0=eigh(B);r=abs(Q0[:,-1])*np.sqrt(len(B));Q=null_space(r[None,:]);m=Q.T@(ev[-1]*np.eye(len(B))-B)@Q;v,W=eigh(m);root=(W*np.sqrt(v))@W.T
  C=np.zeros(len(B));C[0]=-np.sqrt(2)*.7*r[-1];C[-1]=np.sqrt(2)*.7*r[0];b=root@Q.T@C;D=2*.7*r[0]*r[-1];L=np.block([[m@m,b[:,None]],[b[None,:],np.array([[D]])]])
  l,Z=eigh(L);dark=np.r_[Q.T@U@V[:,target],0];j=np.argmax(abs(Z.T@dark)); print('breaking',site,eps,'overlap',abs(Z[:,j]@dark)**2,'rotor residue',Z[-1,j]**2)
```

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; independent manager audit pending. No substantial arithmetic-specific discovery or decisive global falsification. No notification. RESUME HERE: do not repeat finite rotor bright/dark gap or ratio sweeps; exact differences protected only under exterior detuning are not a new universal selector. Manager may decide whether the nodal selection rule has payoff in its native geometry, or redirect lane to independently generated dynamic constraint with an actual physical invariant. Preserve all earlier notes.
