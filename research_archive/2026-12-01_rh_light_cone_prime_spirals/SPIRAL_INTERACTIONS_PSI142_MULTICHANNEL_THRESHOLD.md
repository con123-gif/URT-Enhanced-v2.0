# PSI142 — multi-channel elastic threshold: common pinning versus momentum conservation
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linear model; P1/G1 OPEN. Preflight AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD b9bce383 (M157), main interactions 63cdcb79, scattering 9a87e999, prior PSI141 a5a85b4751ab3472f1f5c7f0ffb62efe6620f38f (full commit diff) read. CI summary eb658d00 is for another commit. Full historical transcripts, auxiliary lane files, and earlier receipts were not exhaustively recovered. Prior PSI141 single half-line boundary crossover and PSI140 flat-band ports are not repeated: this is a common-junction multichannel model with unequal material constants, a genuinely momentum-conserving control, and independently split band edges. No novelty-in-literature claim, no fitted arithmetic.

## Physical model and exact response
Let the central displacement be Q with mass M; lead i has identical masses m_i>0, nearest-neighbor stiffness k_i>0 (including its bond to Q), and onsite angular frequency squared g_i>=0. Central onsite coefficient is M g0, g0>=0. The Hamiltonian is
E = [M Qdot² + M g0 Q² + sum_i sum_{j>=1} m_i(qdot_ij²+g_i q_ij²) + sum_i sum_{j>=0} k_i(q_i,j+1-q_ij)²]/2, q_i0=Q.
This positive quadratic energy is conserved. If g_i=g0=0 the physical total momentum is conserved (finite free-end chain, or summable momenta on infinite star). For common g>0 the mass-weighted total displacement and momentum instead obey a harmonic oscillator of angular frequency sqrt(g). It is incorrect to call the pinned model momentum-conserving.

Let D be the mass-normalized stiffness matrix, lambda=omega². At complex frequency solve each outgoing lead q_ij=Q r_i^j, where r_i+r_i^-1=2-m_i(lambda-g_i)/k_i and choose the decaying root in the upper lambda half-plane. For real lambda inside band the limiting outgoing root is exp(i theta_i), theta_i in (0,pi). The central Green function <e0,(D-lambda)^-1 e0> = M/J(lambda), J=M(g0-lambda)+sum_i k_i(1-r_i). Define u_i=m_i(lambda-g_i)/2. The lead contribution is u_i-i sqrt(u_i(2k_i-u_i)) in its band, u_i+sqrt(u_i(u_i-2k_i)) below, and u_i-sqrt(u_i(u_i-2k_i)) above. All terms have stiffness units. Stieltjes inversion gives central spectral density rho(lambda)=M Im(1/J)/pi, per squared frequency. Central impulse q=0, mass-normalized p=sqrt(2)e0 has energy 1. The measured normalized central velocity is Re A(t), where A(t)=int exp(-it sqrt(lambda)) rho(lambda) dlambda plus any central spectral atoms. A is the positive-frequency quadrature, not a claim that both components propagate with finite wave speed. In tested cases bands form one interval, overlap in its interior, J(lower)>=0, J(upper)<0; there are no central atoms. Outside bands each real lead stiffness is decreasing in lambda (differentiate explicit root), so J strictly decreases; no root outside. At a common lower threshold J=0 the uniform bounded solution is not square summable; the density singularity is integrable, not a point mass. Inside union at least one open channel makes Im J<0. These arguments establish normalization by spectral theorem; atom-free assertion is not extended to arbitrary separated bands.

