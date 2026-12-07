# PCT144 — matched-budget loss relocation and uniform-loss cutoff
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (passive finite-network bound and numerical experiment). Manager handoff: audit this note independently; no user-facing discovery notification requested.

Preflight: read AGENTS.md, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD.md, and actual PCT143 source at c8f179e441e5868a67ea4fae315b7d915278d1ed (also present on working branch). Latest unrelated Cathedral CI PASS 47898059077. PCT143 previously established exact modal linewidth/participation and nonuniversal finite-time slopes. PCT142 pair result and PCT141 interference are inherited hypotheses/controls, not independently rerun in isolation here. Full historical archive search incomplete. This separate RH discovery lane does not replace native Cathedral operators. No schedules, gates, registry, workflows or shared board changed.

Hypothesis: if slow collective decay is a physical universal threshold rather than geometry/bath-dependent trapping, redistribution of a fixed damping budget while preserving the entire stiffness matrix and preparation should not remove it. Test same PCT143 pinned chain, same masses, side springs and backbone stiffness, exactly identical initial side-antisymmetric unit-energy impulses averaged incoherently over all cells. Relocate loss from ends to center, all backbone masses, all side masses, or a uniform small floor plus reduced end damping. Every C has trace 0.6; total damping coefficient matched, not acoustic impedance or microscopic dissipation. Random, power-law frequency transform, regular and engineered exactly equal-pair controls. All quantities nondimensionalized by unit mass/reference time; C has inverse time, K inverse time squared.

Exact result: for q''+Cq'+Kq=0, H=(v^T v+q^T Kq)/2, H'=-v^T C v. If C=epsilon I+D, D positive semidefinite, set q=exp(-epsilon t/2)y. Then y''+D y'+K' y=0 with K'=K-epsilon D/2-epsilon^2 I/4. In tested models K>=0.64 I and D<=0.3 I for floor configurations, so K'>=kappa I, kappa=0.64-0.3 epsilon/2-epsilon^2/4>0. Transformed energy H_y nonincreasing; for q(0)=0, H_y(0)=H(0). Young's inequality with a=epsilon/(2 sqrt(kappa)) gives ||y'-epsilon y/2||^2 <= (1+a)||y'||^2+(1+1/a)epsilon^2||y||^2/4. Combining with K-K'=epsilon D/2+epsilon^2 I/4 yields H(t)/H(0)<=exp(-epsilon t)[1+a+(0.3 epsilon/2+epsilon^2/2)/kappa]. This is a nonmodal energy bound uniform in tested system sizes, valid also for nonorthogonal modes; not simply an assumption that energy is a sum of modal exponentials. Thus any fixed positive uniform floor cuts off algebraic late relaxation, independent of conservative geometry within these assumptions. A fixed positive floor with size-independent bound requires damping budget growing with size; fixed trace limits epsilon<=0.6/(3n), so cannot claim that limit at fixed budget. Noncommuting t and epsilon limits can be seen exactly in equal-side dark control: at epsilon=0, antisymmetric preparation retains all energy; at each positive epsilon it decays to zero. For oscillatory modes PCT143 gives -2 Re(z)=u* C u/(u*u)>=epsilon. No real eigenvalues when max(C)<2 sqrt(lambda_min(K)), by the scalar quadratic obtained by multiplying eigenvector equation by u*. All tested configurations satisfy this.

For backbone-only distributed damping, any exact undamped mode must have zero backbone displacement, and each cell's two side displacements sum to zero by backbone equation. If the side onsite frequencies differ within every cell, their diagonal equations cannot both hold at the same eigenfrequency unless both displacements vanish; hence no exact dark mode. Equal side frequencies yield exact dark modes. For all-side damping an exact dark mode would require both side displacements zero in every cell, and their equations force the backbone displacements to vanish. Thus direct side loss removes all exact dark modes even for equal pairs. These statements do not assign a size-independent gap to the nonuniform cases.

