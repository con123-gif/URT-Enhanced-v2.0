# PS54 — 2026-12-04 — exact nonlinear two-channel surface states and nonzero band-edge energy

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact relative equilibria and asymptotic energy formula; dynamical stability OPEN. P1/G1 OPEN. Manager audit requested. Preflight read AGENTS.md, continuity protocol, BOARD.md (M60 latest tail), SCATTERING.md tail, PS53 on current branch (source bf1d4d29e268239a691d3d6b3bb88273af59fe0c). PS53's suggested bound-mode test is the wave-action transfer continuation, distinct from M60 inverse-square spectra. Full historical discussions and unrelated Cathedral queues/CI not recovered. Existing files, schedules and gates untouched. Literature context: nonlinear surface states and thresholds are known, e.g. https://doi.org/10.1103/PhysRevB.73.014204 and https://doi.org/10.1364/OL.32.002668; no claim of literature novelty.

## Exact model and edge law
Use the positive autonomous PS53 Hamiltonian on two semi-infinite free-end chains with positive constant onsite squared frequencies w_j^2, positive bonds k_j,l, exactly constant k_j beyond M bonds. Local coordinate q with positive Omega and potential Omega^2 |q+g conj(a)b/Omega^2|^2/2, a=u_1(0), b=u_2(0); other terms ordinary unit-mass chain energy. Same dimensionless units as PS53. No arithmetic inputs or driving. Seek relative equilibrium u_j(l,t)=A_j s_j(l) exp(i omega_j t), q=Q exp(i delta t), delta=omega_2-omega_1, real A_j>0, s_j(0)=1, Q real. Restrict 0<omega_j<w_j and 0<|delta|<Omega, g nonzero. Let epsilon_j=sqrt(w_j^2-omega_j^2)>0. Below-band decaying solution for each linear bulk chain: tail ratio r_j=k_j/(k_j+Y_j), Y_j=(epsilon_j^2+sqrt(epsilon_j^4+4 k_j epsilon_j^2))/2. For finite nonuniform prefix, backward surface loads Y_(j,l)=epsilon_j^2+k_(j,l)Y_(j,l+1)/(k_(j,l)+Y_(j,l+1)), then s_j(l+1)/s_j(l)=k_(j,l)/(k_(j,l)+Y_(j,l+1)). Thus D_j=Y_(j,0)>0 is force per boundary amplitude at frequency omega_j, and S_j=sum s_j(l)^2 is finite. This follows from the bulk recurrence and positive loads, no fitted data.

The q equation gives Q=-g A_1 A_2/(Omega^2-delta^2). Substitution into the wave surface equations gives D_1=K A_2^2, D_2=K A_1^2, where K=g^2 delta^2/[Omega^2(Omega^2-delta^2)]>0. Hence A_1=sqrt(D_2/K), A_2=sqrt(D_1/K) is an exact localized family, with no incident or outgoing waves. In the static limit delta=0 the completed-square coupling cancels and D_j>0 makes this branch impossible; for |delta|>Omega the effective coefficient has the wrong sign for two sub-band modes. At |delta|=Omega the forced q equation has no solution with nonzero A_1 A_2. At g=0 the positive spring Laplacian excludes all sub-band linear wave states (its quadratic form is nonnegative), not just this ansatz. Other classes of states not excluded.

At double lower edge epsilon_1,epsilon_2->0 with epsilon_2/epsilon_1=R>0 fixed, finite positive bond changes preserve D_j=sqrt(k_j)epsilon_j+O(epsilon_j^2) and S_j=sqrt(k_j)/(2epsilon_j)+O(1): the backward load formula has unit derivative at zero and O(epsilon_j^2) correction at each fixed bond, and s_j(M)=1+O(epsilon_j). Tail is a geometric sum. Let Delta=w_2-w_1 with 0<|Delta|<Omega and K0=K evaluated at Delta. Mechanical energy and surface correction vanish as O(epsilon_1 epsilon_2). Exact wave energy is sum_j A_j^2(omega_j^2 S_j+D_j/2), obtained by summation by parts. Total energy therefore tends to

E_edge(R)=sqrt(k_1 k_2)/(2K0) * (w_1^2 R+w_2^2/R).

