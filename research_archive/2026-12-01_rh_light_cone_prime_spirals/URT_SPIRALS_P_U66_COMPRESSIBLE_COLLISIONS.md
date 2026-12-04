# P-U66 — finite-core compressible vortex collisions
2026-12-04. P1 OPEN, independent physics lane. Follow U65 blob 6ebdc544; U64 commit 01ef3e30; manager M73 BOARD a46a1b62. Read root AGENTS, research state, log, protocol and continuity excerpts; latest Cathedral CI 47403520725 PASS for eb072c5, not a replay of this experiment. No changes to gates, prior files, schedules, or other lanes. Manager handoff here.

Hypothesis: finite-core collisions can convert vortex energy into waves and generate extra vortex pairs/daughter scales without prescribing an arithmetic or golden ladder. Test standard dimensionless two-dimensional Gross–Pitaevskii dynamics i psi_t = -Laplace psi/2 + g(|psi|^2-1)psi, g=1 or 0 free dispersion, in a periodic box L=32. Units: background density n0, time hbar/(g_phys n0), length hbar/sqrt(m g_phys n0), energy hbar^2 n0/m in two dimensions. Conserved norm, energy integral [|grad psi|^2/2 + g(|psi|^2-1)^2/2], and momentum. No zeta, prime, golden or RH inputs. Standard vortex dipoles initially separated horizontally, approaching from opposite directions, with three impact parameters; core profile tanh distance and smooth phase taper chosen by investigator, not relaxed exact travelling solutions. Outward-going control reverses all charges (same initial continuum energy); random low-wavenumber phase control has matched total norm and energy, not matched microscopic spectra or momentum. Free control uses same initial wavefunction but drops interaction energy. Split-step Fourier Strang scheme, two space resolutions with concurrent time refinement plus fixed-resolution half-step for head-on case. Count signed plaquette phase windings; count is not individual daughter lineage. Measure compressible kinetic energy via longitudinal Fourier projection of sqrt(rho)*velocity (velocity = phase gradient), transverse and amplitude-gradient contributions. Parseval energy budget; density zeros treated with a tiny numerical cutoff. Compare power-law vs exponential fits of log shell energies at peak compressible energy using ten predetermined shells, not an inertial range or proof of a cascade.

Independent physical prediction: linearization about uniform psi=1 gives Bogoliubov omega^2=g k^2+k^4/4, so emitted weak sound has an ordinary dispersive branch and no imposed logarithmic frequency ladder. This run measures spatial energy, not omega(k) directly. Vortex dynamics/annihilation in GP are established, initial profile matters: https://doi.org/10.1103/PhysRevB.88.134522. No novelty claimed for this mechanism.

## Executed receipt
Python/NumPy container: 13 completed runs on 64 and 128 grids, T=18, sampled every .2. Earlier JS attempt timed out (no result), and a pilot N=128 dt=.02 offset 1.5 failed energy guard (7.32392% drift). Retained as numerical warning; reduced dt to .01 rather than relaxing guard. The accepted run passed energy, norm, neutrality, nonnegative amplitude energy, and matched-random-energy assertions. Max normalized energy deviation .000126034 (random 64), max norm deviation 7.02e-14; max absolute momentum deviation 8.09e-7 (offset 3 at 64; momentum measured but not asserted). Head-on 128 energy deviation .000000626478 at dt=.01 and .000000156568 at dt=.005, fourfold convergence. Peak longitudinal fraction stable to reported four digits (.1310), final .1161/.1162.

Table: N, dt, case, offset, peak/min/final pairs, peak longitudinal E fraction, final fraction, power-law fit (slope, log RMSE), exponential fit (slope, log RMSE). Fractions normalized to each case's own initial total energy.

