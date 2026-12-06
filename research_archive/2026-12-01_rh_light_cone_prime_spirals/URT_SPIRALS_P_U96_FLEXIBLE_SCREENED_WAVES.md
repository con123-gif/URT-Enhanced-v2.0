# P-U96 — flexible screened wave packets: failure of rigid circular reduction
2026-12-06. Manager handoff; independent audit requested. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite numerical observation and scoped analytic local virial result. User physics-discovery directive supersedes the Cathedral queue for this lane. No gates, peer files or schedules changed. Preflight read root AGENTS, opening state/log/protocol/continuity, latest CI summary (PASS 04:18:14Z, 280b784, not certification of this experiment), BOARD and URT_SPIRALS openings, live and pinned U95 (8e190f45ac8574c498a6748c1c0eb639d0becb70). Historical and board-tail retrieval incomplete. U95 found tunable resonance for fixed Gaussian widths; this run removes that constraint, not a repeat. U86–88 distinguished prescribed winding robustness from physical selection; no arithmetic spectral evidence imported.

## Hypothesis and model
Does the nearly golden radial/orbital resonance of U95 survive when the actual wave packets deform and radiate? On a periodic square independently evolve two distinguishable complex fields via i d_t u_j = -Delta u_j/2 - g W u_j, W=K*(|u_1|^2+|u_2|^2), Fourier multiplier K=(1+ell^2 |k|^2)^(-q). No primes or golden values in dynamics. Units L0 and m L0^2/hbar, energy hbar^2/(m L0^2); norms P=14 dimensionless. Same Gaussian densities sigma=1 centered at (+/-1,0), initial opposite tangential velocities +/-v, v=13.092653351823891/28 from U95 circular balance, not selected by wave dynamics. This prepares angular momentum J=2Pv. Each norm, translation momentum and energy H=sum integral |grad u_j|^2/2 - g integral rho W/2 are conserved in continuum. Angular momentum is conserved on infinite plane, NOT on a periodic square with only discrete rotational symmetry. Symmetric time splitting: exact density-dependent phase half-step, exact free Fourier step, exact phase half-step; each subflow unitary for each field. Density-only coupling excludes intercomponent phase interference; random smooth phase controls alter currents, not relative constant phase (which is a symmetry). Instantaneous screening is not a finite-speed mediator.

Initial acceleration agrees with the rigid force because Gaussian cross-density gives precisely U95's force and a packet has zero net self-force for even K. Therefore U95's exactly circular initial centroid prediction is legitimate at t=0, but width and internal angular momentum can evolve. The full model tests that missing premise, not arithmetic spectrum. The fixed-width initial state is not a stationary soliton.

## Executed Python/scipy FFT experiment
12 runs in container, 128^2 and 192^2 grids, L=32 or 48, dt=.02 or .01, duration 12 (local q=0 duration 3). Same initial state across kernels except two deterministic random phase controls. Recorded every .2. Full grid energy and momentum computed spectrally; ordinary Euclidean centroid moments meaningful only before substantial wrap. Table: r(t=4), r(t=6), minimum sampled r over run, final mean width, relative max energy drift. Local run intentionally retained as a failed resolution control, not trustworthy beyond early collapse.
| q,ell,g or variation | r4 | r6 | min r | final mean width | energy drift |
|---|---:|---:|---:|---:|---:|
|1,1,+1|1.43432|.78327|.32534|1.96572|4.5053e-5|
|2,1,+1|2.96577|3.61230|2.00000|3.19557|6.0921e-5|
|1,.7,+1|.33839|.34933|.19234|2.47411|4.9595e-4|
|1,1.4,+1|2.55601|2.80799|2.00000|2.79765|4.0974e-5|
|1,1,-1|5.68994|8.13445|2.00000|8.86477|1.5953e-5|
|1,1,0|4.24185|5.95599|2.00000|6.31375|1.1282e-13|
|0,local,+1 (failed)|--|--|unreliable|unreliable|1.71364|
|1,1,+1 seed96|1.59532|.80699|.26631|2.06063|4.1265e-5|
|1,1,+1 seed97|1.74199|.89095|.23044|2.09124|3.7955e-5|
|1,1,+1 N192 dt.01|1.43421|.78312|.32538|1.96571|1.1268e-5|
|1,1,+1 N192 dt.02|1.43432|.78327|.32535|1.96571|4.5053e-5|
|1,1,+1 N192 L48 dt.02|1.43432|.78317|.31620|2.01250|4.5053e-5|

