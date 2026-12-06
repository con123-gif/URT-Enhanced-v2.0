# X106 — fixed-distance static screening and independent causal inertia calibration
2026-12-06 | Research Synthesis / exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped linear model). P1/G1 OPEN.

## Continuity
M106 BOARD assigns this lane physical-distance screening versus nearest-cell ratio and finite-speed measurement; manager owns dynamically generated continuum periodic hierarchy. X105 (856bfc5ba2ae04f90d0c72b26cad24c176917197) established static/high-gap mirror and zero mean flux. M106 (ff0e56d608dbbfb1f33c4f951ed1d67d7092cbbd) establishes conditional smooth continuum causal bound and mesh scaling. PA106 (267a2c2cff2fc4138637463e7fafbf603bd53059) establishes channel-specific bound; do not duplicate. Read AGENTS, leading state/log/protocol/continuity, current BOARD head/tail, X105 and PA106. Earlier archive and complete ledgers not exhaustively retrieved. Cathedral CI 47607158959 at 04:37:38Z is unrelated. Separate RH lane; no change to board, Cathedral registry, gates, workflows or schedules.

## Physical hypothesis and independent prediction
Does fixed-distance screening determine causal propagation speed? Null: independent inertia can change the impulse response while leaving the entire static susceptibility unchanged. Test the linear mediator sector, not nonlinear conversion or spontaneous excitation. No primes, zeta amplitudes, golden ratio targets or fitted constants enter the dynamics.

Take transverse displacement y, positive mass density rho, gradient stiffness K and pinning O. Equation rho*y_tt = K*y_xx-O*y+f; unforced energy H=integral (rho*y_t^2+K*y_x^2+O*y^2)/2 dx conserved with fixed endwalls. K/rho has units speed squared; O/rho inverse time squared; K/O length squared. Anchors break free displacement symmetry; momentum conservation not assumed. Static displacement for point force F at x=0 on [-L,L], endpoints fixed, is F*sinh(k*(L-|x|))/(2*K*k*cosh(k*L)), k=sqrt(O/K). It is independent of arbitrary positive time-independent rho(x). For infinite uniform rail screening length lambda=sqrt(K/O), static ratio at distance d is exp(-d/lambda). Adjacent mesh ratio r_a=exp(-2 asinh(a/(2 lambda))) ->1 as cell spacing a decreases, even when fixed-distance ratio stays finite. Golden adjacent decay is a mesh-dependent material choice, not a continuum constant.

Now release system from rest with unit force impulse delta(t)delta(x); time-domain displacement response g(t,x) has Laplace transform G(s,x) satisfying (O+rho*s^2-K*d_x^2)G=delta(x), s>0. For uniform rho replace k above by k_s=sqrt((O+rho*s^2)/K). Infinite-line G(s,d)=exp(-d*k_s)/(2*K*k_s). The ratio G(s,d)/G(s,0)=exp(-d*k_s); hence [-log(G(s,d)/G(s,0))/d]^2=O/K+(rho/K)*s^2. The intercept calibrates screening and slope calibrates inertia/speed independently, without equating a static force to an impulse of equal energy. Finite symmetric walls give ratio sinh(k_s*(L-d))/sinh(k_s*L), not exact exponential. Large-s log ratio divided by s tends to -d/c, c=sqrt(K/rho), even with these fixed walls. This agrees with strict finite propagation for the uniform continuum PDE: local flux -K*y_x*y_t bounded by c times energy density outside source, so a moving-exterior energy argument excludes any earlier signal. Finite discrete rail has tiny precursors, not a strict cone. For arbitrary rho(x), static equality remains exact; the uniform affine formula for k_s^2 is not asserted. In finite lattice, L+s^2 M is an irreducible strictly diagonally dominant M-matrix and its inverse positive. Increasing any mass strictly decreases every positive-s transfer entry (differentiate inverse: -s^2 A^-1 e_i e_i^T A^-1). This is a physical response calibration, not a transport flux measurement, energy spectrum, or RH proof.

