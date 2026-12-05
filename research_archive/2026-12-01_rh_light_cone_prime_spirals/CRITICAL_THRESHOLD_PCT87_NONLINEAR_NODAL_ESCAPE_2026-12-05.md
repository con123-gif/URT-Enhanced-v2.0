# PCT87 — nonlinear nodal escape, recoil and outgoing work
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic fixed-contact bound and finite numerical evidence. P1/G1 OPEN. Manager handoff M87/PCT87.

Preflight: read AGENTS.md, opening portions of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, latest BOARD M87 tail, and PCT86 commit 5934914207aa2d96f0295408bc29bcb77805d060. M87 explicitly assigns evolving contact geometry and node tracking to this lane. Full auxiliary archive, registry and latest CI verdict not inspected. Independent RH lane follows latest user directive; no Cathedral gate or protected files changed.

Hypothesis: the transverse instability found in PCT86 may open an order-one energy escape channel, rather than merely moving a dark standing wave's node. Use exactly PCT86 positive reciprocal Hamiltonian (see cited commit), m=2, A=.3, unit contact inertia and receiver mass, h=.8, K=.7, eta=.25. No primes, zeta amplitudes or arithmetic threshold. Add unbiased seeded Gaussian perturbations to every position and velocity (scale .001), set initial contact angle zero and angular velocity to enforce J=0 for mobile runs. Fixed controls lock angle and have identical random ring/receiver data (no initial contact kinetic energy); support can absorb angular momentum but does no work. Energy plus integrated receiver work W is conserved in both. The mobile J is conserved. This is a local reciprocal contact plus ideal viscous outgoing port, not an explicitly propagating radiation field.

Exact control bound: when theta=0 is fixed, sine coordinates satisfy independent free oscillator equations and their summed energy E_s is constant. Since all other energy terms are nonnegative, W(t)/E(0) <= 1-E_s(0)/E(0) for all t. Mobile case can couple to sine energy via changing contact phase, with no violation of total J; this invalidates that bound as a generic claim for a freely recoiling contact. No lower bound on long-time escape is proved. Phase-insensitive darkness metric D=sqrt(mean U(theta)^2 / mean sum(q^2)) over final 20 periods; it tests contact displacement rather than literal nearest-node tracking. No assumption that D must lie below one.

Local Python/SciPy DOP853 executed in two commands. First command timed out after successfully printing 24 completed simulations (three profiles x four seeds x mobile/fixed, 120 periods); the random-profile sweep was not finished in that command. Second command completed eight simulations at 60 periods (two random seeds mobile/fixed, disconnected/undamped and two tolerance levels). No claim of full planned scan. Receipts below list W/E0, D:
120 periods, baseline mobile W/E0=[.8694205633916395,.8661339003325256,.8691624197235022,.8715486572829245], D=[.3837015059,.4001702427,.3897908562,.3705394244]; fixed W/E0=[.00002451373634,.00006769249133,.00018719695516,.00014171387716], D=[.0021132237,.0059720443,.0127127362,.0031801915]. Fixed exact bounds=[.00003068417539,.00013630008576,.00050939288188,.0001611879760].
Linear dispersion mobile heat=[.7458381526,.8058084894,.8064497799,.8409721611], D=[.5763338862,.9386427621,.8445944260,1.3003963884]; fixed heat=[.00002857075685,.00008084946682,.00032230118825,.00015906740182].
Power 1.5 mobile heat=[.2890313822,.2797061548,.2716424719,.3222488483], D=[.5266480387,.5233447093,.5262648581,.5282515570]; fixed heat=[.00001053747772,.00002289152159,.00004042603895,.00010580289098].
60 periods, random diagonal profile mobile heat=[.00008529557836,.00008745653492], D=[.00442660190,.00769908667]; fixed heat=[.00002237431321,.00005061430586], D=[.00298265332,.00696682290]. No comparable 120-period random result, so no claim of suppression in asymptotic limit. Baseline seed0 at 60 periods heat=.6586598344034268; tighter tolerance=.6586598341791157, difference 2.24311e-10. D=.64613768784 vs .64613768816. Disconnected heat=1.2286219021e-6 (initial receiver energy only), undamped heat=0 exactly. Max sampled relative E+W discrepancy among completed runs=2.0587406113e-8; max mobile J discrepancy=3.2319329157e-10. All completed-run assertions passed; original whole scan did not complete. No CI or independent audit yet.

