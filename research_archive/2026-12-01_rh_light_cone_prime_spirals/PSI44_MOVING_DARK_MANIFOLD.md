# PSI44 — 2026-12-04 — moving distributed-contact dark manifold is not dynamically invariant

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped identities; numerical certificate executed locally, independently unaudited. P1/G1 remain OPEN. No notification: not a fundamental arithmetic discovery.

Preflight: AGENTS 8db0201d, continuity 61459cfd, protocol ca67d897, research state 88bfe9fe, Cathedral log b8574ef0, CI summary 9e3b6471 (prior run 47230117831, not a certificate for PSI44). Manager M54 BOARD f64aab6b, owned SPIRAL_INTERACTIONS 63cdcb79, SCATTERING 9a87e999, PSI43 commit 31d226a2f826171968170876a2fd2f03b1fced3e full diff and current discussion. Board requests continuum branching/joint flux; here complete the PSI43 moving-contact extension before retiring this finite discrete family. Unlike PSI38 quadrature torque, new observable is actual departure from a *moving compact eigenvector* and exterior channel action, despite exact instantaneous dark conditions. Distinct from scattering's moving metric and PCT49's point-contact ring. Older archives not exhaustively checked; no claim of literature novelty.

## Model and exact short-time prediction

Two open or infinite identical-within-channel nearest-neighbor tight-binding guides with hopping -J_a, J_a>0; one central oscillator with onsite frequency zero in rotating frame. Guide a has two equal contacts g_a(q) at sites 0 and d_a, d_a=2 mod 4. Rotor q has momentum P and inertia I>0. Hamiltonian E=P²/(2I)+u†H(q)u; i u_dot=H(q)u, q_dot=P/I, P_dot=-u†H_q u. Conserved action ||u||² and E follow directly by differentiation. Units: dimensionless q, angular frequency J,g, time in inverse reference frequency, wave action normalized to 1; E in action times reference frequency, inertia in corresponding energy*time² units. Common positive carrier frequency can make wave energy positive without changing equations except global phase. No fitted parameters or arithmetic amplitudes.

Instantaneous normalized compact null vector B(q) from PSI43: unnormalized b has center 1 and guide odd interior sites (g_a(q)/J_a)(-1)^j, j=0,...,d_a/2-1, other sites zero. H(q)b(q)=0 exactly. Let L_a=d_a/(2J_a²), w=1/(1+sum L_a g_a²), B=sqrt(w)b. Prepare u(0)=B(q0), q_dot(0)=v. Bipartite H only connects center+odd (A) to even (B); real A components and purely imaginary B components remain so by uniqueness of ODE. Then u†H_q u=0 identically, rotor is exactly free q=q0+vt, not an externally prescribed drive. This quadrature symmetry is previously known in our lane (PSI38); it does NOT imply dynamically dark transport.

If u(t)=exp(i theta(t)) B(q(t)) stayed exactly on the compact eigenvector, Schrödinger equation would give u_dot=0. Thus this is impossible on any interval where B varies (except stationary couplings). Instantaneous joint darkness is insufficient for actual dynamical confinement. More quantitatively, u_dot(0)=0, and the action outside the instantaneous one-dimensional span is
D(t)=1-|B(q(t))†u(t)|² = v² M t²+O(t³),
M=w sum L_a (g'_a)² - w² (sum L_a g_a g'_a)².
This follows by projecting u-B(q(t)) perpendicular to B(q0); B is real normalized and B†B'=0. M is positive if any derivative nonzero since b has fixed nonzero center and b' has zero center. It is a local geometric metric, not a universal constant. This projection is onto one specified compact vector, not onto a claimed complete bound-state subspace.

