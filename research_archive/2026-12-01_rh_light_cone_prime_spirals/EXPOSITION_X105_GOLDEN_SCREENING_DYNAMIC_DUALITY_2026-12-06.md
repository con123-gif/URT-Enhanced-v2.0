# X105 — Golden static screening has a high-frequency mirror but does not select propagating waves
2026-12-06 | Research Synthesis / exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linear model. P1/G1 OPEN.

## Continuity
M105 BOARD tail explicitly assigns this lane golden static attenuation versus dynamic propagation, material dependence; manager owns the continuum limit and audit owns early-time recursion. X104 (a6322839f76e6e7016ed642d13bd56fb7a72fe7f) established independent phase/current ambiguity. M105 derives tunable half-line static screening and finite inertia local work. Extend the explanation by an exact mirror-frequency experiment and compensated/uncompensated disorder controls, not a repeat of M105 nonlinear integrations or a continuum simulation. Read AGENTS, leading state/log/protocol/continuity, BOARD head/tail and archive filename index. Earlier relevant files include X85/X86 and P-U51/P-U54; their contents and the full historical archive were not exhaustively retrieved. No literature novelty claim. Cathedral CI 03:59:05Z PASS 1753962 is unrelated to this result. Preserve board, other lane files, schedules, gates and historical evidence.

## Physical hypothesis
Does the exact golden spatial decay observed in M105 select a preferred *propagating* frequency or indicate a universal material-independent transport law? Null: the same spatial magnitude can describe distinct evanescent states with zero mean flux; independently selected propagating frequencies carry energy without that attenuation.

Use a pinned elastic rail, mass m=1, springs K>0, onsite restoring stiffness O>0, scaled time sqrt(m/k0), displacement ell, energy k0 ell^2. This is the linear mediator sector at zero wave strain, driven by a calibrated external local harmonic force for the response measurement, not a claim of autonomous excitation. Without drive H=sum [v_i^2/2+O_i u_i^2/2]+sum K_i (u_(i+1)-u_i)^2/2 is conserved and positive. Anchors mean total mechanical momentum need not be conserved. Uniform undriven plane wave u_j=A cos(qj-omega t) obeys omega^2=O+2K(1-cos q). The spatial multiplier r satisfies r+1/r=2+(O-omega^2)/K. At zero frequency r=(2+O/K-sqrt((2+O/K)^2-4))/2. At the upper mirror omega^2=2(O+2K), the decaying root is exactly -r. In particular O=K=1 gives static r=phi^-2 and dynamic r=-phi^-2 at omega=sqrt(6), ABOVE the passband [1,sqrt(5)]. Both are evanescent, neither carries cycle-averaged transmitted energy. The sign alternates in the upper-gap profile. Force and velocity are quadrature for a real off-spectrum response; cycle-averaged drive power zero. The zero mean is not zero stored energy. Between the two band edges the outgoing root has modulus one, with varying phase q. Mean current J=K A^2 omega sin(q)/2, mean cell energy E=A^2 omega^2/2 (half-neighbor bonds), J/E=K sin(q)/omega=d omega/dq. This equals physical group velocity in lattice-spacing/time units. Left-going and standing waves give different signed flux, as in X104.

Exact finite-chain extension: D_i=O_i+K_left+K_right, matrix L with offdiagonals -K. With fixed walls and positive springs, define staggered sign Z_ii=(-1)^i, index i=0,...,N-1. If D_i=D is constant, ZLZ=2DI-L. Consequently (L-2DI)^-1=-Z L^-1 Z. Local forcing f=e_0 has Zf=f, hence high-gap response b=-Za for static response a. Any positive material profile with D constant has this reflection, but not a universal golden root. Variable D breaks the identity in general. Thus even exact equality of an entire attenuation magnitude profile does not identify physical frequency or propagation. These are ordinary linear lattice spectral symmetries, not arithmetic or a novel physical law. The compensated stiffness profiles are chosen deliberately to test symmetry, not claimed to self-organize.

Falsifiable laboratory prediction: place springs and pinned masses on a finite rail, drive its endpoint at low frequency (quasistatic limit) and near the upper mirror frequency, measure displacement phase at adjacent masses. Uniform O=K predicts magnitude ratio .381966 but opposite alternating sign and no mean transported power far from drive. Excite within passband with matched outgoing termination and measure time-averaged stress-velocity flux; attenuation need not be present and speed is frequency-dependent. Change onsite stiffness independently and compare against the root, not the golden constant. On a finite reflective rail standing waves can occur; outgoing boundary is necessary for the traveling-wave comparison. No strict relativistic light cone claimed.

## Executed numerical receipt
Container Python NumPy/SciPy, exact harmonic tridiagonal response for fixed-wall chains N=64 and 128. Frequencies squared 0 and 6, unit local force. 33 configurations, 132 solves (including 14 duplicated deterministic power configurations; 19 distinct cases, not 33 independent samples), 15 exact traveling-wave time records of 4096 points each. All assertions passed twice; JSON outputs byte-identical. The power controls share fixed profile; random controls each have eight seeded independent draws, not paired between compensated and uncompensated groups. The direct wave records are evaluations of exact solutions, not numerical propagation integrations. No primes or zeta used.

