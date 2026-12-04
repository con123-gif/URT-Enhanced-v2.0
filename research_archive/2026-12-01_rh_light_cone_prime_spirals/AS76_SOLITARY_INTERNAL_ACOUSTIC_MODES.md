# AS76 — internal solitary-wave spectrum versus carrier and radiation (2026-12-04)

Manager handoff, arithmetic-spectrum lane. Resume AS75 aa6f3e9b15a595a0456946ec41200f0ba04cdb65: local nonlinear wave phase-frequency saturation is not an internal-mode spectrum. AS74 prescribed conversion channels; current experiment uses one field, no encoded prime, zeta, golden or logarithmic frequencies. Read root AGENTS, current state/log/protocol excerpts, continuity, CI summary PASS fc12041 (unrelated Cathedral checks), BOARD M71 tail (arithmetic lane assignment remains solitary receiver), arithmetic anchor opening, AS75 exact commit. No complete historical auxiliary archive search; no claim of literature novelty. Independent research directive takes precedence over unrelated Cathedral queue. No board, gates, registry, workflows or schedules changed.

Hypothesis: a self-localized conservative wave generates discrete internal modes; distinguish material-dependent modes from radiation and from the AS75 carrier frequency. Competing saturation, pure-power and random static material controls. Dimensionless coordinate y=sqrt(2mu)x, time tau=mu t, field psi/sqrt(mu) for cubic-quintic, b=h mu; pure power field psi/mu^(1/(2p)). Equation i psi_tau=-psi_yy + g(|psi|²)psi+V psi, g(A)=-A^p+b A² (b=0 or p=1). Q=int A dy and H=int [|psi_y|²-A^(p+1)/(p+1)+b A³/3+VA]dy are conserved for real time-independent V; physical frequency unit mu/t0. The charge and energy are rescaled quantities. Envelope model, not relativistic causal propagation or fundamental microscopic derivation. No external forcing after initial preparation.

Stationary psi=e^(i tau) f, f positive. Linearization in real u,v gives u_tau=Lminus v, v_tau=-Lplus u, Lminus=-d²+1+g(f²)+V, Lplus=Lminus+2 f² g'(f²). The phase mode Lminus f=0 is excluded; on its orthogonal complement the squared-frequency operator is Lminus^(1/2) Lplus Lminus^(1/2). This is a symmetric representation for the stable nonzero linear modes; negative squared eigenvalues imply linear instability, not oscillation. As |y|→∞, free radiation has Omega=1+k², threshold 1. A genuine localized mode below threshold should persist as box is expanded; near-threshold classification requires separate analysis. Exact translation zero in clean model is slightly negative in finite differences and shrinks on refinement; do not infer instability from it. Random controls prepared by inverse construction V=f''/f-1+f² to hold a randomly deformed stationary profile; some have real odd-sector instability, so they are controls for material specificity, not claimed stable waves.

