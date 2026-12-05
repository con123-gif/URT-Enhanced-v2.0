# PSI68 — multichannel return: a common control is insufficient without symmetry

2026-12-05. Manager handoff, Spiral Interactions lane. Preflight root AGENTS, docs/RESEARCH_STATE (91e1c96f), research log (4fccb595), protocol (ca67d897), continuity (61459cfd), registry (6b2eba5c), CI summary (145e1658, unrelated Cathedral run 47456911512), BOARD (3a0f0f14, M79 tail), SPIRAL_INTERACTIONS (63cdcb79 tail), exact PSI67 commit 1944f792d3d682d1f709bbe0c057a1be244856c2 read. Dedicated AGENTS absent (404). PSI66 established linear cancellation, PSI67 local nonlinear return with tunable g; M79 requests many-channel escape/return. Extend PSI67 without reusing its single-channel numerical evidence. Auxiliary records and full historical discussions not exhaustively retrieved. No novelty claim in general coupled-oscillator bifurcation theory. No changes to old research, gates, queue, protected workflows or schedules.

## Exact local theorem

Extend the dimensionless conservative Hamiltonian to three coordinates:
H=(p²+q1²+q2²-x²-r1² y1²-r2² y2²)/2+(x⁴+y1⁴+y2⁴)/4+(g1 x² y1²+g2 x² y2²+h y1² y2²)/2.
All momenta equal velocities; r_i>0 and h fixed (nonnegative in tests). No drive or damping. Dimensionless time uses inverse axial small-signal instability rate, displacement uses axial quartic scale; other coefficients are independently variable dimensionless material ratios, not measured universal constants. E'=0 exactly. Axial pulse X=sqrt(2) sech t; tangent transverse nulls Y_i=sech^r_i t when g_i0=r_i(r_i+1)/2. No primes, zeta, or target spectrum used.

Normalize y_i=A_i w_i, w_i(0)=1, a_i=A_i². For sufficiently small a, a unique nearby even H² pulse with both channels normalized exists at g(a) with g_i=g_i0+Σ_j C_ij a_j+O(|a|²). Define u_j by L_x u_j=-g_j0 X Y_j², L_x=d²/dt²-1+3X², and D_i=∫_0^∞ X²Y_i² dt. Then
C_ij= -∫_0^∞ Y_i² [2 g_i0 X u_j + h_ij Y_j²] dt / D_i, h_ii=1, h_ij=h for i≠j.
For proof: insert y_i=A_i w_i into the Euler-Lagrange equations; use the same even H² to L² maps as PSI67, with two independent w_i(0)=1 constraints. At a=0, L_x is invertible on even functions, since its only decaying kernel X' is odd (Wronskian). L_i=d²/dt²-r_i²+g_i0 X² has one-dimensional decaying even kernel span(Y_i), closed range Y_i-orthogonal; essential spectrum bounded away from zero. The derivative in (x,w1,w2,g1,g2) is triangular: solve axial equation first; project each transverse equation on Y_i to determine its own dg_i with nonzero coefficient ∫ X²Y_i², solve the range equation, use w_i(0) to fix the remaining kernel coefficient. Bounded inverse and smooth implicit function theorem yield the joint pulse for arbitrary sufficiently small a, with both tails decaying, zero energy. Differentiating gives u_j and C above. This does not imply material g can adjust itself dynamically. If C invertible the inverse function theorem makes g locally one-to-one as a function of a (extend analytically to signed a); fixed g permits at most one squared-amplitude pair in this local even normalized branch, not an open ensemble. At a_i=0 the auxiliary normalization is mathematical continuation, not a physical requirement on an absent channel.

Reciprocity constraint: D_i C_ij=D_j C_ji because g_i0 X Y_i²=-L_x u_i and L_x self-adjoint on even functions, and direct h_ij=h_ji. This weighted symmetry does not force C singular or make its quadratic form positive.

