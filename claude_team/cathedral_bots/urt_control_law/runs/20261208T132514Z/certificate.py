"""
Native nonlinear control: dark fiveplet orbit and selective parametric amplification
2026-12-08T132514Z. Local algebra and numerical checks; not a closed gate.
No RH work. Reproduce: OPENBLAS_NUM_THREADS=1 python -u certificate.py
Dependencies: Python, NumPy, SymPy, SciPy.

PROVENANCE
Original OCT28 docs/CATHEDRAL_MULTIPLATONIC_INTERACTING_FIELD_ACTION_2026-10-28.md
blob 05b1a061552207185794f1603b7dab247694d765; NOV7
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Both archived source
hashes independently checked. Read STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
relevant RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd,
AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, computation protocol
4107762f38fb4e83a1fdc84644a709bf345456b4, manager report
claude_team/cathedral_bots/research_manager/runs/20261208T130815Z/REPORT.md
blob a4635d77167cb03166332770515e7486fd5426cc. Reviewed relevant sections
of all seven supplied Dec 8 research packages and prior control-law,
manager, hidden-selector, energy-exchange, exact-certification checkpoints.
Prior control work established dark zonal quadratic source and linear
cross-channel orthogonality; prior OCT28 analysis derived passive forced
response, not Floquet stability of a self-consistent periodic orbit.
Historical retrieval and independent CI incomplete.

EXACT REDUCTION
Conditional homogeneous canonical Lorentzian continuation of OCT28;
not a derived time generator or the distinct NOV7 portal. Other solids,
edge/face fields and unsourced history modes are independent in OCT28,
so zero states for them are invariant. L is shell Laplacian, C is face
incidence, P3,P5 are hidden projectors, V5 shell eigenvalue-six projector.
a=V5 e0/sqrt((V5)00) is a unit vertex-zonal fiveplet. Exact
P3(Ca)^2=P5(Ca)^2=0. Thus x=A cos(sqrt(6)t)a, y=0 is an exact
solution for every real A, energy 3 A^2, with prepared orientation and
amplitude. No external pump is applied. The archive's frozen relative
gain is exposed as symbolic g, not set equal to a target mismatch.
Pull history amplitudes back with archived isometry Uh: stiffness
18 on P3, 16 on P5. Let D_j=2P_j diag(Ca) C, u=A cos(sqrt(6)t).
Differentiating original cubic and quartic terms gives linearized
potential Hessian vertex block L+u^2(D3^T D3+g^2 D5^T D5)/2,
history block diag(18,16), cross blocks -u D3 and -g u D5.
Inversion splits odd/even. Exact Gram D3^T D3 has zero low-high
cross block and two positive eigenvalues, each twice:
d_low=12/5+24sqrt(5)/25, d_high=12/5-24sqrt(5)/25.
Each odd triplet has a dark axial direction. D5^T D5 has characteristic
polynomial lambda^8(5lambda-4)^4/625 and nonzero space in V5.
Constant directions annihilated because P_j C=0. D3 kills V5,
D5 kills both odd triplets. Orthogonal singular-vector reduction yields
 x''=-(lambda+d*u^2/2)x+sqrt(d)*u*y
 y''=-mu*y+sqrt(d)*u*x.
Odd (lambda,mu)=(5+-sqrt5,18); even (6,16) with d=4g^2/5.
Instantaneous stiffness positive: determinant mu*lambda+
(mu/2-1)*d*u^2 > 0, but time-periodic stability is not guaranteed.
Odd block independent of g. Unit g used ONLY as a control in even
block and nonlinear simulation. No measured numbers or target rail.

EXECUTED RESULT
Floquet rates are log spectral radius divided by period; model time
dimensionless. At A=1.5,2,3 low-triplet/P3 rates positive numerically,
high-triplet/P3 and unit-gain P5 controls have no resolved exponential
growth. At A=6 unit-gain P5 instead grows. Zero rates do not prove
continuous stability intervals. Exact algebra and refined numerical
symplectic checks passed, no interval-enclosed eigenvalues.
Nonlinear full shell plus sourced history simulation: prepared odd
low-triplet seed epsilon at A=1.5, unit g, measured after ten periods.
Spatial inversion maps epsilon to -epsilon; analytic dependence at fixed
finite time gives odd history O(epsilon), even history O(epsilon^2)
because both vanish on the unperturbed solution. If odd leading
coefficient nonzero, squared history norm fraction scales O(epsilon^2).
Three simulations verify norm doubling and quadrupling, energy error
below 8.1e-12 at sampled times. This can produce very small P5
amplitude without inserting the mismatch, but it depends on arbitrary
seed and pump preparation. Never identify the squared classical
amplitude ratio with a quantum occupation, reverse transition probability,
or fit seed to historical Delta. Eigenvector signs/bases within the
degenerate plane may vary with library. No bath, irreversible fixed
point, native q-driven preparation or charge normalization derived.
No protected sources changed; both physical gates open.
Next gap: autonomous moving-contact generator selecting pump and seed
distribution, depletion/reinjection and attracting trace-preserving
population law independent of preparation. No electromagnetic claim.
Earlier refinement list was extended to cover positive-growth samples.

ACTUAL LOCAL STDOUT (minor last digit/platform variation possible)
odd block lambda, coupling squared, multiplicity: 5 - sqrt(5) 24*sqrt(5)/25 + 12/5 2
odd block lambda, coupling squared, multiplicity: sqrt(5) + 5 12/5 - 24*sqrt(5)/25 2
Exact dark orbit; two uncoupled axial directions; two doubly degenerate coupled blocks.
A 0.00 rates -0.000000000 -0.000000000 symplectic 9.38e-11
A 0.10 rates -0.000000000 -0.000000000 symplectic 8.34e-11
A 0.25 rates -0.000000000 -0.000000000 symplectic 6.06e-11
A 0.50 rates -0.000000000 -0.000000000 symplectic 4.12e-11
A 0.75 rates -0.000000000 -0.000000000 symplectic 3.87e-11
A 1.00 rates -0.000000000 -0.000000000 symplectic 5.26e-11
A 1.50 rates 0.193876952 -0.000000000 symplectic 8.58e-11
A 2.00 rates 0.022729175 -0.000000000 symplectic 1.44e-10
A 3.00 rates 0.173335233 -0.000000000 symplectic 3.28e-10
A 4.00 rates 0.000000000 -0.000000000 symplectic 2.68e-10
A 6.00 rates -0.000000000 -0.000000000 symplectic 2.14e-10
A 8.00 rates 0.000000000 0.000000000 symplectic 8.88e-10
Refinement and symplectic checks passed.
even Gram characteristic polynomial: lambda**8*(5*lambda - 4)**4/625
unit-gain even control A 0.00 rates -0.000000000
unit-gain even control A 0.50 rates -0.000000000
unit-gain even control A 1.00 rates -0.000000000
unit-gain even control A 1.50 rates -0.000000000
unit-gain even control A 2.00 rates -0.000000000
unit-gain even control A 3.00 rates -0.000000000
unit-gain even control A 4.00 rates -0.000000000
unit-gain even control A 6.00 rates 0.095836505
unit-gain even control A 8.00 rates 0.000000000
All controls passed.
seed 1.0e-04 history norms 0.000671242557 9.03321533e-07 fraction 1.8110272e-06 energy error 8.07e-12
seed 2.0e-04 history norms 0.00134205861 3.61307208e-06 fraction 7.24781564e-06 energy error 1.23e-12
seed 4.0e-04 history norms 0.00268070902 1.44488612e-05 fraction 2.90506109e-05 energy error 5.84e-12
Nonlinear seed-scaling checks passed.
"""
import numpy as np
import sympy as s
from itertools import combinations, product
from scipy.integrate import solve_ivp
phi=(1+s.sqrt(5))/2
v=[s.Matrix(p) for p in ([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])]
E={ij for ij in combinations(range(12),2) if s.simplify((v[ij[0]]-v[ij[1]]).dot(v[ij[0]]-v[ij[1]]))==4}
f=[t for t in combinations(range(12),3) if all(e in E for e in combinations(t,2))]
assert (len(E),len(f))==(30,20)
C=s.Matrix(20,12,lambda i,j:int(j in f[i])); L=5*s.eye(12)-s.Matrix(12,12,lambda i,j:int(tuple(sorted((i,j))) in E))
Lf=s.Matrix(20,20,lambda i,j:3 if i==j else -int(len(set(f[i])&set(f[j]))==2))
Ph=s.eye(20)-C*(C.T*C).inv()*C.T; P3=Ph*(5*s.eye(20)-Lf)/2; P5=Ph*(Lf-3*s.eye(20))/2
ls=[0,5-s.sqrt(5),6,5+s.sqrt(5)]
def simp(M): return M.applyfunc(s.simplify)
def proj(e):
    out=s.eye(12)
    for t in ls:
        if t!=e: out=out*(L-t*s.eye(12))/(e-t)
    return simp(out)