## Exact lower-edge classification and physical discriminator
For a common g_i=g0=g, let x=lambda-g>0, B=sum_i sqrt(k_i m_i), C=sum_i m_i/2-M. Then J=C x-i B sqrt(x)+O(i x^(3/2)), so rho(g+x)~M/(pi B sqrt(x)). This threshold resonance survives independent changes to all masses, bond stiffnesses and junction mass, PROVIDED common onsite angular frequency is retained. No geometry calibration to primes. For g>0, omega0=sqrt(g), the local density per angular frequency near omega0 is M sqrt(2 omega0)/(pi B sqrt(omega-omega0)); for a smooth receiver selecting only the lowest edge, unity at threshold,
A_low(t)~ M sqrt(2 omega0)/(sqrt(pi) B) exp(-i omega0 t-i pi/4)/sqrt(t).
For g=0 (the actual conserved-momentum case), changing variables lambda=omega² gives density per frequency 2M/(pi B)+O(omega²). Integration by parts yields A_low(t)~ -2i M/(pi B t). The leading term is purely imaginary: the measured real velocity does NOT carry this 1/t term. Thus a conserved momentum and robust zero-frequency threshold do not imply half-amplitude decay. At nonzero g the oscillating t^-1/2 quadrature is physical; log-time reparameterization still chirps its carrier. These are two distinct physical observables, not zeta modes.

If band onsets split, g_min=a>0 with unique lowest channel i, and J(a)=R>0, rho(a+x)~ M sqrt(k_i m_i) sqrt(x)/(pi R²). For a local smooth filter the leading return is M sqrt(k_i m_i)/(pi R²) (2 sqrt(a))^(3/2) Gamma(3/2) exp(-it sqrt(a)-3i pi/4) t^-3/2. Derivation of the three asymptotics: change variable to angular frequency, multiply by a smooth cutoff identically unity to leading order at the edge; integrate away from edge by parts; endpoint gamma integral via Abel regularization. For the numerical cosine-fourth-power filter below, the far cutoff is C^3, enough for these leading powers. Split onsets need not destroy resonance if central pinning is independently adjusted to R=0 (if g0>=0 can satisfy it), but that is a scalar tuning condition, not energy conservation. Other edges are excluded by the receiver; no claim that a full broadband signal has a single leading coefficient at all material configurations.

An additional observable follows directly from the same independently specified mechanics: for monochromatic central displacement complex amplitude Q0 and an open lead, its outgoing time-averaged power is P_i=(omega/2) sqrt(u_i(2 k_i-u_i)) |Q0|² (from work of the bond force, with peak-amplitude convention). At a common lower edge P_i/sum_j P_j tends to sqrt(k_i m_i)/B. Hence material mismatch generically changes flux fractions without changing the half exponent in the pinned model. This is an analytic prediction, not separately numerically or experimentally measured. Laboratory protocol: attach three long mass-spring lines to a free central mass, measure m_i,k_i and onsite stiffness separately, apply calibrated central velocity impulse, and compare quadrature and outgoing power fractions. Keep mass-proportional common pinning in one run, remove all pinning in a second, split pinning in a third. Compare predicted coefficients before fitting. Finite ends, losses, receiver filter, band overlap and low-frequency quadrature reconstruction are explicit limitations. No prime or zeta inputs, golden ratio only a labeled control.

## Executed receipt
OPENBLAS_NUM_THREADS=1 python /tmp/psi142.py exit 0 (local container). Four material families, three onset cases each; 48 finite-star eigenmode comparisons and physical energy calculations (160 sites per lead), 12 lower-edge density comparisons at x=1e-7, 24 filtered complex returns at t=2000,8000 with independent resolution checks, 12 gapless finite-size imaginary-quadrature convergence checks (320 vs 160 sites per lead). Max mass discrepancy 2.149839639642437e-9; max finite/infinite discrepancy 2.1498383073748073e-9 (real physical velocity for gapless, full complex for gapped); max infinite-grid quadrature difference 4.388759616141824e-8; max energy discrepancy 1.2212453270876722e-14; max edge density relative error 2.3477636010849068e-6. Maximum gapless imaginary discrepancy ratio on doubling length .2539536086970234; it is not an exact causal finite-size observable. At t=8000 the largest filtered relative errors across materials: pinned .0005131126932406798, gapless 1.3995825499560643e-7, split .009037323811751383. All final assertions passed.
Two initial failed assertions were retained in interpretation: midpoint gapless complex error was nonmonotonic as t increased because of oscillatory numerical integration error (used independent weighted quadrature and retained doubled-resolution comparison); initial full complex finite-star agreement failed by .0017597031525403196 at t=30 in gapless case while real velocity agreed. Corrected the test to assert the physically local real velocity and independently verify imaginary finite-size convergence rather than silently claim the nonlocal square-root evolution is causal. No lab or independent CI validation. Numerical families and frequency units selected as controls, not physically calibrated data. Exact limiting derivation is separate from finite numerical receipts.