Exact r1=r2=2 control: g_i0=3, u_i=(sqrt(2)/2)(sech³ t-2 sech t) from PSI67 (direct substitution). D=16/15 and using I_(k+2)=k I_k/(k+1), C_ii=3 and C_ij=3+(1-h)3/7. For h=0, det C= -135/49, eigenvalues 45/7 and -3/7. Independent control settings required to cover an open set of preparation amplitudes. More sharply, exchange symmetry and smoothness give g1-g2=(a1-a2)[-3/7+O(|a|)] at h=0; locally common g1=g2 permits ONLY a1=a2 when both channels present. Proof of factor: exchange maps branch to branch by uniqueness; antisymmetric smooth function vanishes on diagonal and factors by integrating its transverse derivative. Thus, at fixed total a1+a2>0, a continuous preparation-angle density has zero probability of exact local even joint return under a common g; no claim about remote or non-even or multipulse returns. At h=1 with equal r, transverse rotational symmetry instead makes g1=g2 a function of a1+a2 only: rotate a single two-coordinate homoclinic from PSI67 to any angle, use uniqueness. Fixed total amplitude then permits exact common control for all angles at the corresponding nonlinear g. This is symmetry protection, not self-selection. It does not imply a dissipative attractor. Exact contrast holds without numerical fit.

## Independent fixed-material observable