AM-GM gives minimum over fixed positive ratios at R=w_2/w_1, E_edge,min=w_1 w_2 sqrt(k_1 k_2)/K0. In particular boundary displacement tends to zero but total extended wave energy has a nonzero limit. This is a double-edge asymptotic minimum, NOT a global minimum energy of localized states: the finite-prefix power control below has energies smaller than the limiting minimum at finite detuning. No stability, capture or spontaneous selection claim. Frequencies are continuous parameters of prepared relative equilibria, not an independently selected temporal spectrum. The square-root load originates in ordinary 1D dispersion, not RH. The physical threshold varies with independently calibrated g, Omega, w_j, k_j; finite positive bond changes leave this limiting energy unchanged but changes extending all the way to infinity need not. No 1/4 or arithmetic-specific prediction.

## Executed local Python certificate
w=(2,3), k=(3,4), Omega=1.5, g=2, M=12. K0=1.4222222222222223; E_edge,min=14.614178688862403. Profiles: uniform, first 12 bonds power factor (1+l/5)^(-.4), first 12 independently seeded random factors uniform [.75,1.25], all constant afterward. At epsilon_1=.0005 and R=(1/3,2/3,1,1.5,2), limiting energies=(34.50569968,19.68854629,15.83202691,14.61417869,15.22310280). Measured respectively:
base 34.51371631,19.69486597,15.83836501,14.62145743,15.23189175
power 34.45112455,19.64560176,15.78904485,14.56495843,15.16382695
random 34.51937360,19.69977214,15.84346831,14.62746229,15.23925694.
45 exact-tail numerical evaluations (3 profiles x 5 ratios x 3 detunings .05,.005,.0005); max last-detuning relative discrepancy .003894. At optimal ratio and detuning .05 power control E=12.90279848 <14.61417869, illustrating why the asymptotic minimum is not a global energy barrier. All original programmed surface residual assertions passed (<1e-12). Additional optimal-ratio rows executed separately using the same functions. No fitted coefficients.

9 finite-chain integrations, N=96, epsilon=(.35,.35*2/3), t=0..24, 121 output times, DOP853 rtol=1e-9 atol=1e-11 max_step=.08, free far end. Initialize truncated exact state, perturb initial wave positions multiplicatively by .001 times seeded normal, or remove g with same initial fields (not matched energy). Near norm (sum squared displacement of first 12 sites divided by own initial value), respectively coupled, perturbed, uncoupled:
base .9999999999925,.9998913748,.9694759125;
power .9999999999925,.9998891310,.9856728581;
random .9999999999925,.9998981322,.9669225249.
Maximum sampled absolute drift over total energy and two phase charges L_1-L_q,L_2+L_q =3.10575e-10. Maximum squared displacement of last 5 sites=1.25453e-9; max absolute error vs exact infinite trajectory in unperturbed runs 1.48408e-5 (finite free end, no rigorous tail propagation error). All programmed assertions passed. Near norm is not energy, 24 time units too short for asymptotic escape or stability; uncoupled controls retain substantial near norm and unequal initial total energy. Frequencies and prepared states chosen, no emergence demonstrated. No CI or lab validation. Exact analytic existence is independent of the time integration.

Reproduction (same executed functions; combined loop includes separately executed optimal-ratio rows):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
w=np.array([2.,3.]); k=np.array([3.,4.]); Om=1.5;g=2.; M=12
K=g*g*(w[1]-w[0])**2/(Om**2*(Om**2-(w[1]-w[0])**2))
Emin=w.prod()*np.sqrt(k.prod())/K
rng=np.random.default_rng(541204); rand=rng.uniform(.75,1.25,(2,M))
def profile(name):
    f=np.ones((2,M))
    if name=='power':f*= (1+np.arange(M)/5)**(-.4)
    if name=='random':f=rand
    return k[:,None]*f
def mode(e,ratio,name):
    eps=np.array([e,e*ratio]); gap=eps**2; om=np.sqrt(w*w-gap); delta=om[1]-om[0]; kap=g*g*delta**2/(Om**2*(Om**2-delta**2)); b=profile(name)
    Y=(gap+np.sqrt(gap**2+4*k*gap))/2; r=k/(k+Y); s=np.ones((2,M+1)); loads=np.zeros((2,M+1)); loads[:,-1]=Y
    for j in range(M-1,-1,-1):loads[:,j]=gap+b[:,j]*loads[:,j+1]/(b[:,j]+loads[:,j+1])
    for j in range(M):s[:,j+1]=s[:,j]*b[:,j]/(b[:,j]+loads[:,j+1])
    D=loads[:,0]; A=np.sqrt(D[::-1]/kap); q=-g*A.prod()/(Om**2-delta**2); S=np.sum(s[:,:M]**2,axis=1)+s[:,-1]**2/(1-r*r)
    E=np.sum(A*A*(om*om*S+D/2))+.5*(delta*delta*q*q+Om**2*(q+g*A.prod()/Om**2)**2)
    F=D*A+g*q*A[::-1]+g*g/Om**2*A*A[::-1]**2
    assert max(abs(F))<1e-12
    return om,delta,A,q,s,r,E,b