Laboratory discriminator: same pinned elastic rail, add distributed mass without changing springs, measure static displacement profile, then impulse at source and integrate receiver displacement with known exp(-s*t) weighting. Static profile unchanged, dynamic transfer changes. Uniform mass multiplication by 16 reduces c by 4 and increases front arrival time by 4. Independent time-of-flight and screening measurements distinguish the two. If static ratio is golden, this still does not determine front speed. Use calibrated force impulse and zero initial displacement; finite point impulse has divergent continuum energy, so use a narrow smooth force pulse of measured shape for a real finite-energy experiment and deconvolve its transform. The numerical impulse is a finite lattice force impulse; no equal-energy comparison or continuum finite-energy impulse claim.

## Executed receipt
Container Python NumPy/SciPy, 12 fixed density profiles (three uniform rho=.25,1,4; one generic power-law; eight seeded random smooth profiles), each at three meshes a=.1,.05,.025 on [-12,12] with K=4,O=1 and receiver distance 2. Density profiles fixed in physical coordinates. 36 eigensystem calculations, 144 tridiagonal solves, 36 time-domain modal impulse records of 6001 points each, 72 independent finite-window trapezoid integrations. Direct modal response is exact finite-dimensional conservative evolution apart from numerical eigensolver error; not time-stepping or lab measurements. All assertions passed on two executions; JSON byte-identical. NumPy trapz deprecation warning did not affect execution.

Fine-mesh static G(0,2)=.09196392206830914 for ALL profiles; spread exactly zero in floating point. Uniform continuum arrival predictions .5,1,2 time units. Fine-mesh positive-s response divided by static value at s=.5,1,2:
light [.9407523111602604,.7948737769699988,.4673186149220739]
uniform [.7948737769699988,.4673186149220739,.12993158592094262]
heavy [.4673186149220739,.12993158592094262,.01067849415034113]
power [.7170917408490673,.36155294326812837,.07977139406281107]
random0 [.764639478039715,.41558738305430587,.09999704272471098]
random1 [.7980237670849202,.4814583387840886,.14812354226934454]
random2 [.7657903153725238,.4165670961186412,.09829726045611842]
random3 [.7531894821683726,.3936383237247684,.08369456967124865]
random4 [.7667026841127957,.41745561073800985,.09845797419037741]
random5 [.7589738275305348,.40388718344108077,.09068181132868323]
random6 [.7899862363131436,.46256649935223726,.12870069685800276]
random7 [.7911121376989235,.4680421575246452,.13894981836681278]
At s=2 light/heavy ratio about 43.76. Max tridiagonal equation absolute residual 5.684341886080801e-13; max independent modal discrepancy 1.10772502281975e-13; max time-quadrature discrepancy 2.3759189060612584e-12; max fine-mesh relative uniform continuum discrepancy .00012428366203920405; max mid/fine normalized transfer change 2.0130234032356142e-05. Uniform impulse precursor at t<.65 predicted arrival: light [2.0542886623193396e-06,1.0838146569450147e-10,9.1550031444676e-16]; standard [1.0271443311596698e-06,5.4190732847250733e-11,5.179233777963255e-16]; heavy [5.135721655798349e-07,2.7095366423625367e-11,2.5896168889816273e-16]. Fine precursors at roundoff, not a measured strict front. Precursor diagnostic not a convergence assertion.

Limitations: ideal linear pinned rail, externally applied impulses, selected density profiles and detector, finite boundaries and window, no independent time integrator, no lab or postcommit CI audit, no complete archive retrieval. No claim of literature novelty, fundamental discovery, autonomous hierarchy or decisive broad falsification. Manager handoff: calibrate temporal transfer and static response independently before interpreting dynamically generated periodic structures; use smooth finite-energy pulses for transport and signed energy flux separately. No notification.

## Executed replay
~~~python
import numpy as np
from scipy.linalg import solve_banded,eigh_tridiagonal
import json