|N|dt|case|offset|pairs max/min/end|peak fraction|final fraction|power slope/RMSE|exponential slope/RMSE|
|---|---|---|---|---|---|---|---|---|
|64|.04|collision|0|2/2/2|.1388|.1141|-1.8408/.6677|-1.5317/.6783|
|64|.04|collision|1.5|2/2/2|.0717|.0583|-1.4263/.6000|-1.3053/.5240|
|64|.04|collision|3|2/2/2|.0731|.0473|-1.5353/.5293|-1.3657/.4645|
|64|.04|out|0|2/2/2|.0649|.0649|-2.0389/.5118|-1.7245/.4990|
|64|.04|random|0|0/0/0|.9936|.3926|-47.8296/16.9882|-34.8236/20.4026|
|64|.04|free|0|2/0/0|.6024|.4162|-2.1991/.4310|-1.8513/.4255|
|128|.01|collision|0|2/2/2|.1310|.1161|-2.2807/.3571|-1.9425/.3077|
|128|.01|collision|1.5|2/2/2|.0669|.0587|-1.5322/.6340|-1.3681/.5775|
|128|.01|collision|3|2/2/2|.0727|.0482|-1.5466/.5349|-1.3805/.4657|
|128|.01|out|0|2/2/2|.0670|.0668|-1.5663/.4415|-1.3769/.3774|
|128|.01|random|0|0/0/0|.9936|.3927|-48.1171/16.9565|-35.0794/20.3886|
|128|.01|free|0|2/0/0|.6033|.4162|-2.1982/.4321|-1.8500/.4273|
|128|.005|collision|0|2/2/2|.1310|.1162|-2.2807/.3571|-1.9425/.3077|

No extra sampled vortex pairs in the tested interacting trajectories; head-on collision produces about twice the outward control peak longitudinal fraction; off-axis results similar to outward control. Random initial phase is almost entirely compressible by construction so its peak at initial time is not evidence of superior sound generation. No evidence of daughter cascade; no trajectory lineage or spatial approach check, so cannot certify that all offsets actually collided. The free control loses its phase singularities but is not a superfluid with sound. Exponential spatial spectral fits often slightly better than power laws; this is not exponential mode counting or a logarithmic frequency ladder. Random spectral fits are ill-conditioned because some bins start nearly empty. Limited finite grid and time, one random seed, imposed starting vortices, approximate initial profiles, possible periodic returning sound, lack of matched microscopic spectra, nonrelativistic equation, no direct golden tunnel or prime spectral test. No laboratory validation or universal law. Independent audit pending. No CI registration or replay.

## Reproduction
Save as u66.py, run OPENBLAS_NUM_THREADS=1 python u66.py > u66_results.json.
~~~python
import numpy as np, json