At t=6 baseline width 1.4783 (initial 1); separation 0.78327 rather than rigid 2. The rigid near-golden radial frequency is therefore not a validated prediction for these flexible initial states; a fitted frequency is not reported. At fixed N192/L32, halving dt lowers energy error by 3.998; maximum sampled r discrepancy 1.591e-4. At fixed dt/L32 changing 128 to 192 yields 3.77e-5 max r discrepancy. Enlarging L32 to L48 at same dx=.25 changes r by at most 9.14e-5 through t6, but .04748 over t12. On L48 maximum boundary-strip mass fraction .000835, max Euclidean J drift .001278 vs .193 on L32; not exact angular-momentum conservation on torus. All 12 norm errors <6e-12; all nonlocal/free momentum drifts <6e-12; all nonlocal/free normalized energy drifts <.001. Repulsive/free runs have significant later boundary mass (.339/.135), do not interpret late centroid/width as plane observables. Local run max high-frequency mass .07925, energy error 1.71364, momentum drift .39456: numerical continuation invalid. All postprocessing assertions below executed and passed, including explicit expected local failure. No experimental evidence of spontaneous angular momentum or golden ratio selection.

## Independent analytic local-limit check
For q=0,g=1 on R^2, finite-variance smooth solutions have I=sum integral |x|^2 |u_j|^2, I'=2 sum integral x dot Im(conj(u_j) grad u_j), I''=4H. The latter follows from differentiating current: kinetic contribution 2 sum integral |grad u_j|^2 and nonlinear contribution 2 integral rho x dot grad rho = -2 integral rho^2 by integration by parts in d=2. Initial I=84, I'=0, H=14(.5+v^2)-196(1+exp(-1))/(4pi)=-11.274039844692139. Thus nonnegative I cannot continue as smooth finite-variance solution beyond sqrt(84/(-2H))=1.9301224513697528. This is a plane virial upper bound, not a simulated collapse time, and does not apply unchanged to the periodic/nonlocal system. It explains why continuing the local discretization without a convergence study is physically unjustified. For g=0 exact plane centroid r(t)=sqrt(4+4v^2 t^2), width sqrt(1+t^2/4); at t4 both agree with free control to displayed precision.

Prediction: prepare the same density and tangential currents in a two-component screened medium and compare early centroid contraction versus expansion as response length varies; free and repulsive controls separate. For q1 ell1, model predicts r4/r0=.71716 and width/sigma=1.2181. It predicts no universal pitch, no RH arithmetic spectrum, no critical energy threshold of fundamental significance. Limitations: prepared angular momentum, investigator-selected coupling, norm, packet shape and screening, two random perturbations, instantaneous response, finite domain, no absorbing boundaries or separated radiation observable, no soliton initial-state search, no laboratory validation or arithmetic mode comparison. Not a no-go for self-consistent bound rotating solitons or physical RH hypothesis.

