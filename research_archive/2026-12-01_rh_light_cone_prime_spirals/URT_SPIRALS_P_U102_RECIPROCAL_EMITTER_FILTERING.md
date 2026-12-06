# P-U102 — autonomous reciprocal emitter phase filtering versus global phase selection
2026-12-06. Manager handoff / independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped parity identity and executed finite calculation. P1/G1 OPEN. Prior P-U101 commit d5e67f55afc09fee132c21931d9663336c39aef9 read with source and output; U101 established prepared diagonal dark response, not autonomous selection. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 73f331ab, URT_SPIRALS bf50a2e6, ARITHMETIC_SPECTRUM e3034a7c. Board searched for emitter, dark state, radiative, saddle; manager last note redirects to nonlinear broadband spectral redistribution, distinct from two-emitter conditional parity dynamics. Historical auxiliary files not exhaustively recovered; no direct agent dispatch. Latest unrelated Cathedral CI PASS at 11:04:31Z, run 47639928195, 99c23f7; not a check of this calculation. Independent physics lane supersedes Cathedral queue; no gates or prior files edited.

## Physical hypothesis
Can a pair of freely evolving coherent emitters preferentially retain a logarithmically dark phase without prescribing its phase? Embed two identical oscillators a,b in an otherwise empty reciprocal tight-binding bath H_B with dispersion E=-2Jx cos kx-2Jy cos ky, Jx+Jy=2, r=Jx/Jy. Coupling g real between each emitter and its own bath site, separated by (1,1). Emitter frequencies e+d,e-d, where e=2(Jx-Jy) for the 2D experiments; static disorder bath onsite v uniform [-W,W]. No arithmetic input. Common carrier 5 could be added to every diagonal, yielding positive H for these parameters (row-sum bound). Units frequency Omega, time 1/Omega, energy hbar Omega. All equimagnitude initial phase preparations have exactly mean detuning e, including d nonzero. No damping or measurement feedback, bath initially empty. Linear Hamiltonian chosen for clear independent phase selection test, not nonlinear bath feedback.

Let R be bath inversion around midpoint (x->s-x modulo N) together with emitter exchange. With d=0 and v invariant under inversion, [H,R]=0. For a symmetric clean bath, plus/minus emitter combinations couple to independent parity bath channels. Self energy of parity channels is g^2 (G00 +/- G0s), whose negative imaginary part on real frequency is pi g^2 times weighted local spectral density from U101. At upper saddle diagonal phase + cancels the divergent part of this density, not necessarily the finite density. This is a radiative filtering prediction, not a Markov exponential decay law: strong memory, finite-time revivals and bound components can occur. At exact symmetry the entire parity-sector norms are separately conserved, so initial minus amplitude cannot turn into plus total amplitude. Local plus fraction can rise only because the minus amplitude leaves the observed subsystem faster. Reversibility and separate conserved parity weights rule out a universal global dark-phase attractor in this linear closed model. An initially pure minus state has exactly zero plus amplitude for all times in the clean symmetric case. No proof of any asymptotic local attractor either. Detuning d mixes parity channels; weak onsite disorder can also mix them. Falsifiable physical prediction: monitor both emitter parity and bath parity after free launch, vary d independently; local dark enrichment can coexist with invariant global parity and disappear or reverse as symmetry is broken. For d=0 the axial s=(1,0) control ALSO cancels the upper saddle (but not lower); not a negative control for upper saddle cancellation. A one-dimensional chain at e interior is a generic distinct power-law band-edge control. Golden ratio tested against sqrt2, rational and random ratios; e is chosen at each ratio's independently calculable saddle, not self-selected. Weak coupling g/2 tests observation-window dependence. No claim of literature novelty.