Replay (executed algorithm with diagnostic print formatting abbreviated):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
rng=np.random.default_rng(142); phi=(1+np.sqrt(5))/2
def J(lam,m,k,g,M,g0):
    a=np.asarray(lam)[...,None]; u=m*(a-g)/2
    z=np.empty(u.shape,complex); low=u<0; high=u>2*k; mid=~(low|high)
    root=np.sqrt(np.abs(u*(u-2*k)))
    z[low]=(u+root)[low];z[high]=(u-root)[high];z[mid]=(u-1j*root)[mid]
    return M*(g0-np.asarray(lam))+z.sum(axis=-1)
def rho(lam,m,k,g,M,g0):return M/np.pi*np.imag(1/J(lam,m,k,g,M,g0))
def grid(m,k,g,M,g0,N):
    edges=np.unique(np.r_[g,g+4*k/m]);th=(np.arange(N)+.5)*np.pi/(2*N)
    l=[];w=[]
    for a,b in zip(edges[:-1],edges[1:]):
        x=a+(b-a)*np.sin(th)**2
        l.append(x);w.append(rho(x,m,k,g,M,g0)*(b-a)*np.sin(2*th)*np.pi/(2*N))
    return np.sqrt(np.concatenate(l)),np.concatenate(w)
def finite(m,k,g,M,g0,L=160):
    mass=np.r_[M,np.repeat(m,L)];pin=np.r_[g0,np.repeat(g,L)]
    K=np.diag(mass*pin)
    for i,ki in enumerate(k):
        idx=1+i*L
        for a,b in [(0,idx)]+[(j,j+1) for j in range(idx,idx+L-1)]:
            K[a,a]+=ki;K[b,b]+=ki;K[a,b]-=ki;K[b,a]-=ki
    D=K/np.sqrt(mass[:,None]*mass[None,:]);lam,V=eigh(D);assert lam[0]>-1e-11
    return np.sqrt(np.maximum(lam,0)),V[0]**2,D,V
