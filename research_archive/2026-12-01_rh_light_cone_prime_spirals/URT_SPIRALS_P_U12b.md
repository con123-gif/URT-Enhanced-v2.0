# P-U12b — independent rectangular extension and symmetry control, 2026-12-02 UTC
URT Spiral Structure lane, P1 OPEN. Read AGENTS.md, CONTINUITY_PROTOCOL, BOARD through P-M13, U11, and recovered conversation. A concurrently published U12 radial report was discovered when creation of that filename was rejected (existing blob fd7c476c676b874628e5cba7b81c0e3864d12ab2). Read its derivation and receipt; the shared Hamiltonian, positive log generator and Milne separation are independent corroboration, NOT new discoveries relative to U12. Preserve that report unchanged. This separate note records the nonradial rectangular calculation, additional small-field argument, and novel-to-this-lane centered-versus-anchored symmetry control. No old gates, schedules or workflows changed. Earlier complete transcripts and Cathedral-specific unrelated ledgers not retrieved. Literature context: https://doi.org/10.1103/PhysRevD.110.025007; no claim of literature novelty.

## Physical hypothesis and exact finite model
Does genuine reciprocal moving-wall conversion select universal spectral ratios, or do geometry and the way the walls expand control the frequencies? Scalar massless wave, anchored rectangle 0<x<R, 0<y<hR, Dirichlet boundary; one collective wall scale with mass M and speed V. c=R0=1 in computations. Generalized wall inertia is a model, not relativistic material dynamics. Field R^(-1) sum q_j f_j(x/R,y/R) with real orthonormal reference modes. Define D_ij=<f_i,(1+z·grad)f_j>, C_ij=<(1+z·grad)f_i,(1+z·grad)f_j>, B=C-D^T D, K=c^2 diag(lambda_j). D skew (Dirichlet integration by parts), B positive semidefinite (projection residual). D,C,B dimensionless, K speed squared. The finite action gives
L=M V^2/2+dotq^2/2-(V/R)dotq^TDq+(V/R)^2 q^TCq/2-q^TKq/(2R^2).
p=dotq-(V/R)Dq, P=(M+q^TBq/R^2)V-p^TDq/R.
H=(p^Tp+q^TKq/R^2)/2+(P+p^TDq/R)^2/[2(M+q^TBq/R^2)].
Positive autonomous H conserved. In tau=ln R, u=q/sqrt R, w=p sqrt R:
V=(P+w^TDu/R)/(M+u^TBu/R),
u'=Du+w/V-u/2, w'=Dw-Ku/V+w/2+VBu,
P'=(w^TDu-Vu^TBu+u^TKu/V)/R.
At fixed V the generator A=JG has G=[[K/V-VB,-D-I/2],[D-I/2,I/V]], Schur complement K/V-V(C+I/4). On anchored rectangle ||(1+z·grad)f||^2=||z·grad f||^2-||f||^2 <=(1+h^2)<f,Kf>/c^2-||f||^2. Consequently G>0 when corner speed V sqrt(1+h^2)<c, and A similar to real skew matrix. On a centered rectangle the same proof uses max |z|^2=(1+h^2)/4. All fixed-V finite normal exponents nonzero imaginary. This extends the radial U12 bound to nonsymmetric domains. No zeta or golden inputs.

Small-field reciprocal asymptotic (finite truncation, sufficient not necessary): on compact positive subluminal speed interval containing V0, let X=(u,w), E=X^TG(V)X. Uniform norm equivalence and bounded A, G' hold. Differentiating V's algebraic formula and using X'=A(V)X, P'=O(exp(-tau)||X||^2), denominator >=M, yields |V'|<=C exp(-tau)||X||^2 as long as V in interval; hence |E'|<=C exp(-tau) E^2. Integration of the reciprocal inequality bounds E<=2 E(0) for sufficiently small E(0); the integrated speed change is then O(E(0)), smaller than distance to interval boundary. Continuation closes bootstrap globally in tau. V has positive limit and |V-V_inf|=O(exp(-tau)). In interaction picture exp(-A_inf tau)X the perturbation is integrable, so coordinates converge and fundamental matrix limit invertible by the same bound for inverse. H conservation gives V_inf=sqrt(2H/M), and local spectral-quadrature envelope R^-1/2. Constants depend on truncation; no uniform nonlinear PDE convergence theorem. Simulations do not assume this smallness condition.