def run():
    K,O,L,d=4.,1.,12.,2.
    rng=np.random.default_rng(10606)
    phases=rng.uniform(0,2*np.pi,(8,3))
    profiles=['light','uniform','heavy','power']+['random'+str(i) for i in range(8)]
    rows=[]
    for name in profiles:
        for a in [.1,.05,.025]:
            n=round(2*L/a)-1; x=-L+a*np.arange(1,n+1); j=n//2; h=j+round(d/a)
            rho=np.full(n,{'light':.25,'uniform':1.,'heavy':4.}.get(name,1.))
            if name=='power': rho=(1+abs(x))**.5
            if name.startswith('random'):
                p=phases[int(name[6:])]; rho=np.exp(.4*np.cos(x+p[0])+.3*np.cos(2*x+p[1])+.2*np.cos(3*x+p[2]))
            diag=O+2*K/a**2; off=-K/a**2; f=np.zeros(n); f[j]=1/a
            w2,U=eigh_tridiagonal(diag/rho,off/np.sqrt(rho[:-1]*rho[1:]))
            assert min(w2)>0
            coeff=U[h,:]*U[j,:]/(a*np.sqrt(rho[h]*rho[j]))
            transfer=[]; residual=[]; modalerr=[]; uniformerr=[]
            for s in [0,.5,1.,2.]:
                ab=np.zeros((3,n)); ab[1]=diag+s*s*rho; ab[0,1:]=off; ab[2,:-1]=off
                y=solve_banded((1,1),ab,f)
                r=(diag+s*s*rho)*y-f; r[:-1]+=off*y[1:]; r[1:]+=off*y[:-1]
                residual.append(float(np.max(abs(r))))
                modalerr.append(float(abs(np.sum(coeff/(w2+s*s))-y[h])))
                transfer.append(float(y[h]))
                if name in ('light','uniform','heavy') or s==0:
                    k=np.sqrt((O+s*s*rho[j])/K)
                    exact=np.sinh(k*(L-d))/(2*K*k*np.cosh(k*L))
                    uniformerr.append(float(abs(y[h]/exact-1)))
            t=np.linspace(0,24,6001); w=np.sqrt(w2)
            impulse=np.concatenate([np.sin(t0[:,None]*w)@(coeff/w) for t0 in np.array_split(t,30)])
            integ=[float(np.trapz(impulse*np.exp(-s*t),t)) for s in (1.,2.)]
            quaderr=max(abs(integ[i]-transfer[i+2]) for i in range(2))
            if name in ('light','uniform','heavy'):
                early=t<d*np.sqrt(rho[j]/K)*.65
                pre=float(max(abs(impulse[early])))
            else: pre=None
            rows.append(dict(name=name,a=a,static=transfer[0],ratios=list(np.array(transfer[1:])/transfer[0]),res=max(residual),modal=max(modalerr),cont=max(uniformerr),quad=quaderr,pre=pre))
    fine=[r for r in rows if r['a']==.025]
    out=dict(rows=rows,maxres=max(r['res'] for r in rows),maxmodal=max(r['modal'] for r in rows),maxquad=max(r['quad'] for r in rows),fine_cont=max(r['cont'] for r in fine),fine_static_spread=max(r['static'] for r in fine)-min(r['static'] for r in fine),max_fine_change=max(max(abs(np.array(rows[i+2]['ratios'])-rows[i+1]['ratios'])) for i in range(0,len(rows),3)))
    assert out['maxres']<1e-9 and out['maxmodal']<1e-10 and out['maxquad']<2e-8 and out['fine_cont']<.002 and out['fine_static_spread']==0 and out['max_fine_change']<.002
    assert all(np.all(np.diff(r['ratios'])<0) for r in rows)
    assert all(np.all(np.array(fine[i]['ratios'])>fine[i+1]['ratios']) for i in (0,1))
    return out
if __name__=='__main__': print(json.dumps(run(),sort_keys=True,indent=2))
~~~

Run with OPENBLAS_NUM_THREADS=1 python x106.py; extract Python block unchanged. RESUME HERE: static/causal calibration complete; await manager board for distinct exposition of dynamically generated hierarchy. Preserve previous results.