def run(N,dt,kind,b=0,seed=17,T=18):
    L=32.; dx=L/N; g=0 if kind=='free' else 1
    X,Y=np.meshgrid((np.arange(N)+.5)*dx-L/2,(np.arange(N)+.5)*dx-L/2)
    k=2*np.pi*np.fft.fftfreq(N,dx); KX,KY=np.meshgrid(k,k); K2=KX*KX+KY*KY
    w=np.clip((15-np.hypot(X,Y))/4,0,1); w=w*w*(3-2*w)
    vort=[(-4,b/2+1.5,1),(-4,b/2-1.5,-1),(4,-b/2+1.5,-1),(4,-b/2-1.5,1)]
    amp=np.ones_like(X); phase=np.zeros_like(X)
    for x,y,s in vort:
        amp*=np.tanh(np.hypot(X-x,Y-y)); phase+=s*np.arctan2(Y-y,X-x)*(-1 if kind=='out' else 1)
    z=(1+w*(amp-1))*np.exp(1j*w*np.angle(np.exp(1j*phase)))
    def energy(z,full=False):
        f=np.fft.fft2(z); rho=abs(z)**2; spec=abs(f)**2*dx*dx/N**2
        kin=float(np.sum(K2*spec)/2); pot=float(g*dx*dx*np.sum((rho-1)**2)/2); norm=float(dx*dx*rho.sum())
        a=dict(E=kin+pot,kin=kin,pot=pot,norm=norm,px=float(np.sum(KX*spec)),py=float(np.sum(KY*spec)))
        if full:
            u,v=[np.fft.fft2(np.imag(z.conj()*np.fft.ifft2(1j*K*f))/np.maximum(abs(z),1e-12)) for K in (KX,KY)]
            div=abs(KX*u+KY*v)**2/np.where(K2>0,K2,np.inf)*dx*dx/(2*N*N)
            long=float(div.sum()); flow=float((abs(u)**2+abs(v)**2).sum()*dx*dx/(2*N*N)); a.update(long=long,trans=flow-long,amp=kin-flow)
            a['bins']=np.bincount(np.floor(np.sqrt(K2)*L/(2*np.pi)).astype(int).ravel(),weights=div.ravel(),minlength=12).tolist()
        return a
    target=energy(z)
    if kind=='random':
        rng=np.random.default_rng(seed); p=sum(np.cos(2*np.pi/L*(i*X+j*Y)+a) for i,j,a in zip(rng.integers(-3,4,12),rng.integers(-3,4,12),rng.uniform(0,2*np.pi,12)))/np.sqrt(6)
        r=np.sqrt(target['norm']/L**2); lo,hi=0.,3.
        assert energy(r*np.exp(1j*hi*p))['E']>target['E']
        for _ in range(45):
            mid=(lo+hi)/2
            if energy(r*np.exp(1j*mid*p))['E']<target['E']: lo=mid
            else: hi=mid
        z=r*np.exp(1j*(lo+hi)/2*p)
    def count(z):
        a=np.roll(z,-1,axis=1); c=np.roll(z,-1,axis=0); d=np.roll(a,-1,axis=0)
        q=np.rint((np.angle(a*z.conj())+np.angle(d*a.conj())+np.angle(c*d.conj())+np.angle(z*c.conj()))/(2*np.pi)).astype(int)
        assert q.sum()==0
        return int(np.maximum(q,0).sum())
    start=energy(z,True); err=ne=pe=0.; rows=[]; U=np.exp(-.5j*dt*K2)
    for s in range(round(T/dt)+1):
        if s%round(.2/dt)==0:
            a=energy(z,True); assert a['amp']>=-1e-7
            err=max(err,abs(a['E']/start['E']-1)); ne=max(ne,abs(a['norm']/start['norm']-1)); pe=max(pe,np.hypot(a['px']-start['px'],a['py']-start['py']))
            rows.append(dict(t=s*dt,pairs=count(z),**a))
        if s==round(T/dt): break
        z*=np.exp(-.5j*dt*g*(abs(z)**2-1)); z=np.fft.ifft2(U*np.fft.fft2(z)); z*=np.exp(-.5j*dt*g*(abs(z)**2-1))
    assert err<.03 and ne<1e-8, (N,dt,kind,b,err,ne)
    if kind=='random': assert abs(start['E']/target['E']-1)<1e-8
    peak=max(rows,key=lambda a:a['long']); x=(np.arange(2,12)+.5)*2*np.pi/L; y=np.log(np.array(peak['bins'][2:12])+1e-30)
    def fit(x):
        p=np.polyfit(x,y,1); return [float(p[0]),float(np.sqrt(np.mean((y-np.polyval(p,x))**2)))]
    return dict(N=N,dt=dt,kind=kind,b=b,initial={k:v for k,v in start.items() if k!='bins'},energy_error=err,norm_error=ne,momentum_error=pe,peak_pairs=max(a['pairs'] for a in rows),min_pairs=min(a['pairs'] for a in rows),final_pairs=rows[-1]['pairs'],peak_long=peak['long']/start['E'],peak_t=peak['t'],final_long=rows[-1]['long']/start['E'],power=fit(np.log(x)),exponential=fit(x),series=[{k:v for k,v in a.items() if k!='bins'} for a in rows[::5]])

if __name__=='__main__':
    rows=[run(N,dt,kind,b) for N,dt in [(64,.04),(128,.01)] for kind,b in [('collision',0),('collision',1.5),('collision',3),('out',0),('random',0),('free',0)]]+[run(128,.005,'collision')]
    print(json.dumps(rows,indent=2))
~~~

RESUME HERE: measure sound dispersion using independent weak-wave calibration and actual post-collision density space-time Fourier spectra; verify close approaches by tracking core positions, and test whether narrow persistent logarithmic modes survive random impact geometry. Do not repeat collision-count sweeps without new observable. No notification.