Fixed-speed exact continuum corroboration: for R=Vt, Milne metric -ds^2+s^2 g_H2, t=s cosh chi, r=s sinh chi, field=s^-1/2 v(ln s,z), v''+(-Delta_H2-1/4)v=0 on fixed bounded hyperbolic domain. Dirichlet lambda>1/4 by upper half-plane Hardy inequality (strict for nonzero compact-domain eigenfunction). Hence frequencies sqrt(lambda-1/4), geometry-dependent; 2D Weyl frequency scaling sqrt(rank), not log(rank). This is shared with U12, not a new physical law. For centered square, fourfold rotations/reflections commute with dilation operator and K. Static (1,2)/(2,1) pair transforms as 2D irrep of D4, so the corresponding branches in the centered square retain multiplicity two (unless other branches cross, in which case multiplicity can be higher). Anchored square has only coordinate exchange symmetry for the chosen expansion origin, which has 1D irreps, so no enforced pairing. Physically distinguish fixed corner from fixed center, not mere relabeling of coordinates. Constant-speed comparison uses same side-length growth rate, not same wall kinetic energy. Observable: splitting in dimensionless log-frequency at measured growth speed, independently varying wall motion symmetry. This is a testable model-specific prediction.

## Executed local numerical receipt
20 fixed-speed spectra with n=3,5,8,12 per axis, square V=.15,.35,.55; h=.8,1.3 at V=.35. 10 reciprocal runs including 3 synthetic randomized K controls (not local PDE, only positive Hamiltonian), 1 numerical refinement, changed aspect and speed; 6 centered/anchored symmetry-control spectra. U11 already used generic power-law controls a=.5,1.5, not repeated. No fitted inputs or arithmetic targets. Local Python NumPy/SciPy exit zero; no CI or laboratory claim.

Fixed V=.35, anchored square lowest triplets n=3: (11.96359390,18.95268987,19.14186376); n=5 (11.93918229,18.77565608,18.97979405); n=8 (11.93357434,18.74585292,18.95272968); n=12 (11.93221548,18.73962578,18.94707280). At n=12 first frequency square V=.15,.55: 29.30481731,6.77876023; h=.8,1.3 at V=.35:13.67927120,10.41265630. No certified truncation bound.
Centered vs anchored square V=.35, n=5,8,12 splitting between second and third:
anchored .2041379687,.2068767635,.2074470153;
centered 4.97e-14,1.07e-14,5.68e-14 (roundoff).
Centered n=12 first four 12.54772776,19.82112676,19.82112676,25.02151350. This measures the symmetry effect independent of phase-envelope fitting.

Reciprocal square n=8 V0=.30: H-predicted V_inf=.32432382489945133, late V=.3243236468549919; four leading coupled frequencies 12.99906032,20.44239799,20.62965885,25.93295107, measured phase slopes 12.99908130,20.44243130,20.62969144,25.93299220. Uncoupled predictions 13.68978230,21.65410697,21.65410697,27.39325752. Coupled local quadrature envelope slopes -.50000009,-.49999970,-.50000001,-.50000098. n=5 first four 13.00368005,20.46759834,20.65289787,25.98846968; n=3 first four 13.02447235,20.62115195,20.79533327,26.34069925. n=5 h=.8 first four 14.59334491,21.44515968,24.59125379,29.14888155; h=1.3 11.56816574,16.74935844,19.70726153,22.96797154. V0=.45 first triplet 8.47756705,13.25901276,13.56442708. Random K first frequencies 12.38780712,11.92887830,14.02337869; same half envelopes. Max reported envelope deviation 1.11e-6. n=3 solver refinement max phase slope change 4.132e-10, envelope slope change 7.332e-11. Max energy drift across 10 runs 3.914e-11 (refined n=3 3.974e-13). Quadrature slopes are left-eigenvector projections, not pointwise instantaneous absolute values of a beating superposition. Finite time positive-speed trajectories only.

URT sampled inverse radial factor e/pi arises by choosing log step 2 ln(pi/e); phase increments 2 Omega ln(pi/e) vary with the above independently changed modes. Neither golden phase nor prime/zero frequencies selected. Half envelope is not diagnostic of arithmetic, even with mode conversion.

## Executed reproduction
The following combines the two executed scripts with the anchor parameter factored out (for the symmetry control, original second script used identical matrix formulas inline). Run OPENBLAS_NUM_THREADS=1 python file.py.
~~~python
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals

def matrices(n,h=1.,anchor=0.):
    x,w=roots_legendre(max(80,8*n));x=(x+1)/2;w=w/2
    m=np.arange(1,n+1);F=np.sqrt(2)*np.sin(np.pi*x[:,None]*m)
    dF=.5*F+np.sqrt(2)*(x[:,None]-anchor)*np.pi*m*np.cos(np.pi*x[:,None]*m)
    D1=F.T@(w[:,None]*dF);assert np.max(abs(D1+D1.T))<1e-11;D1=(D1-D1.T)/2
    C1=dF.T@(w[:,None]*dF);I=np.eye(n)
    D=np.kron(D1,I)+np.kron(I,D1)
    C=np.kron(C1,I)+np.kron(I,C1)+np.kron(D1.T,D1)+np.kron(D1,D1.T)
    L=C-D.T@D;L=(L+L.T)/2
    assert np.linalg.eigvalsh(L)[0]>-1e-9
    K=(np.pi**2*(m[:,None]**2+(m[None,:]/h)**2)).ravel()
    return D,C,L,K