For fixed g near g0, prepare y_i(0)=A_i, all velocities zero, choose larger positive root for x(0)^2 from H=0. For g-g0=O(|a|), its first-order x correction is Σ u_j a_j: even initial derivative zero, and first-order energy relation fixes x(0) since d(-x²/2+x⁴/4)/dx at X(0) is sqrt(2); the decaying u_j has that same relation by energy conservation and decay. Define normalized signed return indicator W_i(L)=Y_i(L)(y_i'(L)/A_i) - Y_i'(L)(y_i(L)/A_i). Exact differential identity W_i'=Y_i[(r_i²-y_i²-g_i x²-h y_k²)-(r_i²-g_i0 X²)] y_i/A_i. W_i(0)=0. In the small-a expansion at fixed L the signed indicator is integral of the corresponding forcing against Y_i². For coefficient limit L→∞ AFTER a→0, W_i coefficient becomes D_i[Σ C_ij a_j-(g_i-g_i0)], up to the first-order truncation; finite L uses truncated integrals, not uniform nonlinear asymptotics. Positive W identifies growing-mode component at linearized late time, not irreversible escape. At equal r=2 and common shift, (W1-W2)/D~-(3/7)(a1-a2) for h=0, zero by rotational symmetry for h=1; this independently measurable signed signal removes the common control displacement. Joint return cannot be inferred from a scalar total energy, or a common pulse width.

## Executed certificate and controls

Local Python/NumPy/SciPy; exact code below, OPENBLAS_NUM_THREADS=1. Four rate sets: r=(2,2) h=0,1; (phi,2^.8) h=.5; seeded random rates (1.22957038,1.30812612) h=.5. No values fitted to arithmetic or laboratory data. 16 independent linear BVPs and 48 full joint nonlinear BVPs at L=13,15, three preparation ratios (1,.5),(.5,1),(1,1), amplitudes .025,.0125. Finite Robin tail approximations are not interval enclosures; exact local theorem independent. All assertions passed. Maximum scaled coefficient remainder .0184872967; max |H| 7.96964355e-14; max coupling refinement discrepancy 5.21804822e-13. Matrices:
r=(2,2), h=0: [[3,3.42857142857142],[3.42857142857142,3]], det -2.75510204082.
h=1: all entries 3, det 0.
golden/power control: [[1.44232252528854,1.84857823064947],[1.89552039863567,1.87969798772634]], det -0.792886996233.
random: [[.406832257960157,.717344108114921],[.731234904470601,.577995618462061]], det -0.289399787820.
Numerical determinants in unequal-rate cases are not rigorous nonzero certificates.

24 fixed-tangent-material forward time integrations at A scale .001, L=5 and two tolerances, same three preparation ratios. Max relative indicator discrepancy from limiting first-order coefficient 7.49987522e-7; refinement discrepancy 1.71575521e-9; max |H| 9.68142886e-16. Additional 128 fixed-common-setting forward time integrations: 64 angles including equal channel plus 63 seeded uniform on [.12,pi/2-.12]; fixed total squared amplitude 1e-6, choose common shift from balanced first-order prediction (not exact fitted g). At h=0, max absolute indicator coefficient error 8.08986727e-6, median |W1-W2|/eps²=.267835078967, max .439908329, balanced difference 5.72394357e-11; max |H| 9.82146624e-16. At h=1 max coefficient error 7.31791676e-6, median difference 2.24244358e-10, max 1.01578162e-9; max |H| 1.09065040e-15. The common setting is a leading-order approximation and not a claim of exact return in those finite forward runs. Total final executed certificate 216 solves (16+48+24+128), all assertions passed. Earlier run before ensemble extension passed too; no failed assertion or CI replay.

Physical test: three reciprocal mechanical coordinates with negative quadratic stiffness near the same saddle and positive quartic stabilization. Measure independent small-signal rates, quartic and cross stiffness, prepare zero velocities and energy-balanced turning point. At fixed total transverse amplitude scan angle; measure both signed return components at independently chosen finite window; compare to weighted reciprocity and preparation-angle law. Compare nearly symmetric and explicitly symmetry-broken transverse potential. Finite observation, noise, damping, asymmetry and imperfect energy balance can spoil the late return. No lab realization, no proof that material coefficients arise without tuning; no prime spectrum. This result distinguishes symmetry-protected correlated return from generic two-channel cancellation, but does not falsify all candidate RH physical laws.

## Reproduction (executed in sandbox)
~~~python
import numpy as np
from scipy.integrate import solve_bvp, solve_ivp, simpson
from math import sqrt

def S(t): return 1/np.cosh(t)
def coeff(r,h,L=13,tol=1e-10):
    r=np.array(r); g=r*(r+1)/2
    t=np.linspace(0,L,401); z=np.zeros((2,len(t)))
    us=[]
    for j in range(2):
        def f(t,z): return np.vstack((z[1],(1-6*S(t)**2)*z[0]-g[j]*sqrt(2)*S(t)**(1+2*r[j])))
        sol=solve_bvp(f,lambda a,b:[a[1],b[1]+b[0]],t,z,tol=tol,max_nodes=20000); assert sol.success
        us.append(sol)
    t=np.linspace(0,L,10001); X=sqrt(2)*S(t); Y=S(t)[None,:]**r[:,None]; U=np.array([u.sol(t)[0] for u in us]); D=simpson(X**2*Y**2,x=t)
    C=np.array([[-simpson(Y[i]**2*(2*g[i]*X*U[j]+(1 if i==j else h)*Y[j]**2),x=t)/D[i] for j in range(2)] for i in range(2)])
    assert abs(D[0]*C[0,1]-D[1]*C[1,0])<1e-8
    return C,D

def branch(r,h,A,L=13,tol=1e-9):
    r=np.array(r); A=np.array(A); a=A*A; g0=r*(r+1)/2
    t=np.linspace(0,L,401); X=sqrt(2)*S(t); Y=S(t)[None,:]**r[:,None]
    def f(t,z,g):
        x,p,w,v,b,c=z; return np.array([p,x*(1-x*x-g[0]*a[0]*w*w-g[1]*a[1]*b*b),v,w*(r[0]**2-a[0]*w*w-g[0]*x*x-h*a[1]*b*b),c,b*(r[1]**2-a[1]*b*b-g[1]*x*x-h*a[0]*w*w)])
    def bc(z,q,g): return [z[1],z[3],z[5],z[2]-1,z[4]-1,q[1]+q[0],q[3]+r[0]*q[2],q[5]+r[1]*q[4]]
    sol=solve_bvp(f,bc,t,np.array([X,-X*np.tanh(t),Y[0],-r[0]*Y[0]*np.tanh(t),Y[1],-r[1]*Y[1]*np.tanh(t)]),p=g0,tol=tol,max_nodes=20000); assert sol.success,sol.message
    t=np.linspace(0,L,2001); x,p,w,v,b,c=sol.sol(t); y=A[0]*w; q=A[0]*v; z=A[1]*b; k=A[1]*c; g=sol.p
    H=(p*p+q*q+k*k-x*x-r[0]**2*y*y-r[1]**2*z*z)/2+(x**4+y**4+z**4)/4+(g[0]*x*x*y*y+g[1]*x*x*z*z+h*y*y*z*z)/2
    return g,max(abs(H))

def shoot(r,h,A,L,tol,shift=0):
    r=np.array(r); A=np.array(A); a=A*A; g=r*(r+1)/2+shift
    B=-2+2*g@a; K=a@a-2*(r*r)@a+2*h*a[0]*a[1]; x0=np.sqrt((-B+np.sqrt(B*B-4*K))/2)
    def f(t,z):
        x,p,y,q,b,c=z; return [p,x*(1-x*x-g[0]*y*y-g[1]*b*b),q,y*(r[0]**2-y*y-g[0]*x*x-h*b*b),c,b*(r[1]**2-b*b-g[1]*x*x-h*y*y)]
    sol=solve_ivp(f,[0,L],[x0,0,A[0],0,A[1],0],method='DOP853',rtol=tol,atol=tol*1e-3,max_step=.04); assert sol.success
    x,p,y,q,z,k=sol.y; H=(p*p+q*q+k*k-x*x-r[0]**2*y*y-r[1]**2*z*z)/2+(x**4+y**4+z**4)/4+(g[0]*x*x*y*y+g[1]*x*x*z*z+h*y*y*z*z)/2
    W=S(L)**r*(np.array([q[-1],k[-1]])+r*np.tanh(L)*np.array([y[-1],z[-1]]))/A
    return W,max(abs(H))

if __name__=='__main__':
    rng=np.random.default_rng(681205); phi=(1+sqrt(5))/2
    cases=[([2.,2.],0.),([2.,2.],1.),([phi,2**.8],.5),(rng.uniform(1.2,2.2,2),.5)]
    rows=[]; shots=[]
    for r,h in cases:
        C,D=coeff(r,h); C2,D2=coeff(r,h,15,3e-11); assert np.max(abs(C-C2))<1e-7
        if r[0]==r[1]==2: assert np.max(abs(C2-np.array([[3,3+(1-h)*3/7],[3+(1-h)*3/7,3]])))<1e-7
        print('C',r,h,C2.tolist(),'det',np.linalg.det(C2))
        g0=np.array(r)*(np.array(r)+1)/2
        for ratio in [np.array([1.,.5]),np.array([.5,1.]),np.array([1.,1.])]:
            errors=[]
            for eps in [.025,.0125]:
                A=eps*ratio; a=A*A; pred=C2@a; g,H=branch(r,h,A); gg,HH=branch(r,h,A,15,2e-10); err=np.max(abs((gg-g0-pred)/eps**2)); errors.append(err)
                assert err<.04 and max(H,HH)<1e-8 and np.max(abs(g-gg))<1e-8
                rows.append((err,HH,np.max(abs(g-gg))))
            assert errors[1]<errors[0]+1e-7
            eps=.001; A=eps*ratio; expected=D2*(C2@(A*A)); w,H=shoot(r,h,A,5,1e-11); w2,H2=shoot(r,h,A,5,1e-13)
            e=np.max(abs(w2-expected)/abs(expected)); ref=np.max(abs(w-w2)/abs(expected)); assert e<.01 and ref<1e-4 and H2<1e-9
            shots.append((e,ref,H2)); print('fixed',ratio.tolist(),(w2/eps**2).tolist(),(expected/eps**2).tolist(),e)
    print('summary',len(rows)*2, len(shots)*2, len(cases)*4, np.max(rows,axis=0),np.max(shots,axis=0))
    theta=np.r_[np.pi/4,rng.uniform(.12,np.pi/2-.12,63)]; eps=.001; ratios=[]
    for h in [0.,1.]:
        c=3+(1-h)*3/7; C=np.array([[3,c],[c,3]]); D=16/15; shift=(3+c)*eps**2/2
        rr=[]
        for angle in theta:
            A=eps*np.array([np.cos(angle),np.sin(angle)]); pred=D*(C@(A*A)-shift)/eps**2
            w,H=shoot([2.,2.],h,A,5,1e-13,shift); w=w/eps**2
            assert max(abs(w-pred))<2e-5 and H<1e-9
            rr.append((max(abs(w-pred)),abs(w[0]-w[1]),H))
        rr=np.array(rr); print('ensemble',h,len(rr), 'max error, diff, H',rr.max(axis=0), 'median diff',np.median(rr[:,1]),'balanced diff',rr[0,1]);ratios.append(rr)
    assert np.median(ratios[0][:,1])>.1 and np.max(ratios[1][:,1])<2e-5
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped joint local continuation and equal-rate symmetry contrast. P1 OPEN. No claim of independent verification, new fundamental discovery or broad falsification; no notification warranted. RESUME HERE: do not continue arbitrary tuned homoclinic sweeps. Read updated board, investigate a genuinely native interaction geometry with independently generated branching or scale spectrum, or derive a return-map obstruction for an actual untuned ensemble; avoid confusing selected amplitude rays with a distribution of physical arithmetic modes. Manager can audit the weighted reciprocity, fixed-preparation codimension and exact h=0 vs h=1 contrast from this file.