def A(w,p,t):return np.dot(p,np.exp(-1j*t*w))
families=[('equal',np.ones(3),np.ones(3)),('golden',np.array([1,phi,phi**2]),np.array([phi,1,1/phi])),('power',np.arange(1.,4)**.7,np.arange(1.,4)**(-.4)),('random',rng.uniform(.6,2,3),rng.uniform(.6,2,3))]
maxfinite=maxmass=maxenergy=maxdensity=maxquad=maxgap=0;count=0
for name,m,k in families:
    M=2*m.sum();B=np.sqrt(m*k).sum()
    for case,g,g0 in [('pinned',np.ones(3),1.),('gapless',np.zeros(3),0.),('split',np.array([1.,1.2,1.4]),1.)]:
        args=(m,k,g,M,g0);lo=g.min();hi=max(g+4*k/m)
        assert J(lo,*args).real>=-1e-12 and J(hi,*args).real<0
        assert np.all(np.sort(g)[1:]<min(g+4*k/m))
        w,p=grid(*args,16384);w2,p2=grid(*args,32768)
        masserr=abs(p.sum()-1);maxmass=max(maxmass,masserr)
        f,pf,D,V=finite(*args)
        if case=='gapless':f2,pf2,_,_=finite(*args,L=320)
        for t in [0.,1.,10.,30.]:
            a=A(w,p,t);b=A(w2,p2,t);d=a-A(f,pf,t);err=abs(d.real) if case=='gapless' else abs(d);maxfinite=max(maxfinite,err)
            if case=='gapless' and t>0:
                ratioL=abs((a-A(f2,pf2,t)).imag/d.imag);maxgap=max(maxgap,ratioL);assert ratioL<.3
            maxquad=max(maxquad,abs(a-b));count+=1
            c=V[0];q=V@(np.sqrt(2)*c*np.where(f>1e-10,np.sin(f*t)/np.maximum(f,1e-100),t));v=V@(np.sqrt(2)*c*np.cos(f*t));E=(v@v+q@D@q)/2;maxenergy=max(maxenergy,abs(E-1))
        x=1e-7;density=rho(lo+x,*args)
        if case=='split':
            C=M*np.sqrt(m[0]*k[0])/(np.pi*J(lo,*args).real**2);ratio=density/(C*np.sqrt(x))
        else:
            C=M/(np.pi*B);ratio=density*np.sqrt(x)/C
        maxdensity=max(maxdensity,abs(ratio-1))
        b=min(np.unique(np.r_[g,g+4*k/m])[1]-lo,.15)
        def f_return(t,N):
            th=(np.arange(N)+.5)*np.pi/(2*N);y=b*np.sin(th)**2;om=np.sqrt(lo+y)
            win=np.cos(np.pi*y/(2*b))**4
            wt=rho(lo+y,*args)*win*b*np.sin(2*th)*np.pi/(2*N)
            return A(om,wt,t)
        if case=='pinned':pred=lambda t:C*np.sqrt(2*np.pi)*np.exp(-1j*(t+np.pi/4))/np.sqrt(t)
        elif case=='gapless':pred=lambda t:-2j*C/t
        else:pred=lambda t:C*np.sqrt(2*np.pi)*np.exp(-1j*(t+3*np.pi/4))/t**1.5
        errs=[]
        for t in [2000.,8000.]:
            if case=='gapless':
                def h(om):
                    if om==0:return 2*C
                    return 2*om*rho(om**2,*args)*np.cos(np.pi*om**2/(2*b))**4
                a=quad(h,0,np.sqrt(b),weight='cos',wvar=t,epsabs=1e-12)[0]-1j*quad(h,0,np.sqrt(b),weight='sin',wvar=t,epsabs=1e-12)[0]
                a2=f_return(t,131072);assert abs(a-a2)<2e-7;a2=a
            else:
                a=f_return(t,65536);a2=f_return(t,131072);assert abs(a-a2)<2e-7
            errs.append(abs(a2-pred(t))/abs(pred(t)))
        print(name,case,masserr,ratio,errs,flush=True)
        assert abs(ratio-1)<.001 and errs[-1]<.12 and errs[-1]<errs[0]
print('TOTALS',count,maxmass,maxfinite,maxquad,maxenergy,maxdensity,maxgap)
assert maxmass<2e-7 and maxfinite<2e-7 and maxquad<2e-7 and maxenergy<1e-10
~~~

RESUME HERE: common pinning produces a robust half-amplitude exponent across unequal materials but gapless momentum conservation and onset detuning do not; no independent generation of prime logarithmic frequencies. This is a scoped model classification, not substantial fundamental discovery or broad decisive falsification; no notification. Retire repeated linear threshold sweeps. Next distinct step: independently derive a conservative anharmonic junction with multiple channels and test whether autonomous frequency conversion creates persistent discrete sidebands rather than continuum combination bands, with energy accounting and matched linear controls. Check M157 and peer lanes before selection. Manager audit requested. No old project, shared board, workflow, gate or schedule changed.
