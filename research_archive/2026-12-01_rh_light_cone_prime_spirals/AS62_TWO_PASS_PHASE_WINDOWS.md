# AS62 — autonomous two-pass phase windows, algebraic rather than logarithmic detuning (2026-12-04)

Preflight: AGENTS, RESEARCH_PROTOCOL, CONTINUITY, RESEARCH_STATE and recent Cathedral log excerpts, Cathedral CI summary (PASS for dd6ba05, not AS62), current RH BOARD through M57, ARITHMETIC_SPECTRUM head/tail and AS61 full note at 28ec4cbf08bb2c639b1ae8770ebb303f1059c972. M57 explicitly retains lab-fixed local association/collision for this lane. AS61 established the exact uncoupled outer clock and first-pass linear response, with finite-coupling tests. AS60 scoped contact resonance obstruction remains intact. No edit of shared board, physical gates, registry or Cathedral queue; latest independent RH directive takes precedence. Full auxiliary and historical archive and literature not exhaustively recovered; not a claim of novelty.

Hypothesis: an autonomous reciprocal collision with coherent internal phase memory can generate discrete escape resonances without prescribing arithmetic frequencies. Distinguish resonance selection from a logarithmic frequency hierarchy. Same Hamiltonian, units and well as AS61: H=p²/2-sech²(x)+(P²+w²q²)/2+g q f(x). x in well widths a, energy V0, time a sqrt(mu/V0), mass-normalized internal q, dimensionless w=physical angular frequency times time unit. Initial q=P=0. Both forces derived from H; no prescribed pulse in nonlinear simulation. Finite sections +/-6. Baseline f=sech²x, w=1, g=.08. No zeta/prime inputs.

Two-pulse approximation (not exact for finite g): on the uncoupled zero-energy separatrix sinh(x)=sqrt(2)t, the complex oscillator variable wq+iP rotates as exp(-iwt). A single symmetric collision pulse deposits K=g² C, C=|integral f(asinh(sqrt(2)t))exp(iwt)dt|²/2; baseline C=pi² exp(-sqrt(2)w)/4. First-pass negative translational energy is approximately -delta=E-K for incident E<K. AS61 exact uncoupled center-to-center return time T=pi/sqrt(2delta); for symmetric f the reverse pulse is the same in time. If the pulses are treated as isolated translates, superposition of the two complex kick amplitudes gives Q2=2K(1+cos(wT)). Destructive interference returns oscillator energy to the translation coordinate, allowing second-pass exit when Q2<E. Constructive interference retains it and forces another turn. Thus proposed window centers satisfy wT approximately (2j+1)pi, detuning delta approximately w²/[2(2j+1)²]. Test both odd and even half-cycle counts n, E=K-1/(2n²), not fitted resonance positions. This prediction is algebraic in window index, not logarithmic. Exact uncoupled tail clock and linear superposition for prescribed pulses; finite reciprocal orbit and detuning-to-window prediction are approximations only. No uniform approximation at arbitrarily large n or rigorous infinite window count.

Intervention: at first turn (fixed x and p=0), complete square H_osc+H_int=(P²+w²(q+g f(x)/w²)²)/2 -g² f(x)²/(2w²). Rotation of (w(q+g f/w²),P) preserves total H exactly; changes phase and can alter subsequent motion. It is an externally imposed diagnostic, not autonomous dynamics. Leading pulse approximation changes cos(wT) to cos(wT-theta). The physical autonomous baseline has no intervention.

Executed in container Python/SciPy: 61 complete two-stage trajectories (plus an initial 13-case exploratory run reproduced by the final baseline), 13 baseline n=12..24, 9 scan n=16.5..17.5 step .125, 4 power-tail profiles sech^p with p=1.5,2.5,3,4 (algebraic decay in laboratory time along separatrix), 6 random symmetric shifted mixtures, both n=16 and 17 for each of these 10 material controls, 16 seeded uniform phase rotations, two pi phase flips, one tighter-tolerance repeat. Controls match K using independently computed linear coefficient, not measured response or arithmetic target; g ranges .0737566–.0937258. This is a matched impulse-energy control, not fixed-g or a broad survey of potentials. All programmed assertions executed successfully.

