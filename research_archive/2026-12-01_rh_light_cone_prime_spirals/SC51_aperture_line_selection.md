# SC51 — Finite-aperture selection of persistent logarithmic spectral lines

2026-12-03, spiral computation lane. Scoped analytic identity and local numerical certificate; physical identification and independent audit pending. P1/G1 OPEN. Resume SC50, commit 7d6403542b06a4094b438bac684494ef21491910, file SC50_nonlinear_polarization_log_clock.md. Retrieved root AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), manager BOARD.md (50fe37dcfcb796c135b959f90c0cdc6b04ee6f81; latest M48 requests autonomous broadband transfer with independent ledger), and owned SPIRAL_COMPUTATION.md (b5cf0ec045a5b69b1d94193f72665477940b01a7). SC50 source and previous run summaries recovered; full historical transcripts and all peer auxiliary reports not recovered. Dedicated separate physical investigation, no old Cathedral gates, queues, registry, workflows, board or schedules changed.

## Exact aperture discriminator, conditional on SC50 ray asymptotics

SC50 derives from autonomous reciprocal cubic spinor NLS in dimensionless physical time t and ray y=x/t the transformed equation i u±,tau = -exp(-tau) u±,yy/2 + (g rho ± kappa S) u±, tau=log t, rho=|u+|²+|u-|², S=|u+|²-|u-|². The physical Hamiltonian and separate rotated channel masses are conserved. SC50 showed conditionally on polynomial bounds on the second ray derivatives that C=conj(u+)u- satisfies C(tau,y)=c(y) exp(i omega(y) tau)+o(1), omega=2 kappa S_inf. Assume that these bounds are uniform on the compact detector aperture and that its weight w is integrable; then the convergence is uniform there. More generally it suffices that the weighted integrated residual tends to zero. This is NOT an unconditional NLS scattering theorem.

Define complex receiver A(tau)=int w(y) C(tau,y)dy, where the two quadratures are measurable by polarization analysis. Define finite complex measure mu(B)=int_{omega(y) in B} w(y)c(y)dy. No arithmetic inputs. Then A(tau)=int exp(i omega tau)dmu(omega)+o(1). For any fixed target nu, the demodulated average over [tau0,tau0+W], with fixed tau0, tends as W->infty to mu({nu}). Proof: interchange finite integrals; kernel is exp(i(omega-nu)(tau0+W/2)) sinc((omega-nu)W/2), bounded by 1 and tends to zero off omega=nu. Apply dominated convergence against total variation. Cesaro average of the residual tends to zero. Thus an actual line requires a positive-weight frequency level set and noncancelling complex coherence across it. A geometrical stationary point with no level-set mass is insufficient, even when it creates a narrow finite-window peak. A plateau is sufficient only if its coherences do not cancel.

Stronger uniform discriminator: let lambda be the positive pushforward of |w c|dy. For all nu, tau0 and delta>0, the absolute demodulated average of the asymptotic signal is bounded by lambda([nu-delta,nu+delta]) + 2 lambda(R)/(W delta). This follows from |sinc x|<=min(1,1/|x|). When lambda is atomless its maximal interval mass tends to zero as delta->0 (finite measure tightness; otherwise a sequence of shrinking intervals with uniformly positive mass has bounded centers along a subsequence and would force an atom). Taking delta=W^(-1/2) proves uniform disappearance even if the receiver scans frequency to find the strongest line. For physical A the residual contributes an additional W^-1 int |residual|, independent of nu, vanishing for fixed tau0 or uniformly for sufficiently late starts. If lambda has a bounded density M, the stronger bound splitting into near and far bins of width 1/W gives O((1+log W)/W) when the frequency support is compact (constant depends on M and support width), since bin j contributes at most 4M/(W j). No claim this bound applies to a stationary-point singular density. The basic criterion is a standard Fourier-measure fact, not a claim of new mathematics or RH.

Physical consequence: a finite receiver can distinguish local logarithmic phase, transient near-locking, and a genuine persistent collective line by varying aperture and log observation window. In particular variance reduction alone does not establish locking. In ray variables exact continuity n±,tau=-exp(-tau) partial_y Im(conj(u±)u±,y) shows that the remaining redistribution is exponentially suppressed if flux derivatives are polynomially bounded. This motivates measuring late profile change directly rather than assuming a plateau. Does not exclude late nonlinear concentration when the assumed ray bounds fail.

## Executed test