Define exterior action R(t)=sum_a sum_{j<0 or j>d_a}|u_a(j,t)|². At t=0 support is inside contacts. H_q B has nonzero entries only at the two even endpoint sites of each guide, equal to sqrt(w)g'_a. u''(0)=-i v H_q B. Exterior part of u'''(0)=-v H H_q B because H_qq B remains on contacts, and u'=0. The two first exterior neighbors on each guide therefore acquire amplitudes J_a sqrt(w) v g'_a t³/6, with no earlier exterior amplitude. All farther sites contribute higher order. Exact local prediction:
R(t) = [w v² sum J_a² (g'_a)² /18] t^6 + O(t^7).
If all g'_a vanish and some g''_a nonzero, exterior first amplitude is J_a sqrt(w) v² g''_a t^4/24, giving R(t) = [w v^4 sum J_a²(g''_a)²/288] t^8 + O(t^9).
General finite Taylor order: if g_a(q(t))-g_a(q0)=a_a t^m+O(t^{m+1}), m>=1 common first nonzero order (some a_a=0 allowed), Duhamel expansion with H0 B=0 gives leading outside amplitude J_a sqrt(w) a_a t^(m+2)/[(m+1)(m+2)] at each of the two neighbors; the direct O(t^{m+2}) source remains at contacts. Hence coefficient 2w sum J_a² a_a²/[(m+1)^2(m+2)^2] for t^(2m+4). This also holds on infinite guides by bounded operator evolution with sufficiently differentiable couplings. No assertion of asymptotic irreversible escape, frequency selection or RH. Exterior action at short time is a local transport observable, not a frequency-resolved outgoing energy current. Total rotating-frame wave energy is identically zero by bipartite symmetry even while exterior action grows; rotor work is zero. Actual positive-carrier energy includes hopping/contact interaction; bare site occupations alone do not resolve the complete energy ledger.

## Executed certificate

Local container Python NumPy/SciPy DOP853; 18 final trajectory integrations (12 distinct profiles, six larger open-guide repeats), T=.4, 161 samples, max step .005, rtol 2e-12 atol 2e-14. All assertions passed. Max action residual 1.11022302e-15; total rotating-frame Hamiltonian residual zero at sampled double precision; max q-vt discrepancy 7.21644966e-16; max P discrepancy zero. For nonzero leading derivative, relative t^6 coefficient errors at t=.01,.02,.04 bounded by .004199,.008324,.016347; geometric metric coefficient errors .008338,.016668,.033300. At derivative-zero turning phase, relative t^8 errors .00001832,.00007327,.00029302. Size-repeat final exterior/projection differences <1e-12 (assertion). Stationary rotor and constant-coupling controls remain confined with exterior action <1e-25. Base final R=2.44326525e-7, D=.00123072163; reverse rotation R=2.04562470e-7, D=.000893240111. Base analytic coefficient C6=5.68111629e-5; golden C6=1.87881176e-5, generic power C6=1.87034741e-5. Golden/power final exterior R=8.62889239e-8 / 8.59353409e-8 and projection D=.000480873770 / .000480883060. Turning control C8=2.49594880e-6, final R=1.58859438e-9. No selected prime/log frequencies. Finite observation, no laboratory or CI execution; numeric agreement not a proof of infinite-medium irreversible radiation. No experimental fit.

Reproduction (exact local script except output formatting):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(441204)
phi=(1+np.sqrt(5))/2
def run(N,d,J,g,A,phase,v,T=.4,steps=161):
    d,J,g,A,phase=map(np.asarray,(d,J,g,A,phase)); I=1.3
    ix=N//3; ends=np.array([[ix,ix+di] for di in d])
    def coupling(q):return g+A*np.cos(q+phase),-A*np.sin(q+phase)
    def B(q):
        G,_=coupling(q); b=np.zeros((2,N),complex)
        for a in range(2):b[a,ix+1:ix+d[a]:2]=G[a]/J[a]*(-1.)**np.arange(d[a]//2)
        z=np.r_[1,b.ravel()];return z/np.linalg.norm(z)
    def H(u,q):
        G,D=coupling(q); c=u[0]; b=u[1:].reshape(2,N); hb=np.zeros_like(b)
        hb[:,1:]-=J[:,None]*b[:,:-1];hb[:,:-1]-=J[:,None]*b[:,1:]
        contact=b[np.arange(2)[:,None],ends].sum(axis=1)
        hb[np.arange(2)[:,None],ends]+=G[:,None]*c
        return np.r_[G@contact,hb.ravel()],2*np.real(c.conjugate()*(D@contact))
    q0=0.;u0=B(q0);assert np.linalg.norm(H(u0,q0)[0])<1e-14
    def rhs(t,y):
        q,p=y[:2].real; h,torque=H(y[2:],q);return np.r_[p/I,-torque,-1j*h]
    ts=np.linspace(0,T,steps);y0=np.r_[q0,I*v,u0]
    sol=solve_ivp(rhs,(0,T),y0,t_eval=ts,method='DOP853',rtol=2e-12,atol=2e-14,max_step=.005);assert sol.success
    u=sol.y[2:].T; q,p=sol.y[:2].real
    energies=np.array([np.vdot(z,H(z,qq)[0]).real+pp**2/(2*I) for z,qq,pp in zip(u,q,p)])
    norm=np.max(abs(np.sum(abs(u)**2,axis=1)-1)); energy=np.max(abs(energies-energies[0])); rotor=max(abs(q-v*ts)); torque=max(abs(p-I*v))
    assert max(norm,energy,rotor,torque)<1e-10
    bb=u[:,1:].reshape(-1,2,N);outside=np.zeros((2,N),bool)
    for a in range(2):outside[a,:ix]=True;outside[a,ix+d[a]+1:]=True
    out=np.sum(abs(bb[:,outside])**2,axis=1)
    Bnow=np.array([B(qq) for qq in q]); ov=np.sum(Bnow.conj()*u,axis=1); gap=np.sum(abs(u-ov[:,None]*Bnow)**2,axis=1)
    G,D=coupling(0);D2=-A*np.cos(phase);w=abs(u0[0])**2
    L=d/(2*J**2);metric=w*np.sum(L*D**2)-w*w*(np.sum(L*G*D))**2
    C6=w*v*v*np.sum(J**2*D**2)/18
    C8=w*v**4*np.sum(J**2*D2**2)/288
    idx=[4,8,16]
    if abs(v)>0 and C6>1e-14:
        errors=np.abs(out[idx]/(C6*ts[idx]**6)-1); ge=np.abs(gap[idx]/(metric*v*v*ts[idx]**2)-1)
        assert errors[0]<.04 and ge[0]<.04,(errors,ge)
    elif abs(v)>0 and C8>1e-14:
        errors=np.abs(out[idx]/(C8*ts[idx]**8)-1);ge=np.full(3,np.nan)
        assert errors[0]<.04,errors
    else:
        assert max(out)<1e-25 and max(gap)<1e-25
        errors=ge=np.full(3,np.nan)
    return np.r_[norm,energy,rotor,torque,C6,C8,metric,out[-1],gap[-1],errors,ge]
base=([6,10],[1.,.8],[.25,.21],[.05,.07],[.6,1.2],.7)
profiles=[('base',base),('golden',([6,10],[1.,1/phi],[.25,.25/phi],[.05,.05/phi],[.6,1.2],.7)),('power',([6,10],[1.,2**(-.7)],[.25,.25*2**(-.7)],[.05,.05*2**(-.7)],[.6,1.2],.7)),('reverse',(*base[:-1],-.7)),('stationary',(*base[:-1],0.)),('turning',(*base[:4],[0.,0.],.7)),('constant',(*base[:3],[0.,0.],base[4],.7))]
for k in range(5):profiles.append(('random'+str(k),([6,10],rng.uniform(.6,1.4,2),rng.uniform(.15,.35,2),rng.uniform(.02,.08,2),rng.uniform(.4,1.5,2),rng.uniform(.4,1.,1)[0])))
rows=[]
for name,p in profiles:
    r=run(90,*p);rows.append(r);print(name,r)
for name,p in profiles[:6]:
    r=run(150,*p);r0=rows[[a for a,b in profiles].index(name)];assert np.max(abs(r[7:9]-r0[7:9]))<1e-12;rows.append(r);print('refine',name,r)
print('MAX',len(rows),np.nanmax(np.array(rows)[:,:4],axis=0),np.nanmax(np.array(rows)[:,9:],axis=0))
~~~

## Manager handoff / resume

Physical test: prepare the independently calibrated balanced compact mode with both channels dark at every frozen rotor position; initiate free rotation and resolve exterior wave action and rotor momentum. At ordinary phase R~t^6, at a stationary contact derivative R~t^8, and with no rotation R=0. Simultaneous frozen darkness and zero torque do not mean zero transport. Require sufficient dynamic range; direct early-time exterior signal is small. Model is deliberately bipartite, exactly prepared, short-time, linear wave / classical reciprocal rotor; no generic nonlinear motion claim. This is a scoped conservative interference counterexample, not an RH-like fundamental law. Manager independent audit requested. No further discrete dark-contact sweeps; next return to continuum branching, seek a physically calibrated continuum junction with separately measured reflection/transmission and energy flux (not merely central return), and test whether a logarithmic hierarchy is generated rather than imposed. No prior files, board, old gates, schedules or workflows edited.