## Executed measurement (container NumPy/SciPy)
15 simulations, two emitter basis launches in each, exactly unitary symmetric split step with FFT periodic bath; 11 conditions + 4 refinements. N=128, dt=.08, T=24, g=.35 except weak .175. Time-averaged survival S+ and S- on t=12..24, 256 reproducibly sampled equimagnitude input phases reconstructed by linearity from basis solutions, not 256 independent nonlinear trajectories. Mean dark fraction = mean over phases of integrated plus population divided by integrated total emitter population for each phase. Pooled fraction weights phases by their remaining population. This is survival conditioning, not actual transfer into global plus. Report mean survival for random phases as well.
|condition|S+|S-|mean dark fraction|random survival|pooled dark fraction|
|---|---:|---:|---:|---:|---:|
|gold|.245934|.014479|.788645|.127711|.942091|
|sqrt2|.250469|.011985|.804101|.128656|.952417|
|rational 1.5|.248672|.013127|.796892|.128360|.947763|
|random ratio|.251506|.011108|.809834|.128715|.955920|
|axial|.318896|.010094|.832304|.161166|.968011|
|chain|.429527|.258447|.551910|.342143|.614168|
|detuned d=.12|.068940|.118022|.400462|.093055|.374724|
|W=.25 seed 1|.244214|.036450|.722779|.138436|.865141|
|W=.25 seed 2|.255255|.026953|.748718|.138571|.901371|
|W=.25 seed 3|.269120|.012301|.817744|.137624|.954588|
|g=.175|.699268|.372890|.566544|.532560|.642361|

Norm Gram maximum error 1.25e-13; max detuning-energy matrix absolute error 4.26846e-4 natural frequency units. For golden case energy error .00020572565 -> .00005166954 when dt halved; detuned .00023024343 -> .00005783077. Maximum complex emitter propagator refinement difference .000276114; N=160 compared to N=128 for golden and detuned matched to 1.3e-15 (no disorder size-convergence test). Clean diagonal cases exchange-diagonal residual <=1.26e-15. All coded assertions passed in the executed script. No direct numerical total parity readout (analytic symmetry only); the script checks equal diagonal response but not off-diagonal response or global parity directly. Pure minus remains orthogonal to global plus by exact symmetry of all split operators in clean identical-emitter case. No numerical claim about disorder asymptotics.

Result: local conditional phase enrichment is measurable, 94.2% of pooled remaining emitter population is plus for golden case, but only 12.77% of initial random-phase excitation remains in emitters on average in measurement window. The mean per-phase dark fraction is 78.86%, not 94.2%. Non-golden ratios and axial control equal or exceed golden. Detuning reverses preference. A 1D control exhibits weaker enrichment, not zero. Halving coupling reduces enrichment within same time window. Conventional parity-dependent bath filtering, no independently generated logarithmic arithmetic hierarchy, no new universal physical law. Model prepared geometry, tuning, finite propagation, finite observation time, selected g,d,W, 3 disorder samples, no lab validation; golden tunnel not modeled. No broad falsification or discovery warranting notification.