lo,mid,hi=[proj(e) for e in ls[1:]]
a=mid[:,0]/s.sqrt(mid[0,0]); ca=C*a
assert simp(P3*ca.multiply_elementwise(ca))==s.zeros(20,1)
assert simp(P5*ca.multiply_elementwise(ca))==s.zeros(20,1)
D=simp(2*P3*s.diag(*ca)*C); K=simp(D.T*D)
assert simp(D*mid)==s.zeros(20,12)
assert simp(lo*K*hi)==s.zeros(12)
blocks=[]
for lam,P in [(ls[1],lo),(ls[3],hi)]:
    B=simp(P*K*P); d=s.simplify(s.trace(B)/2)
    assert d.is_positive and simp(B*B-d*B)==s.zeros(12)
    blocks.append((float(lam),float(d)))
    print('odd block lambda, coupling squared, multiplicity:',lam,d,2)
print('Exact dark orbit; two uncoupled axial directions; two doubly degenerate coupled blocks.')
# Each block: x''=-(lambda+d*u^2/2)x+sqrt(d)*u*y; y''=-18*y+sqrt(d)*u*x.
T=2*np.pi/np.sqrt(6)
def mono(lam,d,A,rtol=2e-10,mass2=18.):
    def rhs(t,Y):
        u=A*np.cos(np.sqrt(6)*t); k=np.array([[lam+d*u*u/2,-np.sqrt(d)*u],[-np.sqrt(d)*u,mass2]])
        J=np.block([[np.zeros((2,2)),np.eye(2)],[-k,np.zeros((2,2))]])
        return (J@Y.reshape(4,4)).ravel()
    R=solve_ivp(rhs,(0,T),np.eye(4).ravel(),rtol=rtol,atol=rtol/20,method='DOP853').y[:,-1].reshape(4,4)
    S=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
    return np.log(np.max(np.abs(np.linalg.eigvals(R))))/T,np.max(np.abs(R.T@S@R-S))
