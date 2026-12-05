# X100 — Geometry memory is not a wave carrier
2026-12-05 | Synthesis lane | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (separable null theorem and finite coupled experiment). P1/G1 OPEN.

## Continuity
Read current BOARD tail M100, previous X99 at 49f57ecf0619f2792951175fab6f175659b0a406, root AGENTS, leading research state/log/protocol/continuity and CI summary (22:47:29Z PASS at 5507a2d, not this checkpoint). Board is 1.55 MB; earlier material not exhaustively audited. Manager assigns exposition of connected accessibility, flux, first passage, stationarity, spectral concentration versus carrier; this is a null and distinct observable comparison, not a second manager, flux sweep or manuscript. X99 finite-window virial diagnostic is not a stationary spectrum. No gate, schedule, registry, peer file or board edits.

## Hypothesis / exact null discriminator
Can slow geometric occupancy memory imply low-frequency wave carriers? M100 reciprocal Hamiltonian H=p²/2+V(x)+sum_j(v_j²+k_j(x)q_j²)/2, V=(x²-1)²/4. Units as M100: x,q scaled by ell, energy E0, mass m, time ell sqrt(m/E0). E=.35 above saddle .25, d=2. No zeta or prime input.

For constant k_j=b_j, the energy surface is connected but geometry energy e=p²/2+V is separately conserved. For e<1/4 almost every geometric trajectory is confined to its initial well; for e>1/4 almost every trajectory crosses periodically and spends equal times in both wells by reflection symmetry. Separatrix has zero microcanonical weight. Stationary centered normalized occupancy A=(1_{x<0}-.5)/.5 has zero-frequency spectral atom exactly P(e<1/4), since the mean ergodic projection equals +1/-1 on the trapped set and zero elsewhere. This is a persistent geometric invariant, not slow mixing. In the same trajectories every q_j has spectral support only at ±sqrt(b_j) (assuming nonzero ensemble variance) and no zero atom. Thus geometry memory and carrier frequency selection are distinct even at the same total energy and on a connected energy surface.

Microcanonical convolution: geometry DOS g(e)=sqrt(2) integral_{V<e} dx/sqrt(e-V(x)); oscillator DOS proportional to (E-e)^(d-1) for d harmonic coordinates. Therefore atom = integral_0^.25 g(e)(E-e)^(d-1) de / integral_0^E same. Set u=1+2sqrt(e), l=1-2sqrt(e); complete elliptic K parameter convention. For e<.25, g=4sqrt(2/u)K(1-l/u); for e>.25, g=4sqrt(2/(u-l))K(u/(u-l)). This follows by factoring 4(e-V)=(u-x²)(x²-l) and substituting x²=u-(u-l)sin²(theta) below barrier, x=sqrt(u)sin(theta) above. Integrable logarithmic singularity at e=.25. Numerical quadrature gives atom .8976490246934681.

For any stationary centered observable B with nonzero variance, normalized mean-square time average R_B(T)=E[(integral_0^T B(t)dt/T)^2]/E[B²]=integral sinc²(omega T/2)dnu_B; tends to the zero atom by bounded convergence. This is not a sharp spectral band or FFT. For flat q_1, R=sinc²(T/2) with b_1=1, independently of geometric memory. For interacting controls the finite values do not establish a zero atom or mixing. A physically discriminating measurement is simultaneous occupancy and displacement time-average variance, normalized by independently measured stationary variances, while monitoring total energy; geometry memory alone is not a carrier measurement.

## Executed experiment and receipt
Python NumPy/SciPy local container; 2048 independent microcanonical samples per profile, identical seed for refinement, 3 profiles, 2 timesteps, 12288 trajectory integrations, 147456000 trajectory steps in successful run. First run dt=.02,.01 failed the preregistered .001 energy-drift assertion; refined to .01,.005 without relaxing it. All final assertions passed. Profiles flat, generic quadratic, and seeded random coefficients in quadratic profile; b=[1,2]. E=.35, T=20,80. Approximate inverse CDF grid 40001; no independent grid refinement. Table fine dt=.005; uncertainties are sample standard errors conditional on approximate preparation, not rigorous bounds.

| profile | R_A(20) | R_A(80) | R_q(20) | R_q(80) | any crossing at 80 | max sampled energy residual |
|---|---:|---:|---:|---:|---:|---:|
| flat | .8949823730 | .8927231383 | .0029794387 | .00034910664 | .107421875 | .000019054414 |
| power | .9058177853 | .8979603099 | .0076657236 | .00021680962 | .09228515625 | .000085228137 |
| random | .8959669704 | .8886344926 | .0054531441 | .00028095899 | .0986328125 | .000032035915 |

Fine occupancy SE at 80: .0068347812,.0215023267,.0183915338. Fine q SE at 80: 8.6942e-6,1.4886e-5,1.5374e-5. Flat sampled trapped .892578125, no trapped trajectory crossed at either resolution, analytic atom .8976490247. Flat carrier analytic R at 20=.00295958969093304, 80=.0003469960136997024. Max absolute flat path-average q discrepancy at either resolution 3.4356762e-6. Max sampled energy residual across all final runs .00034123636492000564, max A refinement .0003237609584639811, max q refinement 1.8789021723433124e-6. Interacting initial e<.25 labels not invariants. No frequency band or permanent trapping inferred for interacting controls. Coupling profiles, energy, window, seed chosen by investigator; ideal stationary ensemble, no autonomous equilibration, no independent integrator or lab validation. Standard classical dynamics; no arithmetic spectrum or new fundamental discovery. The separable example exactly rejects the inference from occupancy spectral concentration to universal carrier selection, not the broader RH physical-law hypothesis.