C=.5998664980376153, K=.003839145587440738. All 13 baseline trials and all 20 profile controls matched odd/even prediction (odd exits at left section, even turns again). Maximum baseline measured phase deviation |T-n*pi|=.1232630936 radians. n=16: Q2=.01526249163, T=50.32641680; n=17: Q2=.00001444442678, T=53.46875771. Measured oscillator energy at exit/turn, not asymptotic emitted radiation. At n=17, 4/16 random phase rotations produced section exit; baseline without intervention exits. Exact energy-preserving pi rotation reverses both classifications: n=17 turns again with Q2/K=3.97129963; n=16 exits with Q2/K=.00482320. Thus phase is a physical discriminator at matched total energy, not merely a correlate of threshold detuning. Off-center scan: 4/9 exits, at n=16.75,16.875,17,17.125; Q2/K at all nine points respectively 1.865570,1.117557,.501549,.108960,.003762,.203464,.679320,1.359590,2.147705. Finite scan does not locate exact window boundaries. Random-phase sample small, not a probability estimate of high precision. Sampled maximum absolute energy drift 1.6851818604e-9 V0, tighter rtol=2e-11 run at n=17 changes Q2 by 3.1122634e-9 V0, fine-run drift 1.04637e-11. No symplectic integrator or rigorous error enclosure, only finite-event convergence check.

Laboratory falsifiable prediction: prepare a conservative mechanical collision with independently calibrated well and internal vibration, measure center crossings and internal oscillator energy after each encounter. At matched incident energy apply a fast phase reversal at the first turn with no net energy change; the two-pass conversion should reverse between near n=16 and n=17 half-cycle cases. Check calibrated pulse coefficients independently, monitor losses and phase control work. Compare sequence of detunings with inverse-square rather than logarithmic spacing. Only a weak-coupling pulse prediction; chosen well, force profiles, frequency, incident energy scan and finite sections are investigator choices. No permanent trapping criterion, no propagating receiver, no quantum or laboratory validation, no independent CI. Exit means crossing finite section, not proved escape to infinity. A different potential tail changes the outer clock; no universal detuning law claimed. No independent arithmetic spectrum.

Exact executed script (save as as62.py and run OPENBLAS_NUM_THREADS=1 python as62.py; it prints and writes all rows to as62_results.json):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import tanh,cosh,asinh,sinh,sqrt,pi,cos,sin
rng=np.random.default_rng(621204)
# Dimensionless mass-normalized two-coordinate conservative Hamiltonian.
# H=p²/2-sech²(x)+(P²+w²q²)/2+g*q*f(x).
def profile(power=2, shifts=(0.,), weights=(1.,)):
    norm=sum(b/cosh(d)**power for b,d in zip(weights,shifts)); pairs=tuple((d,b/norm) for d,b in zip(shifts,weights))
    def f(x):
        v=[(b/cosh(x-d)**power,tanh(x-d)) for d,b in pairs]
        return sum(a for a,t in v),-power*sum(a*t for a,t in v)
    return f

def coefficient(f,w=1):
    # symmetric profiles, full uncoupled separatrix orbit. Integrable for p>1.
    # quad Fourier weight avoids need for a finite large-T oscillatory mesh.
    A=2*quad(lambda t:f(asinh(sqrt(2)*t))[0],0,np.inf,weight='cos',wvar=w,epsabs=1e-11,limlst=150)[0]
    return A*A/2

def run(f,e,g=.08,w=1.,X=6.,tol=2e-9,reset=None):
    def rhs(t,y):
        x,p,q,P=y; a,b=f(x); V=1/cosh(x)**2
        return [p,-2*V*tanh(x)-g*q*b,P,-w*w*q-g*a]
    def energy(y):
        x,p,q,P=y; return (p*p+P*P+w*w*q*q)/2-1/cosh(x)**2+g*q*f(x)[0]
    def evt(fun,d,term=True):
        fun.direction=d;fun.terminal=term;return fun
    # stage 1: incident from left, turn on right or escape
    a=solve_ivp(rhs,(0,2000),[-X,sqrt(2*(e+1/cosh(X)**2)),0.,0.],events=[evt(lambda t,y:y[1],-1),evt(lambda t,y:y[0]-X,1),evt(lambda t,y:y[0],1,False)],rtol=tol,atol=tol*.01,max_step=.25)
    assert a.success and len(a.t_events[2])==1 and len(a.t_events[0])+len(a.t_events[1])==1
    err=max(abs(energy(y)-e) for y in a.y.T); y=a.y[:,-1].copy()
    if len(a.t_events[1]): return dict(first_escape=True,err=err)
    xt=y[0]; Q1=(y[3]**2+w*w*y[2]**2)/2; tc=a.t_events[2][0]
    if reset is not None:
        # Rotate the oscillator in its displaced local well at fixed x,p;
        # energy-preserving external phase intervention, NOT autonomous dynamics.
        c=g*f(xt)[0]/w**2; z=w*(y[2]+c); v=y[3]; y[2]=(z*cos(reset)-v*sin(reset))/w-c;y[3]=z*sin(reset)+v*cos(reset)
        err=max(err,abs(energy(y)-e))
    # stage 2: inward, turn on left or exit; can time out near threshold
    b=solve_ivp(rhs,(a.t[-1],a.t[-1]+1800),y,events=[evt(lambda t,y:y[1],1),evt(lambda t,y:y[0]+X,-1),evt(lambda t,y:y[0],-1,False)],rtol=tol,atol=tol*.01,max_step=.25)
    assert b.success
    err=max(err,max(abs(energy(z)-e) for z in b.y.T));
    z=b.y[:,-1]; Q2=(z[3]**2+w*w*z[2]**2)/2
    if len(b.t_events[2])!=1: return dict(first_escape=False,failed=True,err=err)
    T=b.t_events[2][0]-tc
    return dict(first_escape=False,escape=bool(len(b.t_events[1])),timeout=not(len(b.t_events[0])+len(b.t_events[1])),T=T,Q1=Q1,Q2=Q2,err=err,xt=xt,x2=z[0],p2=z[1],delta=Q1-e)