for A in [0,.1,.25,.5,.75,1.,1.5,2.,3.,4.,6.,8.]:
    vals=[mono(lam,d,A) for lam,d in blocks]; print('A %.2f rates %.9f %.9f symplectic %.2e'%(A,vals[0][0],vals[1][0],max(v[1] for v in vals)))
for A in [.5,1.,1.5,2.,3.,4.,8.]:
    for lam,d in blocks:
        x=mono(lam,d,A); y=mono(lam,d,A,2e-12)
        assert abs(x[0]-y[0])<2e-8 and y[1]<1e-8
print('Refinement and symplectic checks passed.')

D5=simp(2*P5*s.diag(*ca)*C); K5=simp(D5.T*D5)
assert simp(D5*lo)==s.zeros(20,12) and simp(D5*hi)==s.zeros(20,12)
print('even Gram characteristic polynomial:',s.factor(K5.charpoly().as_expr()))
evs=K5.eigenvals(); even=[float(x) for x in evs if x!=0]
assert sum(evs[x] for x in evs if x!=0)==4
for A in [0,.5,1.,1.5,2.,3.,4.,6.,8.]:
    vals=[mono(6,d,A,mass2=16.) for d in even]
    print('unit-gain even control A %.2f rates %s'%(A,' '.join('%.9f'%v[0] for v in vals)))
    for d in even:
        x=mono(6,d,A,mass2=16.); y=mono(6,d,A,2e-12,mass2=16.)
        assert abs(x[0]-y[0])<2e-8 and y[1]<1e-8
print('All controls passed.')
# Nonlinear full shell and sourced history subspace, unit g diagnostic.
# All other OCT28 fields are independent free oscillators; zero is invariant.
cf,lf,p3,p5,af,kf=[np.array(z,dtype=float) for z in (C,L,P3,P5,a,K)]
af=af.ravel(); B=np.array(simp(lo*K*lo),dtype=float)
seed=np.linalg.eigh(B)[1][:,-1]
assert np.linalg.norm(B@seed-blocks[0][1]*seed)<1e-10

def nonlinear(eps):
    def rhs(t,Y):
        x,y,dx,dy=np.split(Y,[12,32,44]); z=cf@x; h=(p3+p5)@(z*z)
        return np.r_[dx,dy,-lf@x-cf.T@(z*(h-2*y)), -(18*p3+16*p5)@y+h]
    def energy(Y):
        x,y,dx,dy=np.split(Y,[12,32,44]); h=(p3+p5)@((cf@x)**2)
        return .5*(dx@dx+dy@dy+x@lf@x+y@(18*p3+16*p5)@y)+.25*(h@h)-y@h
    Y=np.r_[1.5*af+eps*seed,np.zeros(20+12+20)]
    sol=solve_ivp(rhs,(0,10*T),Y,t_eval=np.arange(11)*T,rtol=2e-12,atol=2e-14,method='DOP853')
    assert sol.success
    yy=sol.y[12:32,:]; n3=np.linalg.norm(p3@yy[:,-1]); n5=np.linalg.norm(p5@yy[:,-1]); err=max(abs(energy(q)-energy(Y)) for q in sol.y.T)/energy(Y)
    assert err<2e-9
    return n3,n5,n5**2/(n3**2+n5**2),err
prev=None
for eps in [1e-4,2e-4,4e-4]:
    out=nonlinear(eps); print('seed %.1e history norms %.9g %.9g fraction %.9g energy error %.2e'%(eps,*out))
    if prev:
        assert abs(out[0]/prev[0]-2)<.03 and abs(out[1]/prev[1]-4)<.15
    prev=out
print('Nonlinear seed-scaling checks passed.')