def spectrum(D,C,L,K,V):
    I=np.eye(len(K));G=np.block([[np.diag(K)/V-V*L,-D-.5*I],[D-.5*I,I/V]])
    assert np.linalg.eigvalsh(G)[0]>0
    A=np.block([[D-.5*I,I/V],[-np.diag(K)/V+V*L,D+.5*I]])
    e=eigvals(A);assert max(abs(e.real))<1e-8
    return np.sort(e.imag[e.imag>0]),A

def run(n,h=1.,v0=.3,seed=1,tol=1e-9,random=False):
    D,C,L,K=matrices(n,h);N=len(K);rng=np.random.default_rng(seed)
    if random: K=K*rng.uniform(.8,1.2,N)
    u=np.zeros(N);w=np.zeros(N);u[0]=.18;u[1]=.08;u[n]=.10;w[0]=.2;w[1]=-.13;w[n]=.11
    M=100.;P=(M+u@L@u)*v0-w@D@u
    E0=(w@w+np.dot(K,u*u))/2+(M+u@L@u)*v0*v0/2;vf=np.sqrt(2*E0/M)
    assert vf*np.sqrt(1+h*h)<1
    om,A=spectrum(D,C,L,K,vf)
    def quantities(t,z):
        P=z[0];u=z[1:N+1];w=z[N+1:];R=np.exp(t);l=u@L@u;d=w@D@u;k=np.dot(K,u*u);V=(P+d/R)/(M+l/R)
        return V,l,d,k,R,u,w
    def rhs(t,z):
        V,l,d,k,R,u,w=quantities(t,z)
        return np.r_[(d-V*l+k/V)/R,D@u+w/V-u/2,D@w-K*u/V+w/2+V*(L@u)]
    ts=np.linspace(0,12,6001);s=solve_ivp(rhs,(0,12),np.r_[P,u,w],t_eval=ts,method='DOP853',rtol=tol,atol=tol*.01);assert s.success
    E=[];Vs=[];U=[]
    for t,z in zip(ts,s.y.T):
        V,l,d,k,R,u,w=quantities(t,z);E.append((M+l/R)*V*V/2+(w@w+k)/(2*R));Vs.append(V);U.append(u@u)
    err=max(abs(np.array(E)/E0-1));assert err<2e-6
    ev,vec=np.linalg.eig(A);coef=np.linalg.solve(vec,s.y[1:]);i=np.where(ev.imag>0)[0];i=i[np.argsort(ev.imag[i])];mask=ts>=10
    slopes=[];decays=[];amps=[]
    for j in i:
        a=coef[j];amps.append(np.mean(abs(a[mask])))
        slopes.append(np.polyfit(ts[mask],np.unwrap(np.angle(a))[mask],1)[0]);decays.append(np.polyfit(ts[mask],np.log(abs(a[mask]))-.5*ts[mask],1)[0])
    ids=np.argsort(amps)[-4:];ids=ids[np.argsort(om[ids])]
    print('run',n,h,v0,seed,random,'Vinf',vf,'Vlast',Vs[-1],'energy err',err,'nfev',s.nfev,flush=True)
    print('  modes',ids,'omega',om[ids],'measured',np.array(slopes)[ids],'local decay',np.array(decays)[ids],flush=True)
    print('  low exact',om[:5],'uncoupled',np.sort(np.sqrt(K/vf**2-.25))[:5],flush=True)
    return vf,om,np.array(slopes)[ids],np.array(decays)[ids],err

if __name__=='__main__':
    for h,V in [(1,.15),(1,.35),(1,.55),(.8,.35),(1.3,.35)]:
        for n in [3,5,8,12]:
            D,C,L,K=matrices(n,h);om,_=spectrum(D,C,L,K,V);print('spec',h,V,n,np.round(om[:6],8),flush=True)
    a=run(3);b=run(3,tol=1e-11);print('refinement',max(abs(a[2]-b[2])),max(abs(a[3]-b[3])))
    for n in [5,8]:run(n)
    run(5,h=.8);run(5,h=1.3);run(5,v0=.45)
    for seed in [2,3,4]:run(5,seed=seed,random=True)
    for anchor in [0,.5]:
        for n in [5,8,12]:
            o,_=spectrum(*matrices(n,anchor=anchor),.35);print(anchor,n,o[:4],o[2]-o[1])
~~~

## Manager handoff / RESUME HERE
Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model identities, small-field sufficient condition, and symmetry-specific fixed-speed prediction; independent audit pending. No fundamental physical discovery, no notification. Radial U12 already established the generic dilation-line mechanism, so count this only as rectangular corroboration and symmetry extension. Retire simple bounded homothetic Dirichlet cavity as a prime-log spectral generator, not a general no-go. Next action: follow U12's next experiment after checking live notes to avoid duplicate; alternatively mobile wave junctions with dynamically generated scale ratios and reciprocal force, distinct from manager's fixed regular tree and fixed elastic-port lane. No imposed prime/golden ladder. No edits to others' files.