Executed 63 configurations and two independent DOP853 integrations. Random 24/48-cell means at t=100000 for endpoints: 0.17235395/0.42046964; center: 0.20203577/0.43425499; distributed backbone: 0.02333999/0.01179544; side loss: 1.17104187e-23/3.72498181e-14. At epsilon=1e-5, 0.06341147/0.15469866; epsilon=1e-4, 7.83235161e-6/1.91102770e-5; epsilon=1e-3, 6.48165660e-45/1.58744160e-44. Equal-pair control retained 1 with all three backbone-only placements; direct side loss reduces it to 1.25e-49 at t=100000, uniform floor 1e-5 retains 0.36787965. Regular chain with endpoints vs center retains 0.06114447 vs 0.20637188, showing a relocation effect even without random material. Maximum exact linewidth identity discrepancy 8.32862425e-15, eigen residual 5.04821582e-14, condition number 18.5521. Independent integration energy ledger coarse 1.27212164e-7, fine 7.68241026e-10, fine energy 0.7620207311308105 vs spectral 0.7620207316265388. All final assertions (including floor bound at all sampled times) passed in local Python/SciPy container; no independent CI/lab. Near numerical floor small negative rates in some zero-floor cases are roundoff, not instability. Counts strictly below 1e-5 for cases exactly at floor sensitive to numerical tolerance; not used as exact counts.

Laboratory discriminator: keep spring network fixed, move calibrated viscous damping to side masses, compare with equal total damping at ends and uniformly distributed tiny parasitic losses. Observe crossover controlled by epsilon t, not a fixed arithmetic threshold. This falsifies robustness to loss topology in this specified passive finite model, not broader RH-as-physics conjecture. The mechanism is ordinary passive linear dynamics, not a new fundamental law. Limitations: investigator-selected parameters, linear pinned finite lattice, three random seeds per size, one each for other controls, finite observation, no impedance matching, ideal viscous loss, numerical linewidth floor, incomplete archive inspection, no physical arithmetic-observable mapping. No evidence for an asymptotic exponent at zero uniform loss. Next: switch to conservative transport and independently generated nonlinear mode conversion, compare recurrence and mixing versus dissipative cutoff; use dimensionless spectral observables without selecting frequencies for proximity to zeta. Preserve lane and schedules.

## Replay certificate
Extract Python block as pct144.py; OPENBLAS_NUM_THREADS=1 python pct144.py prints full JSON. No zeta values or exponent imposed.

~~~python
import numpy as np
from scipy.linalg import eig, solve, eigvalsh
from scipy.integrate import solve_ivp
import json

def model(n,seed,kind):
    u=np.random.default_rng(seed).random((n,2))
    w=1.05+.4*(u**3 if kind=='power' else u)
    if kind=='regular': w=np.linspace(1.05,1.45,2*n).reshape(n,2)
    if kind=='equal': w=np.repeat(w[:,:1],2,axis=1)
    m=3*n; K=np.diag(np.r_[np.full(n,.8**2),w.ravel()**2])
    def edge(i,j,k):
        K[i,i]+=k; K[j,j]+=k; K[i,j]-=k; K[j,i]-=k
    for i in range(n):
        for j in range(2): edge(i,n+2*i+j,.22)
    for i in range(n-1): edge(i,i+1,.6)
    B=np.zeros((2*m,n))
    for i in range(n): B[m+n+2*i,i]=1; B[m+n+2*i+1,i]=-1
    return K,B