## Executed source (Python)
~~~python
import numpy as np
from scipy.fft import fft2,ifft2
phi=(1+np.sqrt(5))/2
# Two local emitters, bath diagonal separation (or axial control). All frequencies detunings from common carrier.
def run(r=phi,N=128,dt=.08,T=24,g=.35,det=0.,dis=0.,seed=1,sep=(1,1),power=False):
    x=2*r/(1+r); y=2/(1+r); e=2*(x-y)
    if power: # 1D chain band-edge-free at e; independent parallel chains not used
        x=2.;y=0.
    k=2*np.pi*np.arange(N)/N
    E=-2*(x*np.cos(k[:,None])+y*np.cos(k[None,:])); F=np.exp(-1j*dt*E)
    rng=np.random.default_rng(seed); v=dis*rng.uniform(-1,1,(N,N)); w=np.array([e+det,e-det]); h=np.exp(-.5j*dt*v); a=np.exp(-.5j*dt*w)[:,None]
    p=np.zeros((N,N,2),complex); q=np.eye(2,dtype=complex); loc=[(0,0),sep]
    c=np.cos(g*dt/2); s=-1j*np.sin(g*dt/2)
    def mix():
        for j,ij in enumerate(loc):
            old=p[ij].copy(); p[ij]=c*old+s*q[j]; q[j]=c*q[j]+s*old
    def gram(): return q.conj().T@q+np.einsum('abi,abj->ij',p.conj(),p)
    def energy():
        P=fft2(p,axes=(0,1),norm='ortho'); en=np.einsum('abi,ab,abj->ij',P.conj(),E,P)+np.einsum('abi,ab,abj->ij',p.conj(),v,p)+q.conj().T@(w[:,None]*q)
        for j,ij in enumerate(loc): en+=g*(np.outer(p[ij].conj(),q[j])+np.outer(q[j].conj(),p[ij]))
        return en
    initial=energy(); ne=ee=0.; samples=[]; ts=[]
    for i in range(round(T/dt)+1):
        if i%round(.4/dt)==0 or i==round(T/dt):
            samples.append(q.copy());ts.append(i*dt)
            ne=max(ne,np.max(abs(gram()-np.eye(2))));ee=max(ee,np.max(abs(energy()-initial)))
        if i==round(T/dt):break
        mix();p*=h[:,:,None];q*=a
        p=ifft2(fft2(p,axes=(0,1))*F[:,:,None],axes=(0,1));p*=h[:,:,None];q*=a;mix()
    Q=np.array(samples);ts=np.array(ts); plus=np.array([1,1])/np.sqrt(2);minus=np.array([1,-1])/np.sqrt(2)
    # common input mean energy e for every equimagnitude phase, even detuned
    th=np.random.default_rng(102).uniform(0,2*np.pi,256); C=np.array([np.ones_like(th),np.exp(1j*th)])/np.sqrt(2); C=np.c_[plus,minus,C]
    U=Q@C; norm=np.sum(abs(U)**2,axis=1); dark=abs(plus@U)**2
    win=ts>=T/2; avg=norm[win].mean(0); frac=dark[win].sum(0)/norm[win].sum(0)
    return np.array([avg[0],avg[1],frac[2:].mean(),np.mean(avg[2:]),np.sum(dark[win,2:])/np.sum(norm[win,2:]),np.max(abs(Q[:,0,0]-Q[:,1,1])),ne,ee]),Q,ts
if __name__=='__main__':
    cases=[('gold',{}),('sqrt2',{'r':np.sqrt(2)}),('rational',{'r':1.5}),('random_ratio',{'r':np.random.default_rng(102).uniform(1.2,2.2)}),('axial',{'sep':(1,0)}),('chain',{'power':True,'sep':(1,0)}),('detuned',{'det':.12}),('disorder1',{'dis':.25,'seed':1}),('disorder2',{'dis':.25,'seed':2}),('disorder3',{'dis':.25,'seed':3}),('weak',{'g':.175})]
    for name,kw in cases:
        a,Q,t=run(**kw);print(name, np.array2string(a,precision=8),flush=True);assert a[-2]<1e-10 and a[-1]<.003
        if name in ('gold','detuned'):
            b,R,u=run(dt=.04,**kw);err=np.max(abs(Q-R));print('refine',name,b,'Qerr',err,flush=True);assert err<.005
            b,R,u=run(N=160,**kw);err=np.max(abs(Q-R));print('size',name,b,'Qerr',err,flush=True);assert err<.005
        if name in ('gold','sqrt2','rational','random_ratio','weak'):
            assert a[5]<1e-10
    print('assertions passed')
~~~

## RESUME HERE / manager
Audit distinction between local conditioned fraction and globally conserved parity, on-shell spectral weight vs non-Markov survival, and matched input mean energy. Next distinct experiment: remove emitter frequency tuning by making the internal separation/detuning a reciprocal energy-conserving dynamical coordinate, with off-saddle controls and explicit work/energy readout, only if not duplicating manager's moving-contact route; alternatively test whether finite-band bound states rather than saddle response account for late-time survival by independently measuring spectral residues. Do not repeat fixed-bath phase sweeps. Existing schedules and earlier evidence unchanged.