Uniform static and upper mirror ratios at sites 4→5: +.38196601125010515, -.38196601125010515. Normalized L2 mirror residual ||b+Za||/||a||: uniform 0; power compensated 3.1374301974070175e-24; random compensated range [1.426949800505307e-63,5.603026659036642e-22]; power uncompensated .03200149518427068; random uncompensated [.07568462408105232,.42111490825339776]. Maximum tridiagonal absolute residual 1.1102230246251565e-16, maximum absolute first-16 displacement difference N64 vs N128 exactly zero in floating point (not an exact finite-size identity). All positive onsite and spectral upper-bound guards passed. Traveling-wave flux and J/E agreed with analytic expressions within 1e-12 for all 15 cases. For O=K=1, q=.2,.8,1.5,2.5,3.0, respective fluxes [.1012953942,.4546287142,.8432411050,.6419494117,.1574608581] and energy velocities [.1948237791,.5659560704,.5899832459,.2789697294,.0632374830]. The q values and all material profiles are investigator-selected; flux samples are not a blind frequency-selection experiment.

Limitations: ideal harmonic rail, external drive for response characterization, uniform infinite outgoing wave for flux rather than random-medium propagation, no full M105 coupled system or continuum limit, no laboratory validation, finite deterministic control repeats, no independent solver/CI or audit. No fundamental discovery or decisive falsification of the broad RH hypothesis. Do not notify. Manager handoff: treat a golden magnitude as a static susceptibility (with a high-frequency evanescent mirror), not a propagating energy carrier; measure phase and current and change onsite stiffness. Dynamic continuum experiment remains manager-owned.

## Reproducible script (executed)
~~~python
import numpy as np
from scipy.linalg import solve_banded
import json

def run():
    rng=np.random.default_rng(10506)
    rows=[]; residual=[]; refinements=[]
    for name in ['uniform','power_compensated','random_compensated','power_uncompensated','random_uncompensated']:
        for seed in range(1 if name=='uniform' else 8):
            raw=rng.uniform(.75,1.25,129)
            def solve(N):
                j=np.arange(N+1)
                k=np.ones(N+1) if name=='uniform' else (1+j/16)**(-.25) if name.startswith('power') else raw[:N+1]
                # Two end springs connect to fixed walls, so no missing diagonal terms.
                O=3-k[:-1]-k[1:] if name=='uniform' or 'uncompensated' not in name else np.ones(N)
                D=O+k[:-1]+k[1:]
                assert min(O)>0 and max(D+k[:-1]+k[1:])<6
                f=np.zeros(N); f[0]=1
                def response(w2):
                    ab=np.zeros((3,N)); ab[1]=D-w2; ab[0,1:]=-k[1:-1]; ab[2,:-1]=-k[1:-1]
                    x=solve_banded((1,1),ab,f)
                    r=(D-w2)*x-f; r[1:]-=k[1:-1]*x[:-1]; r[:-1]-=k[1:-1]*x[1:]
                    residual.append(float(np.max(abs(r))))
                    return x
                a=response(0); b=response(6); z=(-1.)**np.arange(N)
                return np.linalg.norm(b+z*a)/np.linalg.norm(a),a,b
            e,a,b=solve(64); e2,c,d=solve(128)
            refinements.append(float(max(np.max(abs(a[:16]-c[:16])),np.max(abs(b[:16]-d[:16])))))
            rows.append(dict(profile=name,trial=seed,duality=float(e2),static_ratio=float(c[5]/c[4]),upper_ratio=float(d[5]/d[4])))
    # Independent direct time sampling of exact outgoing plane waves in uniform infinite rail.
    waves=[]
    for O in [.25,1,4]:
        for q in [.2,.8,1.5,2.5,3.0]:
            w=np.sqrt(O+2*(1-np.cos(q))); t=np.arange(4096)*2*np.pi/w/4096
            u=np.cos(-w*t); v=w*np.sin(q-w*t); v0=w*np.sin(-w*t); u1=np.cos(q-w*t)
            J=np.mean(-.5*(u1-u)*(v0+v)); expected=.5*w*np.sin(q)
            E=np.mean(.5*v0*v0+.5*O*u*u+.25*((u1-u)**2+(u-np.cos(-q-w*t))**2))
            vg=np.sin(q)/w
            assert abs(J-expected)<1e-12 and abs(J/E-vg)<1e-12
            waves.append(dict(O=O,q=q,omega=float(w),flux=float(J),speed=float(J/E)))
    out={'summary':{n:{'duality_min':min(r['duality'] for r in rows if r['profile']==n),'duality_max':max(r['duality'] for r in rows if r['profile']==n)} for n in sorted(set(r['profile'] for r in rows))},'uniform':rows[0],'cases':len(rows),'solves':4*len(rows),'max_residual':max(residual),'max_refinement':max(refinements),'wave_cases':len(waves),'waves':waves,'rows':rows}
    assert max(residual)<1e-12 and max(refinements)<1e-12
    assert max(r['duality'] for r in rows if r['profile']=='uniform' or 'uncompensated' not in r['profile'])<1e-12
    assert min(r['duality'] for r in rows if 'uncompensated' in r['profile'])>1e-3
    return out
if __name__=='__main__': print(json.dumps(run(),indent=2))
~~~