def main():
    f=profile(); C=coefficient(f);g=.08; K=g*g*C
    rows=[]
    def test(name,f,g,n,reset=None,tol=2e-9):
        c=coefficient(f); k=g*g*c; e=k-1/(2*n*n)
        assert e>0
        r=run(f,e,g,tol=tol,reset=reset)
        assert not r['first_escape'] and not r.get('failed',False) and not r['timeout']
        assert r['err']<1e-7
        row=dict(name=name,n=n,g=g,e=e,K=k,reset=reset,**r)
        rows.append(row);print(row,flush=True);return row
    base=[test('base',f,g,n) for n in range(12,25)]
    assert all(r['escape']==bool(r['n']%2) for r in base)
    assert max(abs(r['T']/pi-r['n']) for r in base)<.06
    # Off-center scan: predicted energy-window structure, not an inferred prime spectrum.
    scan=[test('scan',f,g,n) for n in np.linspace(16.5,17.5,9)]
    # Compare power-law force tails and seeded symmetric random material profiles.
    # Adjust g from independently computed linear coefficient only to match K, not outcomes.
    profiles=[('power'+str(p),profile(p)) for p in [1.5,2.5,3.,4.]]
    for i in range(6):
        d=rng.uniform(.05,.8,2); b=rng.uniform(.3,1.0,3)
        profiles.append(('random'+str(i),profile(2,(0.,d[0],-d[0],d[1],-d[1]),(b[0],b[1],b[1],b[2],b[2]))))
    for name,fp in profiles:
        gg=sqrt(K/coefficient(fp)); assert gg<.25
        test(name,fp,gg,16);test(name,fp,gg,17)
    # Independent randomized energy-preserving intervention at the first turn.
    resets=[test('reset',f,g,17,reset=float(x)) for x in rng.uniform(0,2*pi,16)]
    flip1=test('flip',f,g,17,reset=pi);flip2=test('flip',f,g,16,reset=pi)
    assert not flip1['escape'] and flip2['escape']
    refined=test('refine',f,g,17,tol=2e-11)
    assert refined['escape'] and abs(refined['Q2']-base[5]['Q2'])<1e-7
    import json
    controls=[r for r in rows if r['name'].startswith(('power','random'))]
    summary=dict(count=len(rows),max_energy_error=max(r['err'] for r in rows),max_base_phase_error_rad=max(abs(r['T']-pi*r['n']) for r in base),control_correct=sum(r['escape']==bool(r['n']%2) for r in controls),reset_escapes=sum(r['escape'] for r in resets),scan_escapes=sum(r['escape'] for r in scan),refined_Q2_error=abs(refined['Q2']-base[5]['Q2']),power_g_range=[min(r['g'] for r in controls),max(r['g'] for r in controls)])
    print('SUMMARY',summary)
    print('SCAN',[(r['n'],r['escape'],r['Q2']/K) for r in scan]); print('RESET',[(r['reset'],r['escape'],r['Q2']/K) for r in resets]); print('FLIP',[(r['n'],r['escape'],r['Q2']/K) for r in [flip1,flip2]])
    with open('as62_results.json','w') as out:json.dump(dict(summary=summary,rows=rows),out,indent=2)
if __name__=='__main__':main()
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped uncoupled clock and linear-pulse interference, numerical evidence only for full reciprocal finite trajectories. Manager handoff / RESUME HERE: coherent repeat encounters yield ordinary integer phase windows with algebraic detuning; matched-energy phase flips reverse outcomes. Not a substantial fundamental discovery or decisive falsification of the broad RH-as-physics hypothesis. No notification. Next: test independently chosen long-range power-law well tails, derive their outer return-clock scaling before simulating, and compare the resulting window accumulation against exponential-tail controls; do not treat prescribed diagnostic sampling of E as autonomous spectrum. Preserve evidence and schedules. P1/G1 OPEN.
