# PS148 — Multi-mode wave action selects continuously tunable noncollinear equilibria
2026-12-08. OPEN P1/G1. Scoped analytic obstruction to universal angle selection in a three-deformation adiabatic cavity; no arithmetic-specific discovery or RH claim. Manager audit request: check excited-mode Green positivity, factor 1/2 relative to PS147 contrast, and strict interior minimum argument. No user notification warranted.

## Continuity
Read AGENTS, PS147 (9abc6e8e6c4ce22e9961bc6179540bb385f314da), SCATTERING.md (9a87e999), BOARD tail (0bf57300, M160), RESEARCH_STATE (91e1c96f excerpt), RESEARCH_LOG (4fccb595 excerpt), RESEARCH_PROTOCOL (ca67d897 excerpt), CONTINUITY_PROTOCOL (61459cfd excerpt), CI summary 74ec34c4 (PASS for older commit 5d38527, not this note). Personal-context search recovered Dec 1 cone, golden tunnel nonunique frequency and signed-interference obstruction, later P-U46 no autonomous preferred angle and PA27 flux-selected geometry; full historical transcripts and archive search incomplete. No other lane, protected workflow, old record, gate or schedule altered. Dedicated folder AGENTS absent. This experiment extends PS147 from a single-mode pair to two separately occupied modes and three deformations, not a re-run of pair sign reversal. It does not claim literature novelty.