For CQ, A=f²=4/[1+D cosh(2y)], D=sqrt(1-16b/3). A broad flat interior emerges as D→0. The width at half of limiting plateau A=4 is W=acosh(1/D), a logarithm of distance from saturation (not log primes). At b=3/16, A=4, g'(A)=1/2. Linearizing uniform wave independently gives Omega²=k²(k²+2A g'(A))=k²(k²+4), acoustic speed 2. A candidate free-surface acoustic cavity fundamental even density mode k≈pi/W predicts Omega W→2pi; boundary phase and finite-width corrections not derived, so this is a falsifiable asymptotic hypothesis, not theorem. Calculated products approach 2pi. This is ordinary geometric acoustics, not an arithmetic spectrum. Existing literature establishes internal envelope-soliton modes (Pelinovsky, Kivshar & Afanasjev, Physica D 116, 121–142, 1998; https://doi.org/10.1016/S0167-2789(97)00247-9 ; Afanasjev et al., Opt Lett 22, 1388, 1997, https://doi.org/10.1364/OL.22.001388). Only abstract/search excerpts consulted; no priority claim or claim of comprehensive literature verification.

## Executed sandbox Python/NumPy/SciPy results

76 finite-difference eigensolves (19 cases × 4 grids), 6 additional flat-top scan eigensolves, 20 initial split-step trajectories, 10 refined trajectories (each trajectory also computes its mode). Clean CQ parameters b=0,.05,.10,.15,.175,.185,.1874,.18749,.1874999, pure power p=.75,1.25,1.5,1.8, six randomized static profiles seed 0..5. Below are lowest positive even frequencies if .02<Omega<.99 (chosen diagnostic margin, not exclusion of all other possible modes), four columns (R,dx)=(20,.16),(30,.12),(30,.06),(45,.12).
 
| case | frequencies |
|---|---|
| CQ 0 to .1874 (7 cases) | none at all four grids |
| CQ .18749 | .936358,.936719,.937102,.936719 |
| CQ .1874999 | .746936,.747366,.747779,.747366 |
| power .75,1.25 | none |
| power 1.5 | .943025,.945372,.947566,.945372 |
| power 1.8 | .694328,.705477,.715546,.705477 |
| random seeds 0,1,2,3,5 | none |
| random seed 4 | .988465,.988196,.988887,.988078 (odd instability) |

At R=30 dx=.06 the two CQ localized modes have fractions .97487,.99821 within |y|<10. Cubic radiation control lowest positive even frequencies 1.006998,1.002928,1.003093,1.001191; corresponding central fractions .78189,.56533,.55735,.39407. Thus a finite-box oscillation above threshold does not establish a bound state. At fixed dx=.12 CQ frequencies unchanged to six decimals on R=30→45; pure-power modes are also box-insensitive but p=1.8 still has appreciable grid dependence, so no high-precision continuum claim.

Flat-top D scan, R45 dx=.1, rows D,W,Omega,Omega W:
1e-2,5.29829,.96002,5.08647
1e-3,7.60090,.77181,5.86645
1e-4,9.90349,.61681,6.10857
1e-5,12.20607,.50782,6.19849
1e-6,14.50866,.42990,6.23727
1e-7,16.81124,.37224,6.25782
Last product about 0.4% below 2pi; D near 1e-7 computed indirectly through b, precision loss in D possible. No fitted slope or arithmetic mapping. Material-dependent width explains the softening in this regime; ordinary powers also support internal modes, so saturation is not unique.

Initial nonlinear attempt T180,N2048,dt=.04/.02,eps=.005/.02 failed energy control, maximum normalized discrepancy 487.965 (CQ .1874999); even norm conservation did not detect numerical instability. All retained for diagnostics, not accepted evidence. Refined T100,N1024,dt=.005/.0025,eps=.005. This is a shorter horizon and coarser spatial FFT grid to avoid split-step high-k instability; temporal resolution improved but separate spatial time-simulation convergence not established. Perturbation uses predicted even mode (prepared, not spontaneous), charge renormalized. Observable integral f*u*(|psi|²-f²), peaks separated by sampled times; no free frequency fitting or arithmetic target. Fine/coarse measured frequencies identical at this peak resolution; cannot interpret as exact time-step convergence.

Fine results: case, predicted, measured, normalized max energy error, max relative Q error
CQ .18749,.9371015817,.9365181352,9.279e-10,9.930e-12
CQ .1874999,.7477791136,.7479982509,4.790e-10,9.441e-12
power 1.5,.9475662338,.9467813477,4.582e-7,1.136e-11
power 1.8,.7155462498,.7180783208,8.323e-7,1.131e-11
CQ 0 (finite box radiation),1.0030931871,1.0053096491,9.664e-8,1.146e-11
All final specified numerical assertions executed: max relative frequency discrepancy .0035386546094355875, max fine normalized energy discrepancy 8.322680657979475e-7, max fine relative Q discrepancy 1.1461276372415341e-11. Peak readout is a finite-time mode probe, not lifetime measurement; periodic radiation can return. No independent CI or laboratory validation. No exact finite-difference stationary correction; phase mode identified by overlap >.999, projection removes its discretization error only approximately. Random and generic power controls demonstrate material dependence. No arithmetic-template significance test: at most a few modes resolved, so no meaningful spacing statistics. No broad RH-as-physics falsification or substantial new fundamental discovery.

## Reproduction

Run the following Python with OPENBLAS_NUM_THREADS=1. Separate initial and refined trajectory outputs. Code equivalent to sandbox execution with print formatting consolidated and assertions included. Requires NumPy and SciPy.

~~~python
import numpy as np
from scipy.linalg import eigh,eigh_tridiagonal
from scipy.signal import find_peaks
import json

def profile(y,kind,z):
    if kind=='cq':
        b=z; A=4/(1+np.sqrt(1-16*b/3)*np.cosh(2*y))
        return np.sqrt(A), -A+b*A*A, -3*A+5*b*A*A, np.zeros_like(y)
    if kind=='power':
        p=z; A=(p+1)/np.cosh(p*y)**2
        return A**(1/(2*p)), -A, -(2*p+1)*A,np.zeros_like(y)
    rng=np.random.default_rng(int(z)); a=rng.uniform(-.10,.10,3); k=np.array([.4,.8,1.2])
    g=np.exp(-y*y/32); gp=-y*g/16; gpp=(y*y/256-1/16)*g
    c=np.sum(a[:,None]*np.cos(k[:,None]*y),axis=0)
    cp=np.sum(-a[:,None]*k[:,None]*np.sin(k[:,None]*y),axis=0)
    cpp=np.sum(-a[:,None]*k[:,None]**2*np.cos(k[:,None]*y),axis=0)
    l=g*c; lp=gp*c+g*cp; lpp=gpp*c+2*gp*cp+g*cpp
    f=np.sqrt(2)/np.cosh(y)*np.exp(l); A=f*f
    V=-1/np.cosh(y)**2+lpp+(-np.tanh(y)+lp)**2-1+A
    return f,V-A,V-3*A,V

def modes(kind,z,R,dx,vec=False):
    n=round(2*R/dx)-1; y=np.linspace(-R,R,n+2)[1:-1]; dx=y[1]-y[0]
    f,vm,vp,V=profile(y,kind,z)
    d=2/dx**2+1+vm; off=np.full(n-1,-1/dx**2)
    lm,U=eigh_tridiagonal(d,off)
    phase=abs(np.dot(U[:,0],f)/np.linalg.norm(f)); assert phase>.999
    U=U[:,1:]; lm0=lm[0]; lm=lm[1:]; assert lm.min()>0
    S=U*np.sqrt(lm); LP=(2/dx**2+1+vp)[:,None]*S
    LP[1:]+=off[:,None]*S[:-1]; LP[:-1]+=off[:,None]*S[1:]
    M=S.T@LP; M=(M+M.T)/2
    vals,W=eigh(M,subset_by_index=[0,min(15,n-2)]); mm=[]; us=[]
    for v,w in zip(vals,W.T):
        u=S@w; u/=np.linalg.norm(u)
        parity=np.dot(u,u[::-1]); loc=np.sum(u[abs(y)<10]**2)
        edge=np.sum(u[abs(y)>R/2]**2)
        mm.append([float(v),float(parity),float(loc),float(edge)]); us.append(u)
    row=dict(kind=kind,z=z,R=R,dx=dx,phase=phase,lm0=lm0,modes=mm)
    return (row,y,f,us) if vec else row

def evolve(kind,z,eps,dt,R=48,T=180,N=2048):
    row,y,f,us=modes(kind,z,30,.06,True)
    idx=next(i for i,(v,p,l,e) in enumerate(row['modes']) if v>.0004 and p>.99)
    pred=np.sqrt(row['modes'][idx][0]); u=us[idx]; u/=np.max(np.abs(u))
    x=(np.arange(N)-N/2)*2*R/N; dx=2*R/N; f,_,_,V=profile(x,kind,z)
    u=np.interp(x,y,u,left=0,right=0); u-=f*np.dot(f,u)/np.dot(f,f)
    psi=(f+eps*u).astype(complex); psi*=np.linalg.norm(f)/np.linalg.norm(psi)
    k=2*np.pi*np.fft.fftfreq(N,dx); half=np.exp(-.5j*dt*k*k)
    p=z if kind=='power' else 1; b=z if kind=='cq' else 0
    def energy(psi):
        A=abs(psi)**2
        return dx*(np.sum(abs(np.fft.ifft(1j*k*np.fft.fft(psi)))**2)+np.sum(-A**(p+1)/(p+1)+b*A**3/3+V*A))
    q0=dx*np.sum(abs(psi)**2); h0=energy(psi); t=[]; obs=[]; maxH=maxQ=0.
    for i in range(round(T/dt)+1):
        if i%round(.2/dt)==0:
            A=abs(psi)**2; t.append(i*dt); obs.append(dx*np.dot(f*u,A-f*f))
            maxQ=max(maxQ,abs(dx*np.sum(A)-q0)/q0)
            maxH=max(maxH,abs(energy(psi)-h0)/max(1,abs(h0)))
        if i==round(T/dt):break
        psi=np.fft.ifft(half*np.fft.fft(psi)); A=abs(psi)**2
        psi*=np.exp(-1j*dt*(-A**p+b*A*A+V))
        psi=np.fft.ifft(half*np.fft.fft(psi))
    t=np.array(t); obs=np.array(obs); peaks,_=find_peaks(obs,prominence=.05*np.ptp(obs))
    peaks=peaks[(t[peaks]>10)&(t[peaks]<T-10)]
    measured=2*np.pi/np.mean(np.diff(t[peaks])) if len(peaks)>3 else None
    return dict(kind=kind,z=z,eps=eps,dt=dt,pred=pred,measured=measured,npeaks=len(peaks),maxH=maxH,maxQ=maxQ,earlyRMS=np.std(obs[(t>10)&(t<50)]),lateRMS=np.std(obs[(t>T-50)&(t<T-10)]))

if __name__=='__main__':
    cases=[('cq',z) for z in (0,.05,.10,.15,.175,.185,.1874,.18749,.1874999)]+[('power',p) for p in (.75,1.25,1.5,1.8)]+[('random',s) for s in range(6)]
    s=[modes(k,z,R,dx) for k,z in cases for R,dx in [(20,.16),(30,.12),(30,.06),(45,.12)]]
    scan=[]
    for D in (1e-2,1e-3,1e-4,1e-5,1e-6,1e-7):
        b=3/16*(1-D*D); r=modes('cq',b,45,.10)
        scan.append([D,np.arccosh(1/D),r])
    cases=[('cq',.18749),('cq',.1874999),('power',1.5),('power',1.8),('cq',0)]
    initial=[evolve(k,z,e,dt) for k,z in cases for e in (.005,.02) for dt in (.04,.02)]
    d=[evolve(k,z,.005,dt,T=100,N=1024) for k,z in cases for dt in (.005,.0025)]
    f=[r for r in d if r['dt']==.0025]
    assert len(s)==76 and len(d)==10
    assert max(r['maxH'] for r in f)<1e-6 and max(r['maxQ'] for r in f)<2e-11
    assert max(abs(r['measured']/r['pred']-1) for r in f)<.004
    for kind,z in cases[:-1]:
        for r in s:
            if (r['kind'],r['z'])==(kind,z):
                assert any(.0004<v<.99**2 and p>.99 for v,p,l,e in r['modes'])
    assert all(not any(.0004<v<.99**2 and p>.99 for v,p,l,e in r['modes']) for r in s if (r['kind'],r['z'])==('cq',0))
    print(json.dumps(dict(spectra=s,scan=scan,initial=initial,refined=d),indent=2))
~~~

RESUME HERE: Do not extend static mode scans. Test whether two unprepared interacting localized waves can exchange conserved charge and thereby generate reproducible internal-mode ratios without imposed charge hierarchy. Compare against phase-randomized, power-law and saturating controls, measure both charge transfer and actual mode response; distinguish prepared mode identification from formation and finite periodic return from radiation. Manager may independently review AS76; no promotion of cavity asymptotic to theorem. No notification warranted.