## Replay (save as x100.py; Python with NumPy/SciPy)
~~~python
import numpy as np
from scipy.integrate import quad,cumulative_trapezoid
from scipy.special import ellipk
E=.35; d=2; N=2048; seed=1001205; b=np.array([1.,2.]); U=np.sqrt(1+2*np.sqrt(E))
def V(x):return (x*x-1)**2/4
def dos(e):
    u=1+2*np.sqrt(e); l=1-2*np.sqrt(e)
    if e<.25:return 4*np.sqrt(2/u)*ellipk(1-l/u)
    return 4*np.sqrt(2/(u-l))*ellipk(u/(u-l))
def w(e):return (E-e)**(d-1)*dos(e)
trap=quad(w,0,.25,epsabs=1e-10)[0]; through=quad(w,.25,E,epsabs=1e-10)[0]; atom=trap/(trap+through)
print('flat atom',atom,flush=True)
def run(kind,dt):
    r=np.random.default_rng(seed); a={'flat':np.zeros(d),'power':np.array([.2,.7]),'random':np.random.default_rng(712).uniform(.1,.8,d)}[kind]
    def k(x):return b*(1+a*(x[:,None]+2)**2)
    def den(x):return np.maximum(E-V(x),0)**(d-.5)/np.sqrt(np.prod(k(x),axis=1))
    grid=np.linspace(-U,U,40001); den0=den(grid); cdf=cumulative_trapezoid(den0,grid,initial=0); norm=cdf[-1]; cdf/=norm
    piL=np.interp(0,grid,cdf); varA=piL*(1-piL); varq=np.trapezoid(den0*2*np.maximum(E-V(grid),0)/(2*d+1)/k(grid)[:,0],grid)/norm
    x=np.interp(r.random(N),cdf,grid); z=r.normal(size=(N,2*d+1)); z*=np.sqrt(2*np.maximum(E-V(x),0))[:,None]/np.linalg.norm(z,axis=1)[:,None]
    p=z[:,0].copy(); v=z[:,1:d+1].copy(); q=z[:,d+1:]/np.sqrt(k(x)); e0=p*p/2+V(x); trapped=e0<.25
    q0=q[:,0].copy(); v0=v[:,0].copy(); initial_side=x<0
    def force():return x*(1-x*x)-(q*q*b*a*(x[:,None]+2)).sum(axis=1),-k(x)*q
    f,g=force(); sa=np.zeros(N);sq=np.zeros(N);err=0.; cross=np.zeros(N,int); rows=[]
    for j in range(round(80/dt)):
        old=x.copy(); oldq=q[:,0].copy(); p+=dt*f/2;v+=dt*g/2;x+=dt*p;q+=dt*v;f,g=force();p+=dt*f/2;v+=dt*g/2
        sa+=dt*((old<0).astype(float)+(x<0).astype(float))/2;sq+=dt*(oldq+q[:,0])/2
        cross+=(old<0)!=(x<0)
        if j%100==0 or j==round(80/dt)-1:
            H=(p*p+(v*v+k(x)*q*q).sum(axis=1))/2+V(x);err=max(err,np.max(abs(H/E-1)))
        t=(j+1)*dt
        if j+1 in [round(20/dt),round(80/dt)]:
            aa=(sa/t-piL)**2/varA; qq=(sq/t)**2/varq
            pred=(np.sin(t/2)/(t/2))**2
            exactq=(q0*np.sin(t)+v0*(1-np.cos(t)))/t
            qerr=np.max(abs(sq/t-exactq)) if kind=='flat' else None
            row=dict(T=t,A=float(aa.mean()),Ase=float(aa.std(ddof=1)/np.sqrt(N)),q=float(qq.mean()),qse=float(qq.std(ddof=1)/np.sqrt(N)),qpred=pred if kind=='flat' else None,qerr=qerr,crossed=float((cross>0).mean()))
            if kind=='flat':
                assert not np.any(cross[trapped]);assert row['A']>=trapped.mean()-1e-12; assert abs(row['q']-pred)<5*row['qse']+2e-5; assert qerr<.0002
            rows.append(row)
    assert err<.001, (kind,dt,err)
    return dict(kind=kind,dt=dt,a=a.tolist(),piL=piL,varq=varq,initial_trapped=float(trapped.mean()),err=err,rows=rows)
if __name__=='__main__':
    import json
    results=[run(kind,h) for kind in ['flat','power','random'] for h in [.01,.005]]
    for r in results: print(json.dumps(r),flush=True)
    assert abs(results[0]['initial_trapped']-atom)<5*np.sqrt(atom*(1-atom)/N)
    print('max energy',max(r['err'] for r in results),'max A refinement',max(abs(results[i]['rows'][j]['A']-results[i+1]['rows'][j]['A']) for i in [0,2,4] for j in [0,1]),'max q refinement',max(abs(results[i]['rows'][j]['q']-results[i+1]['rows'][j]['q']) for i in [0,2,4] for j in [0,1]),'steps',N*sum(round(80/r['dt']) for r in results))
~~~

## Resume
Manager: keep the exact occupancy atom null alongside M100's flux bound; neither determines the wave spectrum. Move to manager's independently specified open transport hierarchy, measure both transport and carrier on same autonomous trajectories; do not infer lines from slow geometric occupancy. No new schedule or role. Independent audit and post-commit CI pending.
