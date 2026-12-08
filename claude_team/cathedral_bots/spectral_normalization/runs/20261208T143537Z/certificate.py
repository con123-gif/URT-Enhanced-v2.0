#!/usr/bin/env python3
"""Cathedral spectral normalization: local source covariance obstruction.
2026-12-08 14:35 UTC. Conditional theorem, local verification, review pending.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py ROOT
ROOT contains research_archive/ (e.g. extracted final_selection/charged_native).
Dependencies numpy, scipy. No Delta, experimental inputs, fitting or RH work.

PRIOR WORK: d90abafd04daf10235fcdd4af3254bdae20ff15d established a
conditional positive homogeneous mass-mixture bound and pointed to
annealed current covariance. Here extend the pointwise evenness result
to arbitrary spatially varying real mass fields, including noncommuting
real symmetric internal matrices. Distinct homogeneous-current selection
rule and nonnative complex controls identify what could evade it.

EXACT CONDITIONAL THEOREM:
Use native v61 Hermitian Wilson h_q(A): onsite (3r+1-M)gamma5,
forward P_j exp(iqA_j), P_j=gamma5 F_j, backward adjoint, real AP signs.
In original gamma basis U=gamma_1 gamma_3 (indices 0,1,2,3).
gamma_1 and gamma_3 are imaginary, gamma_0,gamma_2,gamma5 real.
Clifford algebra gives U gamma_a* U^dagger=gamma_a for all five
matrices, U unitary, U U*=-I. These are exact Gaussian-integer
identities; real rational hopping coefficients preserve them.
Extend U over sites and internal multiplicities. U h_q(A)* U^dagger=h_q(-A).

For onsite Hermitian B=direct_sum_x I4 tensor B_x consider the graded
extension K=h_q(A) tensor tau_z+B tensor tau_x. Constant grade rotation
puts K in off-diagonal form with blocks h_q(A)+iB and its adjoint.
The half-log absolute determinant of K equals log|det(h_q(A)+iB)|.
Constant scalar B=sqrt(m)I reproduces the Q161 half-log det(h_q^2+mI)
weight exactly. Inhomogeneous B is a specified extension, not a derived
new native spatial source law. Define S_q(A,B)=-log|det(h_q(A)+iB)|
where invertible. Antiunitary plus adjoint gives
 S_q(A,B)=S_q(-A,B*)=S_{-q}(A,B*).
Here * on B means entrywise conjugation. Consequently every real
symmetric B is pointwise even in A, independent of spatial variation
or commutation between local matrices. A real spatial multiplier of
fixed native H_R or H_L is simultaneously diagonalizable into real
scalar profiles for all 444 eigenvalues of each; covers 888 branches
without choosing a physical multiplier. Identical mass operators in
opposite charge blocks give evenness even when complex. Q161 counts
per sign are 3,9,9 at |q|=1,2/3,1/3; neutral blocks do not contribute.

For positive A-independent source measure with finite nonzero Z and
two derivatives under integral, F=-log int exp(-S)dnu,
 F''=E[S'']-Cov(S').
Pointwise S'(0,B)=0, so covariance vanishes identically in full link
space, not just on a chosen gauge probe. For differentiable source
families mixed gauge/source Hessian also vanishes at A=0, eliminating
bilinear Schur screening. Mean Hessian may nevertheless change under
spatial disorder; the old homogeneous Jensen bound does NOT automatically
extend. A finite measure, stability and physical continuum not proved.
At nonflat background evenness alone does not imply zero current.

Independent selection rule: for homogeneous source and background,
translation covariance (with real gauge sign implementing AP shift)
makes every conditional current constant by site per link direction.
All Fourier support is k=0, so covariance cannot screen any nonzero k,
even with nonzero conditional currents. More generally common translation
subgroup limits Fourier support to its annihilator. Inhomogeneous
charge-odd sources, A-dependent priors, changed hoppings not ruled out.

PHYSICAL PROBE: native eight complementary temporal paths satisfy
D_i+D_comp=(2,-1,-1,-1); conserved charge-one row averages two links
over eight paths and duration two, hence 1/16. At k=(s/2,s,0,0)
row*g=0 by telescoping. Test exact periodic s=pi,2pi/3 on two
volumes, real-space cosine probe, norm-scaled solely for FD conditioning.
No inverse coupling is inferred from directional curvature. The prior
actual fixed-mass unit-charge Wilson Gaussian inverse 8721.59436776971
at n24,k=.05 is read from final_two/wilson_results.json, not recomputed.
The covariance reduction is exactly zero for the theorem's class at
that momentum too. No H64 divisor. Not a lower bound on arbitrary
inhomogeneous mean Hessians.

CONTROLS: 16 real profiles (including real symmetric noncommuting
onsite matrices), four annealed directional curvature comparisons,
eight complex nonnative profiles, eight homogeneous nonzero-background
profiles. Complex sources with identical +/- masses cancel exactly;
conjugate B,B* opposite charges add currents. Equal-posterior covariance
diagnostics do not constitute a selected native measure or physical
coupling. All assertions locally passed. Full 888-mass import and
full Gaussian pole not rerun; only original vertices and source path.

PROVENANCE: original v61/Q161 SHA256 checked below. Read STATE.md
dd68baf057d534da9f1b36a4f01bb2ca747f2c00, relevant RESEARCH_STATE.md
91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS.md
a45bff80c17a9ffcfe344ffd61366806e726226d, acceleration
4107762f38fb4e83a1fdc84644a709bf345456b4. Seven Dec 8 package reports
inspected; not every historical check rerun. Prior private checkpoint
search did not index ZIPs; recovered prior checkpoint and GitHub
commit d90abafd04daf10235fcdd4af3254bdae20ff15d. Read sibling
source_interactions 131933Z (rank >=136), gauge_pole 132231Z (finite
volume curvature sign). Direct manager report path returned 404;
divergent common measure known from previous run, not rerun.
No independent review or CI. Source profiles are investigator-selected
controls, not physical parameters. No original files changed.

EXACT FINAL STDOUT:
source_sha256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366
exact spin identities 7, hopping identities 11
{"shape": [4, 2, 2, 2], "links": 352, "real_profiles": 8, "max_action_even_error": 8.526512829121202e-14, "max_real_current": 3.251869259979223e-14, "annealed_curvature_errors": [4.685334065168689e-11, 2.188713932316233e-10], "annealed_directional_curvatures": [0.07773896033662687, 0.15558519600542126], "complex_profiles": 4, "complex_unpaired_projected_currents": [0.0008751301249875754, 0.00010738867270095398, -2.419576579844638e-05, 0.00010805000691639736], "complex_unpaired_odd_action": [0.0018998229490989615, 0.002406662722648889, 0.0017307672632682625, 0.0015143779980917316], "identical_charge_pair_max_current": 0.0, "conjugate_mass_current_relation_max_error": 7.882149793969617e-16, "conjugate_pair_equal_posterior_covariance": 5.053574372891069e-07, "homogeneous_max_current": 0.5040319308929713, "homogeneous_nonzero_k_projection": 3.686287386450715e-18, "homogeneous_uniformity_error": 9.992007221626409e-16, "static_conservation_residual": 1.0408340855860843e-16}
{"shape": [6, 3, 2, 2], "links": 792, "real_profiles": 8, "max_action_even_error": 2.5579538487363607e-13, "max_real_current": 1.0204785512639874e-14, "annealed_curvature_errors": [2.4073104620825347e-12, 5.5100646267902675e-11], "annealed_directional_curvatures": [0.045729960230670406, 0.09252897751100113], "complex_profiles": 4, "complex_unpaired_projected_currents": [2.6990756676593983e-05, -7.060038345486287e-05, 3.096849359182653e-05, -0.00016695545691226672], "complex_unpaired_odd_action": [0.004824506065489231, 0.0020032969308090287, 0.0005010139127250568, 0.002664589199468992], "identical_charge_pair_max_current": 0.0, "conjugate_mass_current_relation_max_error": 8.502963957934817e-15, "conjugate_pair_equal_posterior_covariance": 2.6482353484308596e-08, "homogeneous_max_current": 0.3684260290330711, "homogeneous_nonzero_k_projection": 1.0867188698032243e-17, "homogeneous_uniformity_error": 5.551115123125783e-16, "static_conservation_residual": 5.828670879282072e-16}
ALL ASSERTIONS PASSED

RESUME HERE: derive from original Q125 Hopf transport and Q96 charge
registry whether local opposite-charge source mass operators are identical
or conjugate after Berry frame/spatial transport. If genuinely noncommuting
conjugate sources survive, derive their finite positive measure and
connected current covariance, then full conserved unit-charge response.
Otherwise investigate spatial disorder mean Hessian, not another divisor.
No physical gate closed.
"""
import ast, hashlib, sys, json
from pathlib import Path
from fractions import Fraction
from itertools import product
import numpy as np
from scipy.linalg import inv
root=Path(sys.argv[1]); vp=root/'research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'
qp=root/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
print('source_sha256',hashlib.sha256(vp.read_bytes()).hexdigest(),hashlib.sha256(qp.read_bytes()).hexdigest())
assert hashlib.sha256(vp.read_bytes()).hexdigest()=='e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75'
assert hashlib.sha256(qp.read_bytes()).hexdigest()=='fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366'
names={'M_EXACT','R_EXACT','DIRECTIONS'}; tree=ast.parse(vp.read_text()); parts=[x for x in tree.body if (isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices') or (isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in x.targets))]
parts=[x for x in parts if not isinstance(x,ast.Assign) or all(not isinstance(t,ast.Name) or t.id!='DIRECTIONS' for t in x.targets)]
ns={'np':np,'Fraction':Fraction};exec(compile(ast.Module(body=parts,type_ignores=[]),str(vp),'exec'),ns)
g,g5=ns['gamma_matrices']();r=float(ns['R_EXACT']);M=float(ns['M_EXACT']);I=np.eye(4); U=g[1]@g[3]
assert np.array_equal(U@U.conj().T,I)
assert all(np.array_equal(U@a.conj()@U.conj().T,a) for a in [*g,g5])
assert np.array_equal(U@U.conj(),-I)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
P=np.array([g5@((g[a+1]-r*I)/2 if a<3 else (g[0]-I)/16) for a in range(11)])
assert all(np.array_equal(U@p.conj()@U.conj().T,p) for p in P)
print('exact spin identities 7, hopping identities 11')

def setup(shape):
    xyz=np.array(list(product(*map(range,shape)))); V=len(xyz); ix={tuple(x):i for i,x in enumerate(xyz)}
    edges=[(i,ix[tuple((x+d)%shape)],a,-1 if x[0]+d[0]>=shape[0] else 1) for i,x in enumerate(xyz) for a,d in enumerate(D)]
    return xyz,edges

def operator(xyz,edges,A,d=1,q=1):
    V=len(xyz); n=4*d; h=np.kron(np.eye(V),np.kron((3*r+1-M)*g5,np.eye(d))).astype(complex)
    pp=np.kron(P,np.eye(d)[None,:,:])
    for e,(i,j,a,s) in enumerate(edges):
        H=s*pp[a]*np.exp(1j*q*A[e]); si=slice(i*n,(i+1)*n); sj=slice(j*n,(j+1)*n)
        h[si,sj]+=H; h[sj,si]+=H.conj().T
    return h,pp

def mass_matrix(m):
    V,d,_=m.shape; B=np.zeros((4*d*V,4*d*V),complex)
    for i in range(V): B[i*4*d:(i+1)*4*d,i*4*d:(i+1)*4*d]=np.kron(I,m[i])
    return B

def eval_action(h,pp,edges,A,B,q=1,grad=False):
    X=h+1j*B
    if not grad: return -float(np.linalg.slogdet(X)[1])
    R=inv(X,check_finite=False); n=pp.shape[-1]; out=[]
    for e,(i,j,a,s) in enumerate(edges):
        si=slice(i*n,(i+1)*n);sj=slice(j*n,(j+1)*n)
        J=1j*q*s*pp[a]*np.exp(1j*q*A[e]); out.append(-np.real(np.trace(R[sj,si]@J)+np.trace(R[si,sj]@J.conj().T)))
    return np.asarray(out)

def action(xyz,edges,A,B,d,q=1):
    h,pp=operator(xyz,edges,A,d,q);return eval_action(h,pp,edges,A,B,q)

def run(shape,seed):
    rng=np.random.default_rng(seed); xyz,edges=setup(shape); V=len(xyz); E=len(edges); z=np.zeros(E); A=rng.uniform(-.2,.2,E); maxsym=maxgrad=0.; vals=[]
    k=np.array([np.pi/(shape[1]),2*np.pi/shape[1],0,0]); assert abs(k[0]*shape[0]/(2*np.pi)-round(k[0]*shape[0]/(2*np.pi)))<1e-13
    row=np.zeros(11,complex); lookup={tuple(d):i for i,d in enumerate(D)}
    for i in range(3,11):
        j=lookup[tuple(np.r_[1,-1-D[i,1:]])]; assert np.array_equal(D[i]+D[j],[2,-1,-1,-1]);row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
    assert abs(row@(1-np.exp(-1j*D@k)))<1e-13
    jvec=(np.exp(-1j*xyz@k)[:,None]*row.conj()).real.flatten(); div=np.zeros(V)
    for v,(i,j,a,s) in zip(jvec,edges):div[i]+=v;div[j]-=v
    assert np.max(abs(div))<1e-13
    jvec/=np.linalg.norm(jvec)
    eps=1e-3; branch=[]
    for trial in range(8):
        d=1 if trial<4 else 2
        mm=rng.uniform(-.6,.6,(V,d,d)); mm=(mm+mm.transpose(0,2,1))/2
        if trial==0:mm[:]=0
        if trial==1:mm[:]=.1
        B=mass_matrix(mm); h,pp=operator(xyz,edges,z,d)
        sa=action(xyz,edges,A,B,d);sb=action(xyz,edges,-A,B,d);maxsym=max(maxsym,abs(sa-sb))
        grad=eval_action(h,pp,edges,z,B,grad=True);maxgrad=max(maxgrad,float(np.max(abs(grad))))
        sm=action(xyz,edges,-eps*jvec,B,d);s0=eval_action(h,pp,edges,z,B);sp=action(xyz,edges,eps*jvec,B,d)
        vals.append((sm,s0,sp)); branch.append(d)
    assert maxsym<1e-9 and maxgrad<1e-10
    errors=[]; slopes=[]
    for d in (1,2):
        data=np.array([v for v,b in zip(vals,branch) if b==d]); w=rng.dirichlet(np.ones(len(data))); w=w*np.exp(-data[:,1]+data[:,1].min());w/=w.sum(); dis=data-data[:,1,None]
        eff=-np.log(w@np.exp(-dis)); measured=(eff[0]+eff[2]-2*eff[1])/eps**2; expected=w@((dis[:,0]+dis[:,2])/eps**2); errors.append(float(abs(measured-expected)));slopes.append(float(measured))
    assert max(errors)<1e-5
    d=2; complex_grads=[]; odd_sym=[]; pair_max=0.; adj_max=0.
    for trial in range(4):
        C=rng.uniform(-.6,.6,(V,d,d))+1j*rng.uniform(-.6,.6,(V,d,d));C=(C+C.conj().transpose(0,2,1))/2
        B=mass_matrix(C);h,pp=operator(xyz,edges,z,d); gp=eval_action(h,pp,edges,z,B,grad=True); gm=eval_action(h,pp,edges,z,B,q=-1,grad=True)
        gc=eval_action(h,pp,edges,z,B.conj(),grad=True);pair_max=max(pair_max,float(np.max(abs(gp+gm))));adj_max=max(adj_max,float(np.max(abs(gp+gc))));complex_grads.append(float(gp@jvec));odd_sym.append(abs(action(xyz,edges,A,B,d)-action(xyz,edges,-A,B,d)))
    assert pair_max<1e-10 and adj_max<1e-10
    assert min(abs(np.asarray(complex_grads)))>1e-6 and min(odd_sym)>1e-5
    hom_max=0.;hom_projection=0.; hom_uniformity=0.
    for trial in range(4):
        aa=np.tile(rng.uniform(-.2,.2,11),V); B=mass_matrix(np.full((V,1,1),.1*trial)); h,pp=operator(xyz,edges,aa)
        J=eval_action(h,pp,edges,aa,B,grad=True); hom_max=max(hom_max,float(np.max(abs(J))));hom_projection=max(hom_projection,abs(float(J@jvec)))
        hom_uniformity=max(hom_uniformity,float(np.max(abs(J.reshape(V,11)-J.reshape(V,11).mean(axis=0)))))
    assert hom_max>1e-5 and hom_projection<1e-10 and hom_uniformity<1e-10
    print(json.dumps(dict(shape=shape,links=E,real_profiles=8,max_action_even_error=maxsym,max_real_current=maxgrad,annealed_curvature_errors=errors,annealed_directional_curvatures=slopes,complex_profiles=4,complex_unpaired_projected_currents=complex_grads,complex_unpaired_odd_action=odd_sym,identical_charge_pair_max_current=pair_max,conjugate_mass_current_relation_max_error=adj_max,conjugate_pair_equal_posterior_covariance=float(4*np.var(complex_grads)),homogeneous_max_current=hom_max,homogeneous_nonzero_k_projection=hom_projection,homogeneous_uniformity_error=hom_uniformity,static_conservation_residual=float(np.max(abs(div))))),flush=True)

run((4,2,2,2),161);run((6,3,2,2),162)
print('ALL ASSERTIONS PASSED')