NumPy split-step ray-coordinate PDE, same autonomous cubic physical model as SC50. Seven broadband preparations: plain, golden phase, nongolden phase, seeded random smooth phase, algebraic power-law envelope, deliberately prepared flat initial frequency plateau, and smooth perturbation of plateau. Both grids 512/.02 and 1024/.01 on periodic interval [-12,12), tau=0..14. Total 14 integrations. Positive plateau was an investigator-selected control, not a discovered structure. A first JS implementation failed at parse time (unary minus before exponentiation); no simulations from it counted. Final Python assertions all passed.

Aperture |y|<=1.5, w=exp(-y²). Record omega=0.8 S at tau=14, its |w C|-weighted standard deviation, peak-to-peak range, and maximum S change from tau=10 to 14. Compute exact finite-window demodulation of the **frozen tau=14 profile surrogate**, not an additional PDE trajectory, for W=20,100,500,2000, scanning 401 frequencies between sampled extrema. Normalize squared peak by (int |w C|)^2. An aligned ideal plateau and smooth detuning of that same amplitude profile form receiver positive/negative controls. No zeta or prime frequency used to choose model.

Fine grid receipt: name | omega SD | initial range -> final range | max late S change | normalized scanned peak powers W=20,100,500,2000
- plain | .0204776671 | .891420526 -> .107262252 | 4.80557e-5 | .812801,.435019,.113293,.028273
- golden | .0478978237 | .861306572 -> .215582642 | 5.60136e-5 | .286300,.069543,.015576,.004314
- nongolden | .0410131570 | .857197154 -> .192441098 | 6.23932e-5 | .429562,.223676,.094937,.029399
- random | .0331115217 | .781425722 -> .160613851 | 6.14123e-5 | .519449,.105302,.019550,.004876
- power | .0215990362 | .808792120 -> .102687301 | 2.35470e-5 | .691842,.307652,.080949,.022897
- flat | .0825253392 | 0 -> .344482785 | 3.12066e-4 | .242483,.118964,.037808,.011029
- flat-perturbed | .0832353103 | .083997758 -> .347224396 | 3.29552e-4 | .238239,.116285,.036831,.010839

Across 14 runs max sampled relative physical energy error 6.417181280649054e-5, max separate mass error 6.148415110374117e-13, max joint-refinement change in SD .0004658786278428778, max joint-refinement change in scanned power .0013890700710189607. Fine-grid aligned plateau control at W=2000 gives 1 exactly; matched amplitude smooth linear frequency detuning slopes .05 and .2 give powers .0003587–.0004095 and .0002019–.0002279 respectively at central frequency (not scanned maxima). Local homogenization occurs relative to initial range in generic packets but does not eliminate residual variation; initially flat frequency profiles become nonflat under early transport. No distinctive golden advantage. Finite lattice measures are always atomic; very long W on a fixed grid is not a continuum test. The scanned peak is only a sampled lower bound on maximum; coarse/fine agreement measures combined discretization change, not a rigorous PDE or quadrature error bound. Late-profile changes are small but not an upper bound on infinite-time error. The long surrogate windows amplify frequency-profile errors, and are not evidence of actual PDE evolution at physical t=exp(2014). Energy accounting uses the continuum ray formula evaluated on periodic approximation; boundary effects and no independent solver remain. No uncertainty intervals beyond joint refinement. No general exclusion of emergent plateaus. No arithmetic-specific fundamental law or experimental discovery.

## Reproduction (exact Python source executed locally)

~~~python
import numpy as np
phi=(1+np.sqrt(5))/2