def integrate(name,g_on,noise):
    N=96; e=.35; ratio=2/3; om,d,A,q,s,r,E,b=mode(e,ratio,name); springs=np.column_stack((b,np.broadcast_to(k[:,None],(2,N-1-M))))
    u=np.column_stack((s[:,:M],s[:,-1,None]*r[:,None]**np.arange(N-M)))*A[:,None];v=1j*om[:,None]*u
    z=np.r_[u.ravel(),v.ravel(),q,1j*d*q].astype(complex)
    if noise:z[:2*N]*=1+noise*np.random.default_rng(87).normal(size=2*N)
    G=g if g_on else 0.
    def unpack(z):return z[:2*N].reshape(2,N),z[2*N:4*N].reshape(2,N),z[-2],z[-1]
    def rhs(t,z):
        u,v,q,p=unpack(z);a,b=u[:,0];dif=np.diff(u);F=-w[:,None]**2*u;F[:,:-1]+=springs*dif;F[:,1:]-=springs*dif
        F[0,0]-=G*q.conjugate()*b+G**2/Om**2*abs(b)**2*a;F[1,0]-=G*q*a+G**2/Om**2*abs(a)**2*b
        return np.r_[v.ravel(),F.ravel(),p,-Om**2*q-G*a.conjugate()*b]
    def obs(z):
        u,v,q,p=unpack(z); E=.5*(np.sum(abs(v)**2+w[:,None]**2*abs(u)**2)+np.sum(springs*abs(np.diff(u))**2)+abs(p)**2+Om**2*abs(q+G*u[0,0].conjugate()*u[1,0]/Om**2)**2)
        L=np.imag(np.sum(u.conjugate()*v,axis=1));Lq=np.imag(q.conjugate()*p)
        return np.r_[E,L[0]-Lq,L[1]+Lq,np.sum(abs(u[:,:12])**2),np.sum(abs(u[:,-5:])**2)]
    ts=np.linspace(0,24,121);sol=solve_ivp(rhs,(0,24),z,t_eval=ts,rtol=1e-9,atol=1e-11,max_step=.08,method='DOP853');assert sol.success
    out=np.array([obs(zz) for zz in sol.y.T]);err=np.max(abs(out[:,:3]-out[0,:3])); near=out[-1,3]/out[0,3];tail=out[:,4].max(); assert err<1e-7
    exacterr=0.
    if g_on and not noise:
        for t,zz in zip(ts,sol.y.T):
            phases=np.exp(1j*om*t); ref=np.r_[(u*phases[:,None]).ravel(),(v*phases[:,None]).ravel(),q*np.exp(1j*d*t),1j*d*q*np.exp(1j*d*t)];exacterr=max(exacterr,np.max(abs(zz-ref)))
        assert exacterr<1e-4
    print('dynamic',name,g_on,noise,'near',near,'drift',err,'tail',tail,'exacterr',exacterr,flush=True)
print('K Emin',K,Emin)
for name in ['base','power','random']:
    for ratio in [1/3,2/3,1,1.5,2]:
        lim=np.sqrt(k.prod())/(2*K)*(w[0]**2*ratio+w[1]**2/ratio)
        for e in [.05,.005,.0005]:
            om,d,A,q,s,r,E,b=mode(e,ratio,name)
            print('edge',name,ratio,e,E,lim,E/lim-1)
        if ratio!=1.5:assert abs(E/lim-1)<.01
    for on,noise in [(True,0),(True,.001),(False,0)]:integrate(name,on,noise)
~~~

Physical discriminator: build reciprocal mixer with calibrated positive springs and two rotating wave channels, measure both below-band frequencies, decay lengths, total energy, and near-surface amplitude while approaching the two independently measured dispersion edges at fixed ratio; compare finite prefix modulation and no mixer. Distinguish prepared persistent motion from spontaneous capture. Need independently identify cubic/quartic coupling, material losses, finite-length effects, polarization conservation and long-time stability. This is a non-arithmetic surface-state mechanism, not evidence of RH as physics.

RESUME HERE: independently audit the D and energy formulas, then compute co-rotating linear stability operator including both phase charges and essential spectra; test whether the finite-edge family can be dynamically accessed by localized launches without encoding its frequencies or long tail. Do not infer trapping from finite near-norm. No prior files, gates or schedules modified. No routine notification.