def damping(n,bath):
    m=3*n; C=np.zeros(m)
    if bath=='ends': C[[0,n-1]]=.3
    elif bath=='center': C[[n//2-1,n//2]]=.3
    elif bath=='backbone': C[:n]=.6/n
    elif bath=='side': C[n:]=.6/(2*n)
    else:
        eps=float(bath); C[:]=eps; C[[0,n-1]]+=(.6-m*eps)/2
    assert min(C)>=0 and abs(sum(C)-.6)<1e-12
    return C

def run(n,seed,kind,bath):
    K,B=model(n,seed,kind); C=damping(n,bath); m=len(C)
    A=np.block([[np.zeros((m,m)),np.eye(m)],[-K,-np.diag(C)]])
    z,V=eig(A); W=solve(V,B); sel=z.imag>0; Z=z[sel]; U=V[:m,sel]
    norm=np.sum(abs(U)**2,axis=0); part=np.sum(C[:,None]*abs(U)**2,axis=0)/norm; rate=-2*Z.real
    err=float(max(abs(rate-part))); res=float(np.linalg.norm(A@V-V*z,np.inf)/np.linalg.norm(A,np.inf))
    assert len(Z)==m and 2*np.sqrt(eigvalsh(K)[0])>max(C) and min(rate)>min(C)-1e-10 and err<1e-10 and res<1e-10
    times=[0,100,1000,10000,100000]; E=[]
    for t in times:
        Y=V@(np.exp(z*t)[:,None]*W); assert np.max(abs(Y.imag))<1e-7
        q,v=Y.real[:m],Y.real[m:]; E.append(float((np.sum(q*(K@q))+np.sum(v*v))/(2*n)))
    assert abs(E[0]-1)<1e-10 and max(np.diff(E))<1e-7
    if bath[0].isdigit():
        e=float(bath); kap=.64-.3*e/2-e*e/4; pref=1+e/(2*np.sqrt(kap))+(.3*e/2+e*e/2)/kap
        assert all(v<=pref*np.exp(-e*t)+1e-10 for t,v in zip(times,E))
    if kind=='equal' and bath in ('ends','center','backbone'): assert max(abs(np.array(E)-1))<1e-7
    return dict(n=n,seed=seed,kind=kind,bath=bath,E=E,min_rate=float(min(rate)),median_rate=float(np.median(rate)),slow_count=int(sum(rate<1e-5)),err=err,res=res,cond=float(np.linalg.cond(V)))

def check():
    n=12; K,B=model(n,17,'random'); C=damping(n,'0.0001'); m=len(C); A=np.block([[np.zeros((m,m)),np.eye(m)],[-K,-np.diag(C)]])
    x=B[:,5]; z,V=eig(A); y=(V@(np.exp(300*z)*solve(V,x))).real; q,v=y[:m],y[m:]; pred=(q@K@q+v@v)/2
    def f(t,y): return np.r_[A@y[:-1],np.dot(C,y[m:2*m]**2)]
    out=[]
    for tol in [1e-8,1e-10]:
        sol=solve_ivp(f,[0,300],np.r_[x,0.],rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,300,301)); assert sol.success
        q,v=sol.y[:m],sol.y[m:2*m]; E=(np.sum(q*(K@q),axis=0)+np.sum(v*v,axis=0))/2; out.append([float(E[-1]),float(max(abs(E+sol.y[-1]-1)))])
    assert max(out[0][1],out[1][1],abs(out[1][0]-pred))<1e-5
    return dict(integrations=out,spectral=float(pred))
if __name__=='__main__':
    rows=[run(n,s,k,b) for n,s,k in [(n,s,'random') for n in [24,48] for s in [17,31,73]]+[(24,17,k) for k in ['power','regular','equal']] for b in ['ends','center','backbone','side','0.00001','0.0001','0.001']]
    print(json.dumps(dict(rows=rows,check=check()),indent=2))
~~~

## Executed final-energy measurements
Columns: n, material, seed; energy at t=100000 for ends, center, backbone, side, epsilon=1e-5,1e-4,1e-3 respectively. Rounded.
~~~
24 random 17 0.2131309983,0.2377114483,0.03953223452,1.979222323e-23,0.07841152527,9.682404253e-06,7.987953017e-45
24 random 31 0.1358662659,0.1494339165,0.03044879442,4.096841325e-24,0.04998861471,6.176033724e-06,5.122183314e-45
24 random 73 0.1680645821,0.2189619468,3.89265977e-05,1.124219164e-23,0.06183427623,7.63861684e-06,6.334833462e-45
24 power 17 0.4580864567,0.516745191,0.06158292206,2.115011706e-19,0.1685306744,2.080964896e-05,1.715395799e-44
24 regular 17 0.06114446651,0.206371875,0.00445927814,3.189887876e-26,0.02253489154,2.827452695e-06,2.768018642e-45
24 equal 17 1,1,1,1.251797628e-49,0.36787965,4.540018763e-05,3.720292036e-44
48 random 17 0.4635825729,0.4793556335,0.02029060092,8.173439709e-14,0.1705459105,2.105123157e-05,1.732741212e-44
48 random 31 0.4069829066,0.3838401299,0.01445220224,1.230751082e-14,0.1497406088,1.85021764e-05,1.539976601e-44
48 random 73 0.3908434339,0.4395691941,0.0006435234685,1.770754644e-14,0.1438094588,1.777742314e-05,1.489606978e-44
~~~