## Derivation
Use PS147 metric ds²=ell²(dx²+a² dtheta²), 0<x<2 with Dirichlet ends, periodic theta; a=a0(x)[1+eps sum_j f_j(x)cos(theta+q_j)], three ordered disjoint nonnegative supports. Time unit ell/c, frequency unit c/ell, action unit E0 ell/c. Here a0<=R=.3 (chosen test aspect ratio, not a universal constant). For unperturbed radial modes n=1,2 solve -(a0 v_n')'=lambda_n a0 v_n, normalize 2pi int a0 v_n²=1. In all tested backgrounds lambda_2<1/R², so the first two modes are simple, separated from the angular sector by the quadratic-form bound 1/R². For each n the m=1 radial Green operator -(a0 d/dx)'+1/a0-lambda_n a0 is strictly positive, including for excited radial mode n=2 (no ground-state positivity premise for v_2 needed). Define left/right homogeneous solutions Y_L,Y_R with Dirichlet endpoint and inward slope 1. W=a0(Y_L'Y_R-Y_L Y_R') constant positive. For ordered disjoint bumps the Green kernel factors Y_L(x)Y_R(y)/W, x<y. Define L_ni=int a0 f_i(v_n'Y_L'-lambda_n v_n Y_L), R_nj similarly with Y_R. First-order perturbation source in harmonic 1 is -a0 f_j'v_n'. First-order eigenvalue shift zero; second-order direct mixed terms vanish by disjoint supports. The second-order cross term in lambda_n is -2pi eps² L_ni R_nj cos(q_j-q_i)/W. Taking square root gives
 C_nij=pi L_ni R_nj/(sqrt(lambda_n) W)
 omega_n(q)=const_n(eps)-eps² sum_{i<j} C_nij cos(q_j-q_i)+O(eps^4).
The simultaneous pi angular shift changes eps to -eps and makes odd powers vanish. Simple isolated eigenvalues and compact phase torus give uniform small-eps remainder. This is PS147 coefficient generalized to multiple modes, with contrast omega(pi)-omega(0)=2eps² C for a single pair.

Under adiabatic conserved actions J1,J2>=0 and no additional rotor potential, slow Hamiltonian is sum P_j²/(2I_j)+sum J_n omega_n(q). Its leading angle-dependent energy divided by J1 eps² (J1>0) is
 U=-A cos q2-B cos(q3-q2)-D cos q3,
 where q1=0 by common rotation and (A,B,D)=C1+r C2, r=J2/J1. Eliminate q2 exactly: q2=arg(A+B exp(i q3)); U_min(x)=-D x-sqrt(A²+B²+2ABx), x=cos q3 in [-1,1]. For ABD<0 and nonzero A,B,D, an interior critical point is
 x_*=[(AB/D)²-A²-B²]/(2AB).
 If |x_*|<1, the second derivative is (AB)²/(A²+B²+2ABx)^(3/2)>0, hence a strict global minimum in x and two reflected noncollinear configurations on the reduced torus. Otherwise compare endpoints; if a coefficient vanishes, use the original formula. Strict interior optimum varies smoothly with action ratio away from boundaries and singularities. A strictly positive leading energy advantage over the four collinear states persists for sufficiently small nonzero eps by uniform remainder; exact equilibrium angles converge to leading minima. This is an equilibrium statement in the averaged adiabatic model, not a claim of capture or full wave-action conservation at finite rotor speed. Conservative dynamics have no generic attracting equilibria. No zeta amplitudes, zeros, golden ratio or prime coordinates used.

## Executed experiment
Python NumPy/SciPy local sandbox, OPENBLAS_NUM_THREADS=1. Three backgrounds flat R, exp R exp(-x/2), power R/(1+x/2). Smooth bumps cos^4(pi(x-center)/.2) on radius .1, zero outside. 48-point Gauss quadrature; shooting of exp/power eigenmodes and Green functions, analytic sine/sinh flat check. Radial lambda pairs: flat (2.4674011002723395,9.869604401089358), exp (2.5299011002596523,9.932104401064016), power (2.554528336157832,9.961439085259352). Wronskians checked at 15 locations per mode, rel <1e-8. 84 ordered grid triples per background (centers .2 to 1.8 step .2), 64 seeded random disjoint triples (same controls across backgrounds), eight action ratios 0,.125,.25,.5,1,2,4,8; 3552 predicted equilibria. Counts of profiles with any |x|<.999 / responsive (range x>.2) / >=2 interior |x|<.98 separated by >.15:
 flat grid 34/33/6; flat random 17/17/6; exp grid 9/9/5; exp random 4/4/2; power grid 15/15/6; power random 6/6/4. Not probability estimates for physical systems. Selected first flat grid case satisfying last criterion for independent full spatial discretization, explicitly post-selection not blind validation.

Centers (.2,1,1.6), C1=(-.000375579060,-.000358867579,.0000717569176); C2=(.00160492,-.00320635,.00086152). At r=.5: x=.7485120290048259, q2=-2.2459465841615187, q3=.7249809885385131 rad, leading collinear energy gap 5.192969121632987e-6. At r=1: x=-.8935340032446069, q2=-.34783398383938513, q3=2.6759517878028536 rad, gap 1.0294738283659136e-6. Thus fixed geometry, different conserved action preparation, different noncollinear equilibrium, no universal golden or incommensurate angle. Angles not proven irrational.

Independent full 2D finite-difference generalized eigenvalue solves, 30 calls each returning first two frequencies, compare weighted frequency contrasts relative to all aligned. At each resolution test predicted phase, two .3 rad single-angle offsets, and four collinear states for each action ratio. Max contrast error normalized by maximum predicted contrast 1.503%; not relative to much smaller collinear gap. At (100 radial intervals,24 angular,eps=.08) measured normalized energy advantage over best collinear 2.944220284240018e-6 and 2.665655508826692e-6 for ratios .5,1. At (200,32,.04) 3.8040881555900796e-6 and 2.0923328347688397e-6, respectively. Both .3 rad offsets increased energy at each case. These finite-grid gap values are not quantitatively converged; exact leading gap from continuum formula, not FD. All final assertions passed. Initial run failed due abs(list) in reporting error; fixed to np.abs(pred), reran full experiment. No fitted constants; aspect, shapes, grids, action ratios, seed investigator-selected. No dynamics, no certified finite-eps equilibrium location, no lab, CI for this note or independent audit.

## Executable reproduction (same algorithm as successful local run)
~~~python
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from itertools import combinations
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
pi=np.pi; R=.3
nodes,weights=roots_legendre(48)
def continuum(kind,n):
    if kind=='flat':
        a=lambda x:R+0*np.asarray(x); lam=(n*pi/2)**2; k=np.sqrt(1/R**2-lam); N=np.sqrt(2*pi*R)
        v=lambda x:np.array([np.sin(n*pi*x/2),n*pi/2*np.cos(n*pi*x/2)])/N
        L=lambda x:np.array([np.sinh(k*x)/k,np.cosh(k*x)])
        Y=lambda x:np.array([np.sinh(k*(2-x))/k,-np.cosh(k*(2-x))])
    else:
        if kind=='exp': a=lambda x:R*np.exp(-np.asarray(x)/2); b=lambda x:-.5
        elif kind=='power': a=lambda x:R/(1+np.asarray(x)/2); b=lambda x:-1/(2+x)
        def sol(l,m,rev=False):
            s=solve_ivp(lambda x,z:[z[1],-b(x)*z[1]+(m*m/a(x)**2-l)*z[0]], [2,0] if rev else [0,2],[0,-1 if rev else 1],rtol=2e-11,atol=2e-13,dense_output=True,max_step=.025)
            assert s.success;return s.sol
        base=(n*pi/2)**2;lam=brentq(lambda l:sol(l,0)(2)[0],base-.5,base+.8)
        v0=sol(lam,0);x=1+nodes;N=np.sqrt(2*pi*np.sum(weights*a(x)*v0(x)[0]**2));v=lambda x:v0(x)/N
        L=sol(lam,1);Y=sol(lam,1,True)
    assert lam<1/R**2
    def W(x):return a(x)*(L(x)[1]*Y(x)[0]-L(x)[0]*Y(x)[1])
    w=W(1.);assert w>0 and max(abs(W(x)/w-1) for x in np.linspace(0,2,15))<1e-8
    def coeff(cens,width=.10):
        A=[];B=[]
        for c in cens:
            x=c+width*nodes;f=np.cos(pi*nodes/2)**4;u,du=v(x)
            for Z,out in [(L,A),(Y,B)]:
                z,dz=Z(x);out.append(width*np.sum(weights*a(x)*f*(du*dz-lam*u*z)))
        return pi/(np.sqrt(lam)*w)*np.array([A[i]*B[j] for i,j in [(0,1),(1,2),(0,2)]])
    return coeff,lam,a
def optimum(C):
    A,B,D=C;cand=[-1.,1.]
    if D!=0 and A*B*D<0:
        x=((A*B/D)**2-A*A-B*B)/(2*A*B)
        if abs(x)<1:cand.append(x)
    def E(x):return -D*x-np.sqrt(max(0.,A*A+B*B+2*A*B*x))
    x=min(cand,key=E);q3=np.arccos(x);q2=np.angle(A+B*np.exp(1j*q3));return x,q2,q3,E(x)
ratios=np.array([0,.125,.25,.5,1,2,4,8])
rng=np.random.default_rng(148)
profiles=list(combinations(np.arange(.2,1.81,.2),3));random=[]
while len(random)<64:
    p=np.sort(rng.uniform(.12,1.88,3))
    if min(np.diff(p))>.21:random.append(tuple(p))
chosen=None
for kind in ['flat','exp','power']:
    f1,l1,a=continuum(kind,1);f2,l2,_=continuum(kind,2)
    for label,ps in [('grid',profiles),('random',random)]:
        interior=0;responsive=0;records=[]
        for p in ps:
            c1=f1(p);c2=f2(p);xs=np.array([optimum(c1+r*c2)[0] for r in ratios]);interior+=np.any(abs(xs)<.999)
            responsive+=np.any(abs(xs)<.999) and np.ptp(xs)>.2
            ix=np.where(abs(xs)<.98)[0]
            if len(ix)>=2 and np.ptp(xs[ix])>.15:records.append((p,xs,c1,c2))
        print(kind,label,len(ps),interior,responsive,len(records))
        if kind=='flat' and label=='grid' and records:chosen=records[0];print('chosen',chosen)
assert chosen is not None
p,xs,c1,c2=chosen
for r in [.5,1.]:
    print(r,optimum(c1+r*c2),min([-np.dot(c1+r*c2,[s,t,s*t]) for s in [-1,1] for t in [-1,1]])-optimum(c1+r*c2)[3])
def fd(p,q,n,nt,e):
    x=np.linspace(0,2,n+1);th=np.arange(nt)*2*pi/nt;dx=2/n;dt=2*pi/nt;vol=dx*dt
    f=np.array([np.where(abs(x-c)<=.1,np.cos(pi*(x-c)/.2)**4,0) for c in p]);a=R*(1+e*np.sum(f[:,:,None]*np.cos(th[None,None,:]+np.array(q)[:,None,None]),axis=0))
    idx=np.arange((n+1)*nt).reshape(n+1,nt);ii=idx[1:-1].ravel();l=np.r_[idx[:-1].ravel(),idx.ravel()];rr=np.r_[idx[1:].ravel(),np.roll(idx,-1,axis=1).ravel()]
    A=(a[1:]+a[:-1])/2;B=(a+np.roll(a,-1,axis=1))/2;w=np.r_[(vol/dx**2*A).ravel(),(vol/dt**2/B).ravel()]
    K=coo_matrix((np.r_[w,w,-w,-w],(np.r_[l,rr,l,rr],np.r_[l,rr,rr,l])),shape=(idx.size,idx.size)).tocsr()[ii][:,ii];M=(vol*a).ravel()[ii];D=diags(1/np.sqrt(M));ev=eigsh(D@K@D,k=2,sigma=0,which='LM',v0=np.ones(len(M)),return_eigenvectors=False,tol=1e-12);return np.sqrt(np.sort(ev))
maxerr=0;count=0
for n,nt,e in [(100,24,.08),(200,32,.04)]:
    base=fd(p,[0,0,0],n,nt,e);count+=1
    for r in [.5,1.]:
        C=c1+r*c2;_,q2,q3,emin=optimum(C);q=np.array([0,q2,q3])
        qs=[q,q+[0,.3,0],q+[0,0,.3]]+[np.array([0,a,b]) for a in [0,pi] for b in [0,pi]]
        got=[];pred=[]
        for z in qs:
            w=fd(p,z,n,nt,e);count+=1;got.append(np.dot([1,r],w-base)/e**2);pred.append(-np.dot(C,[np.cos(z[1]),np.cos(z[2]-z[1]),np.cos(z[2])])+sum(C))
        er=np.max(abs(np.array(got)-pred))/np.max(np.abs(pred));maxerr=max(maxerr,er)
        print(n,nt,e,r,er,min(got[3:])-got[0],min(pred[3:])-pred[0],np.array(got[1:3])-got[0]);assert er<.12;assert min(got[3:])>got[0];assert min(got[1:3])>got[0]
print(count,maxerr)
~~~

## Discriminator and resume
Calibrate frozen mode frequencies for a fixed three-deformation cavity, prepare independently measured modal actions at ratios .5 and 1, measure quasistatic torque zero and Hessian or scan weighted frequency energy versus two phases. In physical units energies are E0 J1 eps² times U; expected phases differ by ~1.95 rad in q3. Account for mechanical torsional potentials, damping, preparation and action exchange. No equilibrium attraction predicted by conservative equations. Generic power-law/random controls show same mechanism. No inference to logarithmic spectrum or critical line. RESUME HERE: test whether action ratios could themselves be selected dynamically by near-resonant mode exchange (not impose r); derive from moving-metric field Hamiltonian including mode conversion, measure dependence on conserved energy and total angular momentum, compare off-resonant control. If action selection is preparation-dependent, retire this family as universal arithmetic selector, without ruling out broader RH-as-physics.