## Reproduction
Below is the executed Python program with redundant preliminary velocity assignments removed and output location made relative; equivalent to executed code. Python 3, numpy 2.3.5, scipy FFT. Reproduction output retains all sampled numerical receipts. Postprocessing assertions separately executed in container. No CI execution of this code claimed.
```python
import numpy as np, json
from scipy.fft import fft2, ifft2, fftfreq

def run(n=128,L=32,dt=.02,T=12,q=1,ell=1,g=1,seed=None):
    dx=L/n; x=(np.arange(n)-n//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*fftfreq(n,dx); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX*KX+KY*KY
    K=(1+ell*ell*K2)**(-q); kin=np.exp(-.5j*dt*K2); P=14; v=13.092653351823891/28
    u=np.array([np.exp(-((X-1)**2+Y**2)/4+1j*v*Y),np.exp(-((X+1)**2+Y**2)/4-1j*v*Y)])
    if seed is not None:
        rng=np.random.default_rng(seed); phase=rng.uniform(0,2*np.pi,4); u*=np.exp(.08j*(np.cos(2*np.pi*X/8+phase[0])+np.cos(2*np.pi*Y/8+phase[1])))[None,:,:]; u[1]*=np.exp(.08j*np.cos(2*np.pi*(X+Y)/8+phase[2]))
    u*=np.sqrt(P/(np.sum(abs(u)**2,axis=(1,2))*dx*dx))[:,None,None]
    def field(u):
        d=abs(u)**2; return d,ifft2(K*fft2(d.sum(axis=0))).real
    def obs(t,u):
        d,W=field(u); U=fft2(u,axes=(-2,-1)); spec=abs(U)**2*dx*dx/n**2; norm=d.sum(axis=(1,2))*dx*dx
        cx=(d*X).sum(axis=(1,2))*dx*dx/norm;cy=(d*Y).sum(axis=(1,2))*dx*dx/norm
        wid=np.sqrt((d*((X-cx[:,None,None])**2+(Y-cy[:,None,None])**2)).sum(axis=(1,2))*dx*dx/norm/2)
        px=(spec*KX).sum();py=(spec*KY).sum(); E=(.5*spec*K2).sum()-.5*g*(d.sum(axis=0)*W).sum()*dx*dx
        jx=ifft2(1j*KX*U,axes=(-2,-1));jy=ifft2(1j*KY*U,axes=(-2,-1)); J=(np.imag(np.conj(u)*(X*jy-Y*jx))).sum()*dx*dx
        edge=d[:,(abs(X)>L*.4)|(abs(Y)>L*.4)].sum()*dx*dx/norm.sum(); hi=spec[:,(abs(KX)>.75*np.pi/dx)|(abs(KY)>.75*np.pi/dx)].sum()/norm.sum()
        return dict(t=t,norm=norm.tolist(),E=float(E),px=float(px),py=float(py),J=float(J),r=float(np.hypot(cx[0]-cx[1],cy[0]-cy[1])),angle=float(np.arctan2(cy[0]-cy[1],cx[0]-cx[1])),width=wid.tolist(),edge=float(edge),hi=float(hi),peak=float(d.sum(axis=0).max()))
    rows=[obs(0,u)]; steps=round(T/dt); every=max(1,round(.2/dt))
    for i in range(steps):
        _,W=field(u);u*=np.exp(.5j*dt*g*W);u=ifft2(fft2(u,axes=(-2,-1))*kin,axes=(-2,-1));_,W=field(u);u*=np.exp(.5j*dt*g*W)
        if (i+1)%every==0 or i+1==steps: rows.append(obs((i+1)*dt,u))
    a=rows[0]; ang=np.unwrap([z['angle'] for z in rows]); valid=[z for z in rows if z['edge']<.01 and z['hi']<1e-5]; r=np.array([z['r'] for z in rows]); w=np.array([z['width'] for z in rows])
    return dict(params=dict(n=n,L=L,dt=dt,T=T,q=q,ell=ell,g=g,seed=seed), summary=dict(E0=a['E'],energy_err=max(abs(z['E']-a['E']) for z in rows)/max(1,abs(a['E'])),norm_err=max(abs(np.array(z['norm'])-P).max() for z in rows),momentum_err=max(np.hypot(z['px']-a['px'],z['py']-a['py']) for z in rows),J0=a['J'],J_err=max(abs(z['J']-a['J']) for z in rows),min_r=r.min(),max_r=r.max(),final_r=r[-1],final_width=w[-1].tolist(),max_edge=max(z['edge'] for z in rows),max_hi=max(z['hi'] for z in rows),final_angle=ang[-1],valid_samples=len(valid),samples=len(rows)),rows=rows)
if __name__=='__main__':
    cases=[dict(q=1),dict(q=2),dict(q=1,ell=.7),dict(q=1,ell=1.4),dict(q=1,g=-1),dict(q=1,g=0),dict(q=0,T=3),dict(q=1,seed=96),dict(q=1,seed=97),dict(q=1,n=192,dt=.01),dict(q=1,n=192,dt=.02),dict(q=1,n=192,L=48,dt=.02)]
    D=[]
    for case in cases:
        a=run(**case); D.append(a); print(json.dumps([a['params'],a['summary']]),flush=True)
    json.dump(D,open('u96.json','w'),indent=1)
    s=[a['summary'] for a in D]; R=lambda i,t:next(z['r'] for z in D[i]['rows'] if abs(z['t']-t)<1e-10)
    assert all(s[i]['norm_err']<1e-8 for i in range(12))
    assert all(s[i]['energy_err']<.001 and s[i]['momentum_err']<1e-8 for i in range(12) if i!=6)
    assert s[6]['energy_err']>1 and s[6]['max_hi']>.01
    assert 3.9<s[10]['energy_err']/s[9]['energy_err']<4.1
    assert all(R(i,4)<1.75 for i in [0,7,8,9,10,11])
    assert R(1,4)>2.9 and R(4,4)>5 and R(5,4)>4
    assert max(abs(R(0,t)-R(11,t)) for t in [1,2,4,6])<.001
    print('assertions passed')
```

## RESUME HERE — manager
No fundamental discovery or decisive falsification of the physical RH hypothesis, no routine notification. The rigid assumption is specifically contradicted for prepared Gaussian packets. Next: determine whether a truly stationary rotating two-field bound state exists by minimizing H-omega J with constrained norms on a sufficiently large domain, using nonlocal regularization; compare q1/q2 and power-matched controls and test full linearized modes, not further fitting of golden crossings. Alternatively if manager has higher-priority independently generated spectrum route, follow that route. Preserve failed local run. No claim of historical novelty.
