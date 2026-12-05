# PCT88 — recoil with explicit propagating lead
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped conservation and finite simulations. P1/G1 OPEN. Manager handoff M88/PCT88. 
Preflight: read AGENTS, first portions of state, log, protocol, continuity, latest CI summary (PASS 47507727343, 3cc89b2, not this experiment), board M88 tail, CRITICAL_THRESHOLD tail (PCT49 fixed discrete contacts), exact PCT87 commit a9f586a84aeb836b1a68849e2a920232ce7bb700. M88 manager assigned moving reciprocal contact node tracking. PCT49 uses fixed ports, PCT87 uses ideal viscous receiver, here the mobile geometry couples to an explicit Hamiltonian lead. Full auxiliary archive and registry not inspected. No Cathedral gate changes or claims of native Cathedral operator. 
Hypothesis: near-dark wave energy escapes under contact recoil even with no local dissipative term. Replace PCT87 viscous receiver by a free-end chain of L masses mu, positive springs k, coupling directly to receiver y. All chain displacements and velocities initially zero. Four ring Fourier pairs q with frequencies w, normalized contact basis b_j=sqrt(2)(cos(j theta),sin(j theta)); U=q dot b. Positive Hamiltonian H= sum(|p|²+w²|q|²)/2 + I theta_dot²/2 + y_dot²/2 + h y²/2 + K(y-U)²/2 + sum(mu x_dot²)/2 + k(x_0-y)²/2 + k sum(x_{i+1}-x_i)²/2. I=1, h=.8, K=.7 in normalized units. J=I theta_dot+sum j(q_cos p_sin-q_sin p_cos) conserved for mobile contact by rotational invariance; the lead carries no angular momentum in this scalar model. Fixed contact support can exchange J but does no work; sine components remain independent and H_far/H0 <= 1-E_s(0)/H0 exactly. H_far assigns half cut spring to each side. With cut between sites c-1,c, dH_far/dt= -k(v_c+v_{c-1})(x_c-x_{c-1})/2; no local damping anywhere. 
Independent lead prediction: a uniform infinite outgoing chain with spacing a has omega(q)=2 sqrt(k/mu) sin(q/2) for dimensionless q in [0,pi], maximum group speed a sqrt(k/mu). Its harmonic load impedance (exp(-i omega t) convention) k(1-exp(i q))/(-i omega) has real part sqrt(k mu) sqrt(1-(omega/omega_max)^2) inside the propagating band; above band q=pi+i alpha and the impedance is purely reactive. This distinguishes low-frequency impedance from finite bandwidth without tuning any arithmetic constant. Baseline k=1, mu=.0625, Z0=.25, omega_max=8; narrow control k=.1, mu=.625 has identical Z0 but omega_max=.8; initial ring mode frequency sqrt(3.04)=1.74356. Higher impedance control k=2,mu=.125 preserves omega_max while doubling Z0. Nonlinear frequency conversion can still create propagating low-frequency components, so no general no-escape theorem. No strict finite light cone for lattice ODE; observed end energy verifies practical absence of end interaction in long runs, not a rigorous compact support.
Executed 14 controlled local Python/Numba velocity-Verlet simulations, 60 periods each. Seeded unbiased perturbations .001 on ring and receiver; initial q_sin,2 +=.3, mobile J=0. Matched material and perturbations for locked controls, except mobile initial angular kinetic energy. Far energy at t=T (also peak, midpoint and accumulated negative cut flux in columns): 
```
name mobile L  finalFar peakFar midpointFar negativeFlux
base true 1065 .6437108322 .6437108322 .02065275695 4.662435e-8
base false 1065 .00001968843343 .00001968843343 .00001425509181 1.981653e-9
linear true 1143 .6464025519 .6464025519 .05466087325 1.055869e-6
linear false 1143 .00002441946012 .00002441946012 .00001790297577 5.348406e-10
power1.5 true 867 .09491464278 .09491464278 .00245445253 6.697661e-8
power1.5 false 867 .000007592125703 .000007592125703 .000005408499329 2.448135e-9
random true 1059 .008097127890 .008097127890 .000369810709 1.009302e-8
random false 1059 .00001957581173 .00001957581173 .00001411265129 1.136019e-9
base seed1 true 1400 .5966881505 .5966881505 .00698801053 4.413855e-8
short true 80 .1847272855 .4146459347 .00944817974 .3392192510
narrow true 200 .00005946694884 .00005946694884 .00000008861132 8.567878e-8
higher Z true 1400 .7305551128 .7305551128 .02398581238 6.170190e-8
disconnected true 1400 .000002308242555 .000002308242567 .000002308236256 3.938725e-9
refine true 1400 .6437228620 .6437228620 .02066699967 9.646730e-8
```
All values normalized to each initial total H. Maximum sampled relative H error 1.28036205e-4; max cut ledger discrepancy 3.55183172e-5; mobile absolute J discrepancy 1.97944696e-15. Refinement difference 1.20298247e-5, but length also increased, not a pure timestep repeat (end energy <4e-165 in original base). Fixed sine bound base 3.17640120e-5; measured .0000196884. All assertions passed. Short lead has reflected/inward flux with maximum end energy fraction .0248380. Long lead end energy negligible for tested window. Narrow-band lead at same low-frequency impedance suppressed far energy by >10^4 relative to base; depends on lead band as well as mobility. PCT87 viscous baseline seed0 at 60 periods .6586598344 heat fraction vs .6437108322 far energy here, comparable but different observables. Random profile time matched at 60 periods, not asymptotic. No claims about eventual escape in finite Hamiltonian chain; recurrence is possible and observed inward flux not necessarily a unique reflection marker. 
Physical discriminator: prepare near-nodal standing wave, compare free/locked contact and independently measured lead bandwidth at equal low-frequency impedance; monitor net energy flux beyond near-field and return time, not just local heat. Model chosen, ring truncated, prepared mode, two baseline seeds and one random profile, material choices not universal. Ordinary wave radiation and band filtering, not fundamental discovery; no arithmetic spectrum. No lab or independent replay. Manager audit: verify cut flux sign, impedance, fixed bound and scope of short-lead return. Next distinct test: derive and measure frequency-resolved outgoing energy transfer from unbiased broadband ring preparation, compare ordinary mode mixing and lead dispersion; avoid further near-dark prepared-mode sweeps. No schedule changes.
Replay (Python NumPy/Numba, executed in local container; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from numba import njit
@njit
def accel(q,p,theta,y,x,w,K,h,k,mass,mobile):
    n=len(w); b=np.empty((2,n)); d=0.; U=0.
    for i in range(n):
        j=i+1; b[0,i]=np.sqrt(2.)*np.cos(j*theta); b[1,i]=np.sqrt(2.)*np.sin(j*theta)
        U+=q[0,i]*b[0,i]+q[1,i]*b[1,i]; d+=j*(-q[0,i]*b[1,i]+q[1,i]*b[0,i])
    f=K*(y-U); aq=-w*w*q+f*b; ax=np.empty_like(x)
    ax[0]=k*(y-2*x[0]+x[1])/mass
    for i in range(1,len(x)-1): ax[i]=k*(x[i-1]-2*x[i]+x[i+1])/mass
    ax[-1]=k*(x[-2]-x[-1])/mass
    return aq, f*d if mobile else 0., -h*y-f+k*(x[0]-y),ax
@njit
def ledger(q,p,th,om,y,v,x,z,w,K,h,k,mass,cut):
    U=0.; J=om
    for i in range(len(w)):
        j=i+1; U+=np.sqrt(2.)*(q[0,i]*np.cos(j*th)+q[1,i]*np.sin(j*th)); J+=j*(q[0,i]*p[1,i]-q[1,i]*p[0,i])
    sine=.5*np.sum(p[1]**2+w*w*q[1]**2)
    core=.5*(np.sum(p*p+w*w*q*q)+om*om+v*v+h*y*y+K*(y-U)**2)
    chain=.5*mass*np.sum(z*z)+.5*k*(x[0]-y)**2+.5*k*np.sum((x[1:]-x[:-1])**2)
    far=.5*mass*np.sum(z[cut:]**2)+.5*k*np.sum((x[cut+1:]-x[cut:-1])**2)+.25*k*(x[cut]-x[cut-1])**2
    flux=-.5*k*(z[cut]+z[cut-1])*(x[cut]-x[cut-1])
    return core+chain,J,sine,chain,far,flux
@njit
def evolve(q,p,th,om,y,v,w,K,h,k,mass,mobile,L,T,dt,cut):
    x=np.zeros(L);z=np.zeros(L);N=int(np.ceil(T/dt));dt=T/N
    E0,J0,S0,C0,F0,fl=ledger(q,p,th,om,y,v,x,z,w,K,h,k,mass,cut)
    err=je=se=fe=peak=tail=integ=back=0.; midpoint=0.
    aq,at,ay,ax=accel(q,p,th,y,x,w,K,h,k,mass,mobile)
    for step in range(N):
        p+=.5*dt*aq;om+=.5*dt*at;v+=.5*dt*ay;z+=.5*dt*ax
        q+=dt*p;th+=dt*om;y+=dt*v;x+=dt*z
        aq,at,ay,ax=accel(q,p,th,y,x,w,K,h,k,mass,mobile)
        p+=.5*dt*aq;om+=.5*dt*at;v+=.5*dt*ay;z+=.5*dt*ax
        new=-.5*k*(z[cut]+z[cut-1])*(x[cut]-x[cut-1]);inc=.5*dt*(fl+new);integ+=inc;back+=max(0.,-inc);fl=new
        if step%25==0 or step==N-1:
            E,J,S,C,F,_=ledger(q,p,th,om,y,v,x,z,w,K,h,k,mass,cut)
            err=max(err,abs(E/E0-1));je=max(je,abs(J-J0));se=max(se,abs(S-S0)/E0);fe=max(fe,abs(F-F0-integ)/E0);peak=max(peak,F/E0)
            tail=max(tail,(.5*mass*z[-1]**2+.5*k*(x[-1]-x[-2])**2)/E0)
        if step==N//2: midpoint=ledger(q,p,th,om,y,v,x,z,w,K,h,k,mass,cut)[4]/E0
    E,J,S,C,F,_=ledger(q,p,th,om,y,v,x,z,w,K,h,k,mass,cut)
    return np.array([F/E0,C/E0,peak,midpoint,back/E0,err,je,se,fe,tail,(E0-S0)/E0])
def run(w,seed=0,mobile=True,K=.7,k=1.,mass=.0625,L=1400,cycles=60,dt=.01):
    rng=np.random.default_rng(seed);q=.001*rng.normal(size=(2,len(w)));p=.001*rng.normal(size=q.shape);q[1,1]+=.3
    om=-np.sum(np.arange(1,len(w)+1)*(q[0]*p[1]-q[1]*p[0])) if mobile else 0.
    y,v=.001*rng.normal(size=2)
    a=evolve(q,p,0.,om,y,v,w,K,.8,k,mass,mobile,L,cycles*2*np.pi/w[1],dt,10)
    assert a[5]<.003 and a[8]<.001, a
    if mobile: assert a[6]<1e-9,a
    else: assert a[7]<.003 and a[2]<=a[10]+.003,a
    if K==0: assert a[2]<.001,a
    return a
if __name__=='__main__':
    j=np.arange(1.,5.);base=np.sqrt(.6*j*j+.04*j**4); rng=np.random.default_rng(881205); random=base*rng.uniform(.8,1.2,4)
    rows=[]
    for name,w in [('base',base),('linear',.8*j),('power',.8*j**1.5),('random',random)]:
        for mobile in [True,False]:
            L=int(np.ceil(4*60*2*np.pi/w[1]))+200
            a=run(w,mobile=mobile,L=L);rows.append(a);print(name,mobile,L,a.tolist(),flush=True)
    for name,kw in [('base_seed1',dict(seed=1)),('short',dict(L=80)),('narrow_band',dict(k=.1,mass=.625,L=200)),('higher_Z',dict(k=2.,mass=.125)),('disconnect',dict(K=0.)),('refine',dict(dt=.005))]:
        a=run(base,**kw);rows.append(a);print(name,a.tolist(),flush=True)
    assert abs(rows[0][0]-rows[-1][0])<.015
    assert rows[0][0]>rows[1][0]+.05
    print('max errors',np.max(np.array(rows)[:,[5,8]],axis=0),'mobile J max',max(rows[i][6] for i in [0,2,4,6,8,9,10,11,12,13]),flush=True)
~~~