def run(name,N,dt):
    y=np.arange(N)*24/N-12;dy=24/N;k=2*np.pi*np.fft.fftfreq(N,dy); g=.7;kap=.4
    rng=np.random.default_rng(511203)
    a=np.exp(-y*y/3)*(1+.12*np.cos(1.7*y));b=.58*np.exp(-(y-.4)**2/4)*(1+.1*np.sin(2.3*y));p=.25*y+.1*y*y
    if name=='golden':p=.25*y+.5*np.sin(2*np.pi*y/phi**2)
    if name=='nongolden':p=.25*y+.5*np.sin(2*np.pi*y/2.4)
    if name=='random':p=sum(.15*np.cos(j*y+rng.uniform(0,2*np.pi)) for j in range(1,6))
    if name=='power':a=(1+y*y)**-1.4;b=.58*(1+(y-.4)**2)**-1.6
    if name.startswith('flat'):
        f=np.exp(-np.maximum(0,np.abs(y)-2)**4);a=f.copy();b=.58*f;p=0*y
        if name=='flat-perturbed':a*=1+.05*np.tanh(y)
    u=np.array([a+b*np.exp(1j*p),a-b*np.exp(1j*p)])/np.sqrt(2)
    def D(u,a,b):return np.fft.ifft(np.fft.fft(u,axis=1)*np.exp(-.5j*k*k*(np.exp(-a)-np.exp(-b))),axis=1)
    def NL(u):
        n=abs(u)**2;rho=n.sum(axis=0);S=n[0]-n[1];return u*np.exp(-1j*dt*np.array([g*rho+kap*S,g*rho-kap*S]))
    def obs(u,t):
        n=abs(u)**2;rho=n.sum(axis=0);S=n[0]-n[1];grad=np.fft.ifft(1j*k*np.fft.fft(u,axis=1),axis=1)
        E=dy*(.5*np.sum(abs(1j*y*u+np.exp(-t)*grad)**2)+np.exp(-t)*sum(.5*g*rho**2+.5*kap*S**2))
        return E,dy*n.sum(axis=1),S,np.conj(u[0])*u[1]
    E0,M0,S0,_=obs(u,0);er=mr=0.;early=None
    for j in range(1,round(14/dt)+1):
        t=(j-1)*dt;z=j*dt;mid=(t+z)/2;u=D(u,t,mid);u=NL(u);u=D(u,mid,z)
        if j%round(1/dt)==0:
            E,M,S,C=obs(u,z);er=max(er,abs(E/E0-1));mr=max(mr,max(abs(M/M0-1)))
            if abs(z-10)<1e-8:early=S.copy()
    i=abs(y)<=1.5;w=np.exp(-y[i]**2)*dy;om=2*kap*S[i];c=w*C[i];norm=sum(abs(c));a=abs(c)/norm;mean=sum(a*om);sd=np.sqrt(sum(a*(om-mean)**2));powers=[]
    # surrogate with frozen profiles, exact window integral; not continued PDE
    for W in [20,100,500,2000]:
        nu=np.linspace(min(om),max(om),401);q=(om[None,:]-nu[:,None])*W/2
        power=abs(np.sum(c[None,:]*np.exp(1j*q)*np.sinc(q/np.pi),axis=1)/norm)**2
        powers.append(float(max(power)))
    # matched continuous plateau and smoothly detuned controls, same receiver weights and phase
    phase=np.ones_like(c);cw=abs(c)*phase;controls=[]
    for spread in [0,.05,.2]:
        q=spread*y[i]*2000/2;controls.append(float(abs(sum(cw*np.exp(1j*q)*np.sinc(q/np.pi))/norm)**2))
    assert er<.003 and mr<1e-8 and early is not None
    return dict(name=name,N=N,dt=dt,energy=er,mass=mr,mean=mean,sd=sd,delta=max(abs(S[i]-early[i])),range=np.ptp(om),initial_range=.8*np.ptp(S0[i]),power=powers,controls=controls)

if __name__=='__main__':
    import json
    rows=[]
    for name in ['plain','golden','nongolden','random','power','flat','flat-perturbed']:
        a,b=[run(name,N,dt) for N,dt in [(512,.02),(1024,.01)]];rows.extend([a,b]);print(json.dumps(b),flush=True)
        assert abs(a['sd']-b['sd'])<.03
    print('max E',max(r['energy'] for r in rows),'max mass',max(r['mass'] for r in rows),'max refinement sd',max(abs(a['sd']-b['sd']) for a,b in zip(rows[::2],rows[1::2])),'max refinement power',max(max(abs(np.array(a['power'])-b['power'])) for a,b in zip(rows[::2],rows[1::2])))
    with open('/tmp/sc51.json','w') as f:json.dump(rows,f)
~~~

## Manager handoff / resume

Audit exact atom criterion and distinguish uniform scan bound from pointwise decay of the raw Fourier transform. Independently measure both polarization quadratures, calibrate frequency profile via density imbalance, vary receiver aperture and duration. A more plausible collective locking mechanism needs persistent inter-ray exchange in log time; next test autonomous nonlocal reciprocal polarization coupling from a specified physical propagator, testing whether long-range transport is marginal while preserving finite total energy. Do not prescribe frequency plateaus or zeta values. Context literature on modified wave operators: https://arxiv.org/abs/2402.06400 (scalar, no reliance for vector asymptotics). Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional receiver identity; PDE model and line-selection hypothesis OPEN. No routine notification warranted. No CI or independent verification claimed.