Physical discriminator: compare free moving vs locked contact on initially near-nodal standing wave, monitor receiver work and contact displacement, control damping and dispersion independently. The mobile baseline radiates 86.6–87.2% vs locked <.019% in this finite model, showing order-one escape from near darkness with small untuned perturbations. This is an extension of PCT86, not a fundamental new law; material dependence and conventional parametric mechanism, prepared mode, chosen parameters, truncated four modes, ideal outgoing port, finite observation, unequal initial contact kinetic energy, small seed count and random profile only half the horizon limit interpretation. No arithmetic spectrum or universal critical energy established. Manager audit: confirm fixed sine energy bound, mobile angular momentum ledger, and time-matched random control before stronger material claims. Next: replace ideal receiver by an explicit reciprocal finite-speed semi-infinite-chain approximation with independently varied impedance and return time; distinguish genuine outgoing transport from local damping and recurrence. Avoid another stiffness sweep. No changes to schedules. This note is shared handoff, not direct manager dispatch.

Replay (completed cases only; Python with NumPy/SciPy):
~~~python
import numpy as np
from scipy.integrate import solve_ivp

def run(w,seed,mobile=True,K=.7,eta=.25,eps=1e-3,cycles=120,tol=2e-9):
    n=len(w); j=np.arange(1,n+1); I=1.; h=.8; m=2; A=.3; T=2*np.pi/w[m-1]
    rng=np.random.default_rng(seed); q=eps*rng.normal(size=(2,n)); p=eps*rng.normal(size=(2,n)); q[1,m-1]+=A
    th=0.; om=-np.sum(j*(q[0]*p[1]-q[1]*p[0]))/I if mobile else 0.; y,v=eps*rng.normal(size=2)
    ini=np.r_[q.ravel(),p.ravel(),th,om,y,v,0.]
    def fun(t,s):
        q=s[:2*n].reshape(2,n); p=s[2*n:4*n].reshape(2,n); th,om,y,v,W=s[4*n:]
        b=np.sqrt(2)*np.array([np.cos(j*th),np.sin(j*th)]); db=j*np.array([-b[1],b[0]])
        f=K*(y-np.sum(q*b)); d=np.sum(q*db)
        return np.r_[p.ravel(),(-w*w*q+f*b).ravel(),om if mobile else 0.,f*d/I if mobile else 0.,v,-h*y-f-eta*v,eta*v*v]
    times=np.arange(cycles*8+1)*T/8
    sol=solve_ivp(fun,(0,times[-1]),ini,t_eval=times,rtol=tol,atol=tol*.01,method='DOP853'); assert sol.success
    s=sol.y.T; q=s[:,:2*n].reshape(-1,2,n); p=s[:,2*n:4*n].reshape(-1,2,n); th,om,y,v,W=s[:,4*n:].T
    b=np.sqrt(2)*np.stack([np.cos(th[:,None]*j),np.sin(th[:,None]*j)],axis=1); U=np.sum(q*b,axis=(1,2))
    Es=.5*(np.sum(p*p+w*w*q*q,axis=(1,2))+I*om*om+v*v+h*y*y+K*(y-U)**2)+W
    Js=I*om+np.sum(j*(q[:,0]*p[:,1]-q[:,1]*p[:,0]),axis=1)
    sine=.5*np.sum(p[:,1]**2+w*w*q[:,1]**2,axis=1)
    bound=(Es[0]-sine[0])/Es[0]
    heat=W[-1]/Es[0]; err=max(abs(Es/Es[0]-1)); je=max(abs(Js-Js[0]))
    ix=-160; dark=np.sqrt(np.mean(U[ix:]**2)/np.mean(np.sum(q[ix:]**2,axis=(1,2))))
    assert err<2e-5
    if mobile: assert je<2e-6
    else: assert heat<=bound+1e-8 and max(abs(sine-sine[0]))/Es[0]<2e-5
    if K==0: assert heat<=.5*(v[0]**2+h*y[0]**2)/Es[0]+1e-8
    if eta==0: assert heat==0
    return np.array([heat,bound,dark,err,je])

if __name__=='__main__':
    j=np.arange(1,5); base=np.sqrt(.6*j*j+.04*j**4); rng=np.random.default_rng(871205)
    profiles=[base,.8*j,.8*j**1.5]
    for k,w in enumerate(profiles):
        for mobile in [True,False]:
            rows=np.array([run(w,seed,mobile=mobile) for seed in range(4)])
            print(k,mobile,rows.tolist(),flush=True)
    w=base*rng.uniform(.8,1.2,4)
    for mobile in [True,False]:
        print('random60',mobile,[run(w,s,mobile=mobile,cycles=60).tolist() for s in range(2)],flush=True)
    for K,eta in [(0,.25),(.7,0)]:
        print('control60',K,eta,run(base,0,K=K,eta=eta,cycles=60).tolist(),flush=True)
    a=run(base,0,cycles=60); b=run(base,0,cycles=60,tol=2e-11)
    print('refine60',a.tolist(),b.tolist(),flush=True); assert abs(a[0]-b[0])<2e-4
~~~